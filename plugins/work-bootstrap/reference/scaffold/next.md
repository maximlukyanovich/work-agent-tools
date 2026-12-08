# Next.js

Checked 2026-12-08: `create-next-app` 16.5.1 — Next 16.5.1, React 19.3.1 —
with pnpm 11.

## Scaffold

Read by `/work-bootstrap:new`.

```bash
pnpm dlx create-next-app@latest . --use-pnpm --skip-install --disable-git --yes <options>
```

- **Every option is passed.** `--yes` fills a missing one from the preferences
  an earlier run saved on this machine, and only then from the defaults — two
  machines, two different projects.
- **The owner's questions**, 16.5.1 defaults marked:
  - linter — `--eslint` (default) or `--biome`;
  - `--src-dir` — default off;
  - `--import-alias` — default `@/*`;
  - `--react-compiler` — default off;
  - `--cache-components` — **on by default, and `--help` does not say so.**
    No recommendation from here: it decides how every page renders, and with
    it `await params` is runtime data. On, it also writes
    `partialPrefetching: true` into `next.config`;
  - `--agent-feedback` — on under `--yes`: writes
    `experimental.agentFeedback: true` into `next.config`, and agents prepare
    anonymised feedback about Next for the owner's review.

  TypeScript, Tailwind, the App Router and `AGENTS.md` are defaults nobody
  has needed to ask about; each takes `--no-<flag>`, as do the options
  above.
- **The folder's name becomes the package name**, so npm's naming rules
  apply: no capitals, no spaces.
- **The folder may hold** `.claude`, `.git`, `.gitignore`, `.gitlab-ci.yml`,
  `.idea`, `.vscode`, `.zed`, `LICENSE`, `docs` and the like. Anything else —
  `AGENTS.md`, `CLAUDE.md`, `README.md` among them — and the generator
  refuses with "could conflict". It never deletes anything. This is why
  `new` runs before `setup`, never after.
- **The generator's git stays off.** Without `--disable-git` it commits
  "Initial commit from Create Next App" itself.
- **Pins.** The generator writes `packageManager: pnpm@<version>` and
  `pnpm-workspace.yaml` with `allowBuilds` for its own build scripts; neither
  is written twice. Add `.nvmrc` with the Node version the owner confirms —
  the running one by default — and
  `pnpm pkg set engines.node=">=<major> <<major+1>"`. Then `pnpm install`:
  it writes the lockfile and must finish without `ERR_PNPM_IGNORED_BUILDS`.

## For the harness

Read by `/work-bootstrap:setup`.

- **The generator writes `AGENTS.md`**; `CLAUDE.md` is left to `setup`. Write
  around the blocks `next dev` keeps there, each between
  `<!-- BEGIN:nextjs-… -->` and `<!-- END:nextjs-… -->` markers:
  `nextjs-agent-rules`; `nextjs-agent-upgrade` while
  `experimental.agentUpgrade` is on — `security` by default, the generator
  writes this block; `nextjs-agent-feedback`, at the end of the file, with
  `experimental.agentFeedback`. A block removed comes back — `next dev`, run
  by an agent, appends it — and the text between a block's markers is Next's
  to rewrite (`node_modules/next/dist/server/lib/generate-agent-files.js`).
  So the blocks are committed with the work, never left changed in the tree;
  nothing is edited between the markers, and the project's own rule about
  them goes outside. `false` turns either flag off, and the next `next dev`
  removes its block. Nothing is sent without the form the owner reviews
  (`node_modules/next/dist/docs/`, `agentFeedback.md`).
- **An upgrade reminder stops an agent's run once.** With `agentUpgrade` on
  and an upgrade it recommends — under `security`, an advisory against the
  installed version — `next dev` or `next build` run by an agent stops with
  instructions to report it; run again promptly, it goes on with a warning
  (`agentUpgrade.md`). A gate red on that stop is rerun, and the upgrade is
  reported to the developer, whose decision it is.
- **`middleware.ts` is gone.** Next 16 renamed it: the file is `proxy.ts`,
  beside `app/`, and exports `proxy`. `AGENTS.md` says so once — older
  material teaches the old name.
- **With Cache Components, `params` is not free.** `await params` is runtime
  data; with locales, the locale comes from `next/root-params`, not from the
  `params` prop. `AGENTS.md` says so once.
- **`allowBuilds`.** `AGENTS.md` §2 carries the line from `templates/files.md` that
  a dependency with a build script needs an entry.
- **The type-check is `next typegen && tsc --noEmit`.** The generated
  `layout.tsx` uses the global `LayoutProps`, which exists only after type
  generation, and `next-env.d.ts` is ignored: `tsc` alone fails on a clean
  checkout.
