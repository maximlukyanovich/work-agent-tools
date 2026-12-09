# -*- coding: utf-8 -*-
"""A thin wrapper over Jira Cloud REST v3 that writes descriptions in native ADF.

Why not through MCP: the mcp-atlassian layer rewrites Markdown into wiki markup and loses
part of the formatting on the way — links under bold lose their target, bold inside a list
item turns into literal asterisks, and task lists do not survive at all. Here the
description is assembled directly in Atlassian Document Format, so it renders as intended.

Issue type ids come from the project's createmeta: they differ between instances.

Inline notation understood by every text helper (`p`, `ul`, `checklist`):
  `code`                 inline code
  [text](url)            a link
  [[PROJ-7]]             an inline card of an existing issue — Jira shows key, summary and status
  [[@<summary>]]         a card of an issue in the same batch, resolved once its key is known;
                         until then it renders as `<summary>` in code

`batch()` creates a tree in three passes — create, resolve references, link — so a
description may point at a sibling that does not exist yet when it is written.
"""

import base64
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

def _env():
    """Credentials come from the project's .mcp.json — generated from .env, gitignored.

    The root is searched upwards from the working directory, or set via JIRA_PROJECT_ROOT.
    """
    import os

    root = Path(os.environ.get("JIRA_PROJECT_ROOT", Path.cwd()))
    for candidate in [root, *root.parents]:
        cfg_path = candidate / ".mcp.json"
        if cfg_path.exists():
            cfg = json.loads(cfg_path.read_text())["mcpServers"]["jira"]["env"]
            return cfg["JIRA_URL"].rstrip("/"), cfg["JIRA_USERNAME"], cfg["JIRA_API_TOKEN"]
    raise RuntimeError("no .mcp.json found - run the project's mcp:sync first")


def coordinates():
    """Instance URL and project key from the profile — they are not secrets.

    Falls back to .mcp.json when the profile has no Tracker section yet, so the very
    first run still works; the command is expected to write the section afterwards.
    """
    import os
    import re

    root = Path(os.environ.get("JIRA_PROJECT_ROOT", Path.cwd()))
    for candidate in [root, *root.parents]:
        profile = candidate / ".claude" / "project-profile.md"
        if profile.exists():
            text = profile.read_text()
            url = re.search(r"https://[\w.-]+\.atlassian\.net", text)
            key = re.search(r"[Pp]roject key\s*\|?\s*`?([A-Z][A-Z0-9]+)`?", text)
            if url and key:
                return url.group(0), key.group(1)
    return None, None


_CONFIG = []


def _config():
    """(base URL, basic-auth token), read from .mcp.json on the first request — so `import jira`
    works without credentials: in tests, and in a script that only builds ADF."""
    if not _CONFIG:
        base, user, token = _env()
        _CONFIG.append((base, base64.b64encode(f"{user}:{token}".encode()).decode()))
    return _CONFIG[0]


def call(method, path, payload=None):
    base, auth = _config()
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(
        base + path,
        data=data,
        method=method,
        headers={
            "Authorization": f"Basic {auth}",
            "Accept": "application/json",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} {method} {path}\n{e.read().decode('utf-8', 'replace')}") from None


# --------------------------------------------------------------------- ADF
_INLINE = re.compile(r"`([^`]+)`|\[\[(.+?)\]\]|\[([^\]]+)\]\(([^)]+)\)")

# summary -> key. Filled by index() and by every create(); read by [[@summary]] references.
_KEYS = {}


def register(summary, key):
    _KEYS[summary] = key


def _card(target):
    """[[PROJ-7]] or [[@summary]] -> an inline card; an unresolved summary -> code text.

    Inline cards are how Jira renders a pasted issue URL: key, summary and status, kept
    current by Jira itself. A plain link would show only the key.
    """
    if target.startswith("@"):
        key = _KEYS.get(target[1:])
        if not key:
            return {"type": "text", "text": target[1:], "marks": [{"type": "code"}]}
    else:
        key = target
    return {"type": "inlineCard", "attrs": {"url": key if key.startswith("http") else url(key)}}


def _text(s):
    """Parses `code`, [[cards]] and [links](url); everything else is plain text."""
    out, pos = [], 0
    for m in _INLINE.finditer(s):
        if m.start() > pos:
            out.append({"type": "text", "text": s[pos:m.start()]})
        if m.group(1):
            out.append({"type": "text", "text": m.group(1), "marks": [{"type": "code"}]})
        elif m.group(2):
            out.append(_card(m.group(2)))
        else:
            out.append({"type": "text", "text": m.group(3),
                        "marks": [{"type": "link", "attrs": {"href": m.group(4)}}]})
        pos = m.end()
    if pos < len(s):
        out.append({"type": "text", "text": s[pos:]})
    return out or [{"type": "text", "text": s}]


def refs(document):
    """Keys of every issue the document references as an inline card, in order of appearance."""
    found = []

    def walk(node):
        if node.get("type") == "inlineCard":
            m = re.search(r"/browse/([A-Z][A-Z0-9]+-\d+)$", node["attrs"]["url"])
            if m and m.group(1) not in found:
                found.append(m.group(1))
        for child in node.get("content", []):
            walk(child)

    walk(document)
    return found


def has_section(document, title):
    """True when the document carries a section heading of that title."""
    return any(b.get("type") == "paragraph" and len(b.get("content", [])) == 1
               and b["content"][0].get("text") == title
               and b["content"][0].get("marks") == [{"type": "strong"}]
               for b in document.get("content", []))


def h(s):
    """A section heading: a wholly bold paragraph, the only form that survives every
    Jira editor."""
    return {"type": "paragraph", "content": [{"type": "text", "text": s, "marks": [{"type": "strong"}]}]}


def p(s):
    return {"type": "paragraph", "content": _text(s)}


def ul(items):
    return {"type": "bulletList", "content": [
        {"type": "listItem", "content": [{"type": "paragraph", "content": _text(i)}]} for i in items
    ]}


def checklist(items):
    return {"type": "taskList", "attrs": {"localId": str(uuid.uuid4())}, "content": [
        {"type": "taskItem", "attrs": {"localId": str(uuid.uuid4()), "state": "TODO"},
         "content": _text(i)} for i in items
    ]}


def expand(title, blocks):
    """A collapsed section — ADF `expand`; the reader opens it on demand."""
    return {"type": "expand", "attrs": {"title": title}, "content": list(blocks)}


def doc(*blocks):
    return {"type": "doc", "version": 1, "content": list(blocks)}


# ------------------------------------------------------------------ issues
_TYPE_CACHE = {}


def types(project):
    """Issue type ids for one project — never hard-code them."""
    if project not in _TYPE_CACHE:
        meta = call("GET", f"/rest/api/3/issue/createmeta/{project}/issuetypes")
        _TYPE_CACHE[project] = {t["name"]: t["id"] for t in meta["issueTypes"]}
    return _TYPE_CACHE[project]


def create(project, issue_type, summary, description=None, labels=None, parent=None, **extra):
    fields = {
        "project": {"key": project},
        "issuetype": {"id": types(project)[issue_type]},
        "summary": summary,
    }
    if description:
        fields["description"] = description
    if labels:
        fields["labels"] = labels
    if parent:
        fields["parent"] = {"key": parent}
    fields.update(extra)
    r = call("POST", "/rest/api/3/issue", {"fields": fields})
    return r["key"]


def set_estimate(key, estimate, remaining=None):
    """Original Estimate needs its own request: the field is absent from the create screen.

    Jira copies Original into Remaining only while Remaining is empty. On an issue that
    already has an estimate, Remaining stays where it was — pass `remaining` whenever an
    estimate is cut, carved or cancelled, or the issue shows hours nothing backs."""
    timetracking = {"originalEstimate": estimate}
    if remaining is not None:
        timetracking["remainingEstimate"] = remaining
    call("PUT", f"/rest/api/3/issue/{key}", {"fields": {"timetracking": timetracking}})


def set_release(key, fix_version=None, priority=None):
    """Fix Version and Priority — mandatory before a sprint, so set right after creation.

    A separate request, like the estimate: neither field is guaranteed on the create screen.
    """
    fields = {}
    if fix_version:
        fields["fixVersions"] = [{"name": fix_version}]
    if priority:
        fields["priority"] = {"name": priority}
    if fields:
        call("PUT", f"/rest/api/3/issue/{key}", {"fields": fields})


def describe(key, document):
    """Replaces the description. Every task item gets a fresh id, so ticked acceptance
    criteria come back unticked — fine minutes after creation, not on a live issue."""
    call("PUT", f"/rest/api/3/issue/{key}", {"fields": {"description": document}})


def comment(key, document, reply_to=None):
    """Posts a comment as ADF and returns its id.

    Why not through MCP: a comment posted as Markdown stores a bare URL as plain text, and
    Jira does not auto-link plain text — a merge-request link in the header arrives dead.
    Built with the same helpers as a description: `doc(p(...), ul([...]))`, with [text](url)
    for the link and [[PROJ-7]] for a card.

    `reply_to` posts the comment as a reply in the thread of that comment — what the
    editor's Reply button does. Jira stores it as `parentId` on the reply; the field is
    missing from the published OpenAPI and absent on top-level comments, so it was read
    off a reply made in the UI. A follow-up to an earlier comment goes there, not as a
    new top-level comment that only links back.

    Threads are one level deep: `reply_to` must be a top-level comment. Answering a reply
    means replying to its thread's root (the reply's own `parentId`); a reply's id is
    refused with "Parent comment not found".
    """
    payload = {"body": document}
    if reply_to is not None:
        payload["parentId"] = int(reply_to)
    return call("POST", f"/rest/api/3/issue/{key}/comment", payload)["id"]


def edit_comment(key, comment_id, document):
    """Replaces a comment's body. Read it first with

        call("GET", f"/rest/api/3/issue/{key}/comment/{comment_id}")["body"]

    when only one block changes — the rest of the ADF can be kept as Jira holds it."""
    call("PUT", f"/rest/api/3/issue/{key}/comment/{comment_id}", {"body": document})


def comment_url(key, comment_id):
    """The link to one comment — how a comment is handed to the developer: a bare id
    cannot be clicked, and the developer forwards these to people in chat."""
    return f"{url(key)}?focusedCommentId={comment_id}"


def text_of(node):
    """Plain text of an ADF node: paragraphs and list items on their own lines, a mention
    as @Name, an inline card as its URL. For reading a thread, not for round-trips."""
    if not isinstance(node, dict):
        return ""
    kind = node.get("type")
    if kind == "mention":
        return "@" + node.get("attrs", {}).get("text", "").lstrip("@")
    if kind == "inlineCard":
        return node.get("attrs", {}).get("url", "")
    out = node.get("text", "") + "".join(text_of(child) for child in node.get("content", []))
    return out + "\n" if kind in ("paragraph", "listItem", "heading") else out


def thread(key, root_id):
    """A comment and the replies in its thread, oldest first, as
    {id, parent, author, created, text}. Threads are one level deep (see `comment`)."""
    out = []
    start = 0
    while True:
        page = call("GET", f"/rest/api/3/issue/{key}/comment?startAt={start}&maxResults=100"
                           f"&orderBy=created")
        for c in page["comments"]:
            parent = str(c.get("parentId", "")) or None
            if c["id"] == str(root_id) or parent == str(root_id):
                out.append({"id": c["id"], "parent": parent,
                            "author": c["author"]["displayName"], "created": c["created"],
                            "text": text_of(c["body"]).strip()})
        start += len(page["comments"])
        if start >= page["total"] or not page["comments"]:
            return out


def team_mentions():
    """{name: accountId} from the project's team file, table `## Jira mentions`
    (`reference/team.md`). Ids never come from memory or from a guess."""
    import os

    root = Path(os.environ.get("JIRA_PROJECT_ROOT", Path.cwd()))
    for candidate in [root, *root.parents]:
        path = candidate / "docs" / "local" / "team.md"
        if path.exists():
            found = {}
            for line in path.read_text().splitlines():
                cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
                if len(cells) >= 2 and re.fullmatch(r"[0-9a-f:-]{20,}", cells[1] or ""):
                    found[cells[0]] = cells[1]
            return found
    raise RuntimeError("no docs/local/team.md — create it from reference/team.md first")


def mention(name):
    """An ADF mention of a person by their name in the team file — the only form that
    notifies; a typed "@Name" does not."""
    ids = team_mentions()
    if name not in ids:
        raise KeyError(f"{name!r} is not in the team file's Jira mentions")
    return {"type": "mention", "attrs": {"id": ids[name], "text": f"@{name}"}}


def header(title, *names):
    """The first paragraph of a question: "<title> (FYI @A, @B):" with real mentions."""
    content = [{"type": "text", "text": f"{title} (FYI "}]
    for i, name in enumerate(names):
        if i:
            content.append({"type": "text", "text": ", "})
        content.append(mention(name))
    content.append({"type": "text", "text": "):"})
    return {"type": "paragraph", "content": content}


def resolve(key):
    """Turns unresolved references in a live description into cards, in place.

    An unresolved [[@summary]] was rendered as the summary in code. Once that summary has
    a key, the text node is swapped for the card inside the document Jira holds — task
    items keep their ids and their ticks. Returns the keys resolved.
    """
    document = call("GET", f"/rest/api/3/issue/{key}?fields=description")["fields"]["description"]
    if not document:
        return []
    done = []

    def walk(node):
        for i, child in enumerate(node.get("content", [])):
            if (child.get("type") == "text" and child.get("marks") == [{"type": "code"}]
                    and child["text"] in _KEYS):
                node["content"][i] = {"type": "inlineCard", "attrs": {"url": url(_KEYS[child["text"]])}}
                done.append(_KEYS[child["text"]])
            else:
                walk(child)

    walk(document)
    if done:
        call("PUT", f"/rest/api/3/issue/{key}", {"fields": {"description": document}})
    return done


def index(project):
    """summary -> key for the whole project; also feeds the reference registry.

    One call serves both idempotency (an existing summary is never created twice) and
    [[@summary]] references to issues created by an earlier run.
    """
    found, token = {}, None
    while True:
        path = f"/rest/api/3/search/jql?jql=project%3D{project}&fields=summary&maxResults=100"
        if token:
            path += f"&nextPageToken={token}"
        r = call("GET", path)
        for i in r.get("issues", []):
            found[i["fields"]["summary"]] = i["key"]
        token = r.get("nextPageToken")
        if not token or r.get("isLast", True):
            break
    _KEYS.update(found)
    return found


def relatives(key):
    """Parent and children of an issue — relations the hierarchy already carries."""
    f = call("GET", f"/rest/api/3/issue/{key}?fields=parent,subtasks")["fields"]
    out = {s["key"] for s in f.get("subtasks") or []}
    if f.get("parent"):
        out.add(f["parent"]["key"])
    # `subtasks` lists only sub-tasks; an epic's stories and tasks hang off `parent`.
    children = call("GET", f"/rest/api/3/search/jql?jql=parent%3D{key}&fields=key&maxResults=100")
    out.update(i["key"] for i in children.get("issues", []))
    return out


def linked(key):
    """Keys already linked to the issue, whatever the type or direction."""
    out = []
    for l in call("GET", f"/rest/api/3/issue/{key}?fields=issuelinks")["fields"]["issuelinks"]:
        other = l.get("outwardIssue") or l.get("inwardIssue")
        out.append(other["key"])
    return out


def link(key, other, link_type="Relates"):
    """One issue link, skipped when the pair is already linked in any way.

    Type names come from GET /rest/api/3/issueLinkType. `Relates` is symmetric. For a
    directed type the sentence reads left to right: link(a, b, "Blocks") means a blocks b,
    link(a, b, "Issue split") means a split to b. Returns True when a link was created.

    The POST body names its sides against intuition: the issue the type's *outward*
    phrase is said of ("a blocks …") goes in `inwardIssue`, its object in `outwardIssue`.
    Swapping them still succeeds and draws every dependency in reverse — check a new
    link from the consumer's side: it must read "is blocked by" the provider.
    """
    if other == key or other in linked(key):
        return False
    call("POST", "/rest/api/3/issueLink", {
        "type": {"name": link_type},
        "inwardIssue": {"key": key},
        "outwardIssue": {"key": other},
    })
    return True


def summary_of(key):
    return call("GET", f"/rest/api/3/issue/{key}?fields=summary")["fields"]["summary"]


def block(provider, consumer, dry_run=False, log=print):
    """`provider` blocks `consumer`: the consumer uses the provider's result and cannot be
    finished before it. Logged as a sentence, so a reversed pair is visible at a glance —
    "PROJ-57 Search API blocks PROJ-14 Results grid" reads right, the reverse does not.
    Returns True when a link was created (or would be, on a dry run).
    """
    sentence = f"{provider} {summary_of(provider)}  blocks  {consumer} {summary_of(consumer)}"
    if dry_run:
        log(f"would link: {sentence}")
        return True
    if link(provider, consumer, "Blocks"):
        log(f"linked: {sentence}")
        return True
    log(f"already linked, skipped: {sentence}")
    return False


def myself():
    """Account id of the credentials in use — the developer running the command."""
    return call("GET", "/rest/api/3/myself")["accountId"]


def assign(key, account_id):
    call("PUT", f"/rest/api/3/issue/{key}/assignee", {"accountId": account_id})


def worklog(key, started, spent, text, leave_remaining=False):
    """Logs time and returns the worklog id. `started` is a full timestamp with its offset,
    `2026-10-08T09:00:00.000+0300` — the day the work happened, never today by default.
    `spent` is a Jira duration, `3h 30m`; `3h30m` is spaced before sending — Jira refuses
    it with 400 "Invalid time duration", and a worklog is usually the last write of a
    result script, after the comment and the status.
    `leave_remaining` keeps Remaining Estimate as it is (`adjustEstimate=leave`), for
    time spent out of a reserve that must not eat the remainder."""
    spent = re.sub(r"(?<=[wdhm])(?=\d)", " ", spent.strip())
    query = "?adjustEstimate=leave" if leave_remaining else ""
    return call("POST", f"/rest/api/3/issue/{key}/worklog{query}", {
        "started": started, "timeSpent": spent, "comment": doc(p(text)),
    })["id"]


def worklog_url(key, worklog_id):
    return f"{url(key)}?focusedWorklogId={worklog_id}"


_CATEGORY = {"new": "todo", "indeterminate": "progress", "done": "done"}


def _worklogs(key, field):
    """Every worklog of an issue. The search embeds up to twenty; past that the whole list
    is read from the worklog endpoint, never stitched onto the embedded slice, whose order
    the endpoint does not promise to share."""
    logs = field.get("worklogs", [])
    if field.get("total", 0) > len(logs):
        logs, start = [], 0
    else:
        start = len(logs)
    while start < field.get("total", 0):
        page = call("GET", f"/rest/api/3/issue/{key}/worklog?startAt={start}&maxResults=1000")
        logs += page["worklogs"]
        start += len(page["worklogs"])
        if not page["worklogs"]:
            break
    return [{"id": w["id"], "author": w.get("author", {}).get("displayName"),
             "author_id": w.get("author", {}).get("accountId"),
             "date": w["started"][:10], "hours": round(w["timeSpentSeconds"] / 3600, 2),
             "text": text_of(w.get("comment") or {}).strip(), "url": worklog_url(key, w["id"])}
            for w in logs]


def checked_text(node):
    """`text_of`, with each task-list item marked `[x]` or `[ ]` — a ticked acceptance
    criterion is how far an issue in progress has got."""
    if isinstance(node, dict) and node.get("type") == "taskItem":
        mark = "[x] " if node.get("attrs", {}).get("state") == "DONE" else "[ ] "
        return mark + "".join(checked_text(c) for c in node.get("content", [])) + "\n"
    if isinstance(node, dict) and node.get("content"):
        out = "".join(checked_text(c) for c in node["content"])
        return out + "\n" if node.get("type") in ("paragraph", "listItem", "heading") else out
    return text_of(node)


def worked(jql, text=False, worklogs=False):
    """Issues of a JQL with what the hours report reads — the form is
    `reference/actuals.md`. Hours are decimal; `estimate` is Original Estimate. `text` adds
    the description as plain text, task items marked, `worklogs` every worklog: both cost a
    larger answer."""
    fields = "summary,status,issuetype,labels,parent,assignee,timeoriginalestimate,timespent,resolution,resolutiondate"
    fields += ",description" * text + ",worklog" * worklogs
    out, token = [], None
    while True:
        path = f"/rest/api/3/search/jql?jql={urllib.parse.quote(jql)}&fields={fields}&maxResults=100"
        if token:
            path += f"&nextPageToken={urllib.parse.quote(token)}"
        r = call("GET", path)
        for i in r.get("issues", []):
            f = i["fields"]
            parent = f.get("parent")
            item = {
                "key": i["key"], "url": url(i["key"]), "summary": f["summary"],
                "type": f["issuetype"]["name"], "status": f["status"]["name"],
                "category": _CATEGORY.get(f["status"]["statusCategory"]["key"], "todo"),
                "labels": f.get("labels") or [],
                "parent": {"key": parent["key"], "summary": parent["fields"]["summary"]} if parent else None,
                "assignee": (f.get("assignee") or {}).get("displayName"),
                "estimate": f["timeoriginalestimate"] / 3600 if f.get("timeoriginalestimate") is not None else None,
                "spent": round((f.get("timespent") or 0) / 3600, 2),
                "resolution": (f.get("resolution") or {}).get("name"),
                "resolved": (f.get("resolutiondate") or "")[:10] or None,
            }
            if text:
                item["text"] = checked_text(f.get("description") or {}).strip()
            if worklogs:
                item["worklogs"] = _worklogs(i["key"], f.get("worklog") or {})
            out.append(item)
        token = r.get("nextPageToken")
        if not token:
            return out


def transition(key, status):
    """Moves an issue to the status named `status` and returns it. The transition id is
    read from the issue, never guessed: ids differ between instances and workflows."""
    options = call("GET", f"/rest/api/3/issue/{key}/transitions")["transitions"]
    match = [t for t in options if status.lower() in (t["to"]["name"].lower(), t["name"].lower())]
    if not match:
        names = ", ".join(t["to"]["name"] for t in options)
        raise ValueError(f"{key}: no transition to {status!r}; available: {names}")
    call("POST", f"/rest/api/3/issue/{key}/transitions", {"transition": {"id": match[0]["id"]}})
    return match[0]["to"]["name"]


_FLAG_FIELD = []


def flag(key, on=True):
    """Sets or clears Jira's flag — the "Impediment" the board draws in red. Marks work
    that cannot move for a reason outside the team; the reason itself is an `is blocked
    by` link. The field is custom and its id differs between instances, so it is found
    by name."""
    if not _FLAG_FIELD:
        fields = call("GET", "/rest/api/3/field")
        found = [f["id"] for f in fields if f["name"] == "Flagged"]
        if not found:
            raise RuntimeError("this instance has no Flagged field")
        _FLAG_FIELD.append(found[0])
    value = [{"value": "Impediment"}] if on else None
    call("PUT", f"/rest/api/3/issue/{key}", {"fields": {_FLAG_FIELD[0]: value}})


def url(key):
    return f"{_config()[0]}/browse/{key}"


# ------------------------------------------------------------------- hours
def half_up(hours):
    """Rounds upwards to the half hour, the rule for estimates."""
    from math import ceil
    return ceil(hours * 2) / 2


def jira_hours(hours):
    """A duration as the timetracking field expects it: 15h, 6h 30m."""
    whole = int(hours)
    return f"{whole}h" if float(hours).is_integer() else f"{whole}h 30m"


# ------------------------------------------------------------------- batch
_ASSIGNABLE = {"Task", "Sub-task", "Bug"}


def _clashes(nodes, existing):
    """Nodes whose summary is already held by an issue that is not this node.

    The summary is the idempotency key: a match is read as "created by an earlier run" and
    skipped. That holds only when the issue looks like the node — same type, same parent,
    the node's labels on it. Otherwise it is another issue, such as a backend sub-task with
    the same name under the same story, and skipping would drop the node silently and point
    every [[@summary]] and `blocked_by` at the wrong issue.
    """
    found = []
    for n in nodes:
        key = existing.get(n["summary"])
        if not key:
            continue
        f = call("GET", f"/rest/api/3/issue/{key}?fields=issuetype,parent,labels")["fields"]
        parent = n.get("parent")
        want_parent = existing.get(parent, parent) if parent else None
        has_parent = (f.get("parent") or {}).get("key")
        differs = []
        if f["issuetype"]["name"] != n["type"]:
            differs.append(f"type {f['issuetype']['name']}")
        if has_parent != want_parent:
            differs.append(f"parent {has_parent or 'none'}")
        if set(n.get("labels") or []) - set(f.get("labels") or []):
            differs.append(f"labels {', '.join(f.get('labels') or []) or 'none'}")
        if differs:
            found.append(f"{n['summary']!r} is {key} ({'; '.join(differs)})")
    return found


def batch(project, nodes, dry_run=False, assignee=None, link_type="Relates", rewrite=False,
          fix_version=None, log=print):
    """Creates a tree of issues in three passes; returns summary -> key for the batch.

    The node format is documented in reference/adapters/jira-batch.md. In short: parents come before
    children; `blocks` is a function returning the description blocks, so pass two can
    render it again once every key is known; `parent` is a summary from this batch or an
    existing key.

    Pass 1 creates top-down and sets estimates; a [[@summary]] whose issue does not exist
    yet renders as code. Pass 2 renders every new description again and updates the ones
    that changed; an existing issue is patched in place (see resolve) unless `rewrite`,
    which re-renders it and resets ticked acceptance criteria — for repairing a partial
    run only. Pass 3 links every issue to the issues its description references.
    Epics and stories are never assigned here: the standard gives them to the manager.

    Every node may carry `fix_version` (the batch-wide `fix_version` is its default) and
    `priority`; both are set right after creation and printed on the node's line, and a
    node without them is named in the log. `blocked_by` lists the issues a node waits on —
    keys or summaries from this batch — and pass 3 links them as `Blocks`, provider first,
    each printed as a sentence. `split_from` names the issue a node was carved out of; pass
    3 links it as `Issue split`, the original first ("PROJ-12 split to PROJ-40").

    `link_type=None` creates no links from description references — for a project that
    links dependencies only; `blocked_by` and `split_from` are written either way.
    """
    existing = index(project)
    created, first_render = {}, {}
    clashes = _clashes(nodes, existing)
    for line in clashes:
        log(f"{'CLASH':8} {line}")
    if clashes and not dry_run:
        raise ValueError("summaries held by other issues, rename the nodes: " + "; ".join(clashes))

    for n in nodes:
        if n["type"] == "Epic" and n.get("estimate"):
            raise ValueError(f"epic carries an estimate: {n['summary']} — Jira sums the children")
        if n["summary"] in existing:
            log(f"{existing[n['summary']]:8} {n['type']:8} exists, skipped: {n['summary']}")
            continue
        parent = n.get("parent")
        parent_key = created.get(parent) or existing.get(parent) or parent
        document = doc(*n["blocks"]())
        if n["type"] == "Epic" and has_section(document, "Estimate"):
            raise ValueError(f"epic carries an Estimate section: {n['summary']}")
        first_render[n["summary"]] = json.dumps(document, sort_keys=True)
        estimate = n.get("estimate") or ""
        version, priority = n.get("fix_version") or fix_version, n.get("priority")
        release = f"  [{version or 'NO VERSION'} · {priority or 'NO PRIORITY'}]"
        if dry_run:
            log(f"{'(new)':8} {n['type']:8} {estimate:8} {n['summary']}" + (f"  -> {parent_key}" if parent else "")
                + release)
            created[n["summary"]] = f"(new) {n['summary']}"
            continue
        key = create(project, n["type"], n["summary"], document, labels=n.get("labels"),
                     parent=parent_key if parent else None)
        register(n["summary"], key)
        created[n["summary"]] = key
        if estimate:
            set_estimate(key, estimate)
        set_release(key, version, priority)
        if assignee and n["type"] in _ASSIGNABLE:
            assign(key, assignee)
        log(f"{key:8} {n['type']:8} {estimate:8} {n['summary']}  {url(key)}{release}")

    if dry_run:
        for n in nodes:
            for dep in n.get("blocked_by") or []:
                if dep in existing:
                    dep = existing[dep]
                dep_name = f"{dep} {summary_of(dep)}" if dep.startswith(f"{project}-") else f"(new) {dep}"
                node_key = existing.get(n["summary"])
                node_name = f"{node_key} {n['summary']}" if node_key else f"(new) {n['summary']}"
                log(f"would link: {dep_name}  blocks  {node_name}")
            if n.get("split_from"):
                log(f"would link: {n['split_from']}  split to  (new) {n['summary']}")
        return created

    # Pass 2: every key is known now — resolve the references written as summaries.
    # A new issue is rendered again; an existing one is patched in place so its ticks
    # survive, unless a rewrite was asked for.
    for n in nodes:
        key = created.get(n["summary"]) or existing.get(n["summary"])
        if n["summary"] in existing and not rewrite:
            found = resolve(key)
            if found:
                log(f"{key:8} description patched: {', '.join(found)}")
            continue
        document = doc(*n["blocks"]())
        if n["summary"] in created and json.dumps(document, sort_keys=True) == first_render[n["summary"]]:
            continue
        describe(key, document)
        log(f"{key:8} description {'rewritten' if n['summary'] in existing else 'updated'}: references resolved")

    # Pass 3: the links, derived from the references — one relation, visible in the panel.
    # A card pointing at the issue's own child or parent adds nothing: the hierarchy already
    # shows that relation, and a duplicate `relates to` only clutters the panel.
    for n in nodes:
        key = created.get(n["summary"]) or existing.get(n["summary"])
        # Directed links first: a pair already joined by `relates to` would be skipped,
        # and the dependency would silently stay a plain relation.
        for dep in n.get("blocked_by") or []:
            provider = created.get(dep) or existing.get(dep) or dep
            block(provider, key, log=log)
        source = n.get("split_from")
        if source and link(source, key, "Issue split"):
            log(f"linked: {source}  split to  {key}")
        if not link_type:
            continue
        family = relatives(key)
        for other in refs(doc(*n["blocks"]())):
            if other in family:
                continue
            if link(key, other, link_type):
                log(f"{key:8} {link_type.lower()} {other}")

    return created


if __name__ == "__main__":
    # The one operation run from the shell: its answer is a file, not a context.
    #   jira.py worked '<jql>' <out.json> [--text] [--worklogs]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 3 or args[0] != "worked" or flags - {"--text", "--worklogs"}:
        sys.exit("usage: jira.py worked '<jql>' <out.json> [--text] [--worklogs]")
    issues = worked(args[1], text="--text" in flags, worklogs="--worklogs" in flags)
    Path(args[2]).write_text(json.dumps(issues, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{args[2]}: {len(issues)} issues")
