# Changelog

All notable changes to **The Claude Factory** marketplace are documented here: plugins added, updated, renamed or retired, and changes to the catalog itself. Each plugin keeps its own detailed changelog in `plugins/<name>/CHANGELOG.md`.

The format follows [Keep a Changelog](https://keepachangelog.com/en/2.0.0/). The marketplace has no version of its own: entries are grouped by date, newest first, and every plugin carries its own version, changelog and tag. The versions 0.1.0 and 0.2.0 below are the history from before that change; their tags stay.

## 2026-12-02

### Changed

- **tailwind-development** 0.3.7 — the MCP server runs on `@modelcontextprotocol/server` 2.4.0 and `vscode-jsonrpc` 10.0.0, which Claude Code downloads when it installs or updates the plugin; every tool answers as before.
- The catalog's description of **plugin-engineering** now matches the plugin's own: it names the PostToolUse hook that runs `claude plugin validate --strict`, and a mod's tests, after Claude edits a file in the plugin.

### Fixed

- **tailwind-development** 0.3.8 — the MCP server's `vscode-jsonrpc` is updated to 10.0.1, a fix release; every tool answers as before.
- **github-operations** 0.10.3 — `labels-sync.py` stops with an error when a `gh` call stalls for more than 2 minutes, instead of waiting forever; three agent descriptions parse as strict YAML.
- **typescript7-lsp-intelligence** 0.8.1 — when no usable TypeScript compiler is found, the hook's notice points to the installed `README.md`'s Prerequisites, so it works offline.
- **svelte-development** 0.3.1 — two skills' metadata drop quotes they don't need; nothing changes in how the plugin works.

## 2026-11-26

### Changed

- **work-lifecycle** 0.3.0 — `testing-before-implementation` gives each failure that was already in the baseline its cause and fix, fixes it in its own commit when you or your project ask for every failure fixed, and offers it otherwise.
- **typescript6-lsp-intelligence** 0.7.0 and **typescript7-lsp-intelligence** 0.8.0 — failures the project's checks already had get their cause and fix, made in their own change or offered, instead of only a line under Gaps.
- **svelte-development** 0.3.0 — errors the project check already had get their cause and fix, made or offered; a missing svelte-language-server, svelte-check or `@sveltejs/mcp` comes with its install command to run at the prompt after `!`.
- **skills-engineering** 0.5.0 — `auditing-skills` presents Low defects with their fixes too, and recommends fixing every finding.
- **bash-lsp-intelligence** 0.5.1 and **python-lsp-intelligence** 0.5.1 — a missing language server, formatter or linter comes with its install command to run at the prompt after `!`, so Claude sees the result and checks again.
- **github-operations** 0.10.2 — `github-files-setup` gives the install command for `check-forms.py`'s missing packages to run at the prompt after `!`.

### Fixed

- **github-operations** 0.10.2 — `cleanup-and-debug` was checked again against the current git and GitHub docs, records that check in one place, and quotes git-filter-repo's fresh-clone rule from its manual.
- **instruction-engineering** 0.2.3 — the loading reference was checked again against the current Claude Code docs and changelog and names that version in one place; it adds the `--add-dir` rule for rules with `paths` and the `--restricted` condition for agent-memory files.

## 2026-11-25

### Changed

- **plugin-evals** is merged into **plugin-engineering** 0.5.0 — **Breaking:** `test-and-evals` replaces the `plugin-evals` skill; Claude Code moves existing installs to `plugin-engineering@the-claude-factory`, and you run `/plugin install plugin-engineering@the-claude-factory` once.
- **plugin-engineering** 0.5.0 — **Breaking:** `plugin-testing-and-debugging` is replaced by `test-and-evals`, which tests a plugin and writes its evals, and `troubleshoot-and-debug`, which fixes one that won't install, load or run; a new hook validates a plugin after Claude edits it.
- **hook-engineering** 0.3.4 — `writing-hooks` now points a hook's tests, evals and debugging at the new `plugin-engineering` skills.
- **skills-engineering** 0.4.2 — `authoring-skills` now loads `plugin-engineering:test-and-evals` for the evals of a skill in a plugin.
- **github-operations** 0.10.1 — the headings of the cleanup plan that `cleanup-and-debug` writes now nest in order; its content is unchanged.
- **skill-diagnostics** 0.4.4 — the cold executor's audit brief has its own template, and the reviewer report's headings nest in order; what they say is unchanged.
- **file-tree-pane** 0.2.1 — the diff and folder code now follow the marketplace's newest lint rules; nothing changes in how the plugin works.
- **model-trace** 0.1.6 — the code that reads the hooks each settings file configures now follows the marketplace's newest lint rules; nothing changes in how the plugin works.
- **tailwind-development** 0.3.6 — the MCP server's code now follows the marketplace's newest lint rules; nothing changes in how the plugin works.
- **svelte-development** 0.2.1 — the procedure checklist in `svelte-docs-and-autofixer` now says it is plain text; nothing changes in how the plugin works.

## 2026-11-23

### Fixed

- **hook-engineering** 0.3.3 — `writing-hooks` now has hooks convert Windows backslash paths to forward slashes before comparing them, so a hook it writes no longer lets a call through on Windows.
- **skills-engineering** 0.4.1 — `authoring-skills` now tells skill scripts to convert Windows backslash paths from Claude Code before comparing them, as `auditing-skills` already checks.

### Changed

- **skills-engineering** 0.4.0 — **Breaking:** `auditing-skills` saves each reviewer's full report under `.claude/skill-audits/` in your project and shows you the critical, high and medium findings instead of every report; `authoring-skills` now runs the plugin's skill checks on the skill it writes and fixes what they find; both skills share one checks script, which adds `frontmatter.keys` for keys Claude Code ignores or uploads reject, runs in `auditing-skills` before it asks you anything, needs only Python 3.12 or later, and reports fewer wrong findings; the checks' results now live in the plugin's data folder for the session, and a new `SessionEnd` hook removes them when it ends, unless it ends to resume.
- **bash-lsp-intelligence** 0.5.0 — **Breaking:** bash-language-server now needs Node.js 24 or later, up from Node.js 20; the hook still needs no Node.js.
- **typescript6-lsp-intelligence** 0.6.0 — **Breaking:** the language server and the post-edit hook now need Node.js 24 or later; with an older Node.js first on your `PATH`, the check doesn't run and tells you so.
- **typescript7-lsp-intelligence** 0.7.0 — **Breaking:** starting the TypeScript 7 language server now needs Node.js 24 or later, up from Node.js 16.20.0, and the hook skips an older Node.js.
- **svelte-development** 0.2.0 — **Breaking:** svelte-language-server now needs Node.js 24 or later, up from Node.js 18.
- **file-tree-pane** 0.2.0 — **Breaking:** installing the optional hunk diff tool with npm now needs Node.js 24 or later, up from Node.js 22; the pane itself needs no Node.js.

## 2026-11-22

### Fixed

- **bash-lsp-intelligence** 0.4.1 — on macOS, the post-edit hook no longer fails with "the post-edit hook failed at line …": with the system's Bash 3.2 it failed on nearly every call, and with Homebrew's Bash 5.3 now and then.

## 2026-11-21

### Changed

- **github-operations** 0.10.0 — `cc-github-actions` follows GitHub's workflow lockfile: in a workflow `actions.lock` lists, patches write a readable release tag and regenerate the lockfile after your approval, and SHA pins stay where GitHub still needs them; the audit adds lockfile findings and reads `gh actions-lock --verify`, scanner reports are no longer cut short, patches reach you only after every check passes or is recorded as not run, volatile facts are looked up live instead of stored, a failed tool no longer stops a step at "not verified" before other routes are tried, and the README explains how to use the plugin in cloud sessions.
- **skills-engineering** 0.3.1 — `authoring-skills` no longer tells the skills it writes to install nothing globally, and `auditing-skills` no longer flags scripts that do.

## 2026-11-20

### Changed

- **github-operations** 0.9.2 — the `init-pr-lifecycle` and `init-cleanup-and-debug` commands mark each stage with a plain label instead of a Markdown heading; what they do is unchanged.
- **python-lsp-intelligence** 0.5.0 — **Breaking:** the first-edit wait for the skill is gone; Claude now gets the skill instructions with each prompt. After each check you see which tools ran, whether ruff reformatted and whether errors were found, and Claude is told only when there are errors, with the skill to fix them before continuing.
- **bash-lsp-intelligence** 0.4.0 — **Breaking:** the same change to the first-edit wait, the prompt instructions and the post-edit messages; the post-edit hook is now a Bash script that no longer needs Node.js, and a missing `shfmt` or `shellcheck` comes with the install command for your system.
- **typescript6-lsp-intelligence** 0.5.0 — **Breaking:** the skill is now `ts-6-writing-and-navigation`; the first-edit wait is gone in favor of instructions with each prompt; the post-edit check runs your project's own `tsc --noEmit --strict` under your `tsconfig.json` after edits and after each batch of parallel calls, reports errors in the files Claude changed since your last prompt, and runs on macOS and Linux only.
- **typescript7-lsp-intelligence** 0.6.0 — **Breaking:** the skill is now `ts-7-writing-and-navigation`, and the first-edit wait is gone in favor of instructions with each prompt.

## 2026-11-19

### Changed

- **skills-engineering** 0.2.0 — `authoring-skills` is rebuilt in seven phases: it researches the skill's domain in current official sources, gets your approval on a versioned design and, in Claude Code, a plan in plan mode, builds and self-reviews the skill, then asks whether to keep it, audit it or build evals; `auditing-skills` weighs how descriptions say when to use a skill, checks that a phased skill's files are cut and ordered by phase, and follows Anthropic's own docs first where sources disagree.
- **hook-engineering** 0.3.2 — the `hook-engineer` agent opens with its role, its expertise and its goal, and marks its sections with plain labels instead of Markdown headings; what it does is unchanged.
- **instruction-engineering** 0.2.2 — the `reviewer` agent takes the same layout; its checks and report are unchanged.
- **skill-diagnostics** 0.4.3 — the six audit agents take the same layout; their rules, methods and report templates are unchanged.
- **svelte-development** 0.1.4 — `svelte-code-auditor` and `svelte-component-editor` take the same layout; their rules, steps and report formats are unchanged.
- **tailwind-development** 0.3.5 — the four agents take the same layout; their steps and reports are unchanged.
- **skills-engineering** 0.3.0 — **Breaking:** `auditing-skills` now picks the reviewers your request is about, such as only `frontmatter-description` for a question about a skill's description, and confirms them with you before it launches them, instead of launching all nine; a general audit still runs every reviewer, and it can now audit several skills in one request.
- **python-lsp-intelligence** 0.4.0 — **Breaking:** the first Python edit of a session now waits, once, until Claude has loaded the plugin's skill; the skill now checks and starts the language server before the first file, trusts an LSP result after three identical answers, and says when a name is public API.
- **bash-lsp-intelligence** 0.3.0 — **Breaking:** the first shell script edit of a session now waits, once, until Claude has loaded the plugin's skill; the skill takes the same opening step, three-identical rule and public API rule.
- **typescript6-lsp-intelligence** 0.4.0 — **Breaking:** the first TypeScript or JavaScript edit of a session now waits, once, until Claude has loaded `ts-lifecycle`; the skill takes the same opening step and three-identical rule, and its description names TypeScript 6.
- **typescript7-lsp-intelligence** 0.5.0 — **Breaking:** the same first-edit wait and opening step; the `ts-lifecycle` skill now carries the TypeScript 6 plugin's corrections, among them that `allowJs` alone doesn't type-check JavaScript.
- **github-operations** 0.9.1 — the four agents open with their role, their expertise and their goal, and mark their sections with plain labels instead of Markdown headings; what they do is unchanged.

### Fixed

- **file-tree-pane** 0.1.7 — `claude plugin validate --strict` passes again: the mod imports its own files as `./file.js`, the form the mods docs show; nothing changes in how it works.
- **project-maintainer** 0.2.7 — `claude plugin validate --strict` passes again, and if the compaction note or the commit reminder fails, the compaction or the command still goes on as asked.
- **svelte-development** 0.1.5 — `svelte-best-practices` points to the current source of Astro's Svelte renderer, now in `@astrojs/svelte-renderer`, and drops SvelteKit's removed Sapper migration guide from its docs map.
- **turn-meter** 0.1.7 — if counting a tool call fails, the call goes on unchanged, and if `/turn-meter` fails, it says so instead of giving no reply; validated and tested on Claude Code v2.1.328.

## 2026-11-18

### Added

- **skills-engineering** 0.1.0 — a new plugin to write and audit Claude skills wherever they live: `authoring-skills` learns your goal and setup, asks only for context, agrees a plan with you, builds the skill from the current official docs and reviews it the way Claude will read it; `auditing-skills` runs frontmatter checks and nine specialized reviewer agents in parallel, each with quoted evidence, severity, an exact fix and a verdict, and asks before auditing a skill you didn't ask it to review.

### Changed

- **github-operations** 0.9.0 — **Breaking:** the `claude-github-actions` skill is now `cc-github-actions`, because claude.ai and the Claude API reject a skill name that contains `claude`; run `/github-operations:cc-github-actions` instead. What the skill does is unchanged.
- **instruction-engineering** 0.2.0 — **Breaking:** the `claude-md-and-rules` skill is now `cc-md-and-rules`, for the same reason; run `/instruction-engineering:cc-md-and-rules` instead. What the skill does is unchanged.
- **instruction-engineering** 0.2.1 — the `reviewer` agent checks loader facts in the current Claude Code docs through your session's docs server.
- **work-lifecycle** 0.2.0 — the new `restructuring-documents` skill reorganizes documentation without losing a line, mapping every line in a ledger you approve and checking each task with a bundled script and the new read-only `migration-verifier` agent; `planning-researcher` researches in depth with your session's model, effort and tools, docs servers included; `plan-verifier` checks facts through your docs servers and skills; `planning-before-execution` treats published work as high-stakes, rewrites the whole plan when you correct it before approving, and re-checks research from earlier in the session.
- **plugin-engineering** 0.4.0 — **Breaking:** `public-marketplace-dev` now runs only when you call it with `/plugin-engineering:public-marketplace-dev`, and is for setting up a new public marketplace on GitHub; `cli-commands-guide` loads the specialized skills alongside it, and `plugin-testing-and-debugging` runs after every plugin you create or change.
- **hook-engineering** 0.3.1 — `hook-development` loads for auditing, debugging and questions about hooks, and no longer competes with `writing-hooks` when you ask for a new hook; the `hook-engineer` agent says which tasks it takes.

## 2026-11-15

### Added

- **work-lifecycle** 0.1.0 — a new plugin that plans multi-step work before anything changes and implements code test-first: `planning-before-execution` researches, asks about goal and context, writes a self-contained, verifiable plan for your approval and keeps Claude from finishing while a task lacks recorded evidence; `testing-before-implementation` records each failing and passing run against your project's own baseline.
- **hook-engineering** 0.3.0 — the new `writing-hooks` skill writes a hook of any type, in a plugin, settings, a skill or a subagent, from the current official docs and changelog for your Claude Code version, and tests it with real inputs before handing it over.
- **plugin-engineering** 0.3.0 — the new `plugin-testing-and-debugging` skill tests, troubleshoots and debugs plugins with the official CLI: it finds the cause behind a plugin that doesn't install, load or run, checks a plugin before you publish it, and writes, runs and gates plugin evals.

### Changed

- **plugin-engineering** 0.3.1 — `plugin-testing-and-debugging` runs every no-cost eval check before a run that spends your usage, teaches evals and their CI command as the official docs state them, drops its own gate script and CI template, and no longer shows a placeholder replaced by your first argument.
- **hook-engineering** 0.2.6 — `hook-development` warns that `set -e` makes a Bash hook exit with the failing command's own code, which can block when `grep` or `jq` exits 2, and shows how to map every unexpected failure to the exit code the hook means.

### Fixed

- **plugin-evals** 0.1.7 — the skill takes the official plugin-evals docs and the changelog as its authority over `--help`, and corrects what it taught about `init`, the judge, run limits, baseline arms, publishing and cost.
- **plugin-test-bench** 0.1.4 — `test-install` accepts a root `plugin.json` and says where an installed plugin's eval results land; `review-evals` asks for a result grader on every loading case.
- **github-operations** 0.8.1 — `github-files-setup` shows its scripts' full path where it tells Claude how to run them, instead of a sentence that read as a bare folder path.
- **instruction-engineering** 0.1.5 — `claude-md-and-rules` says where its checker script lives in words that stay correct once Claude Code fills in the skill's folder.
- **skill-diagnostics** 0.4.2 — `skills-best-practices` names the placeholders Claude Code fills in without filling them in itself, so its note reads as intended, and its eval checker finds root manifests and counts only scored graders.
- **tailwind-development** 0.3.4 — `tailwind-official-docs` says when to run the link checker from the skill's folder in words that stay correct once Claude Code fills in its placeholders.
- **instruction-engineering** 0.1.4 — the checker matches a rule's `paths` the way Claude Code documents them: a leading `/` anchors a pattern to the folder that holds `.claude/`, and a pattern with no `/`, such as `*.md`, matches at any depth.

## 2026-11-14

### Fixed

- **bash-lsp-intelligence** 0.2.9 — the hook checks only the shell scripts a command or Git shows you changed, no longer reformats cloned, checked-out or ignored files, and reports a missing shfmt or ShellCheck once per session.
- **python-lsp-intelligence** 0.3.4 — the hook checks only the Python files a command or Git shows you changed, no longer reformats cloned, checked-out or ignored files, and reports a missing ruff or basedpyright once per session.
- **typescript6-lsp-intelligence** 0.3.6 — the hook type-checks only the files a command or Git shows you changed, so a clone, checkout or pull no longer runs it into its time limit.
- **typescript7-lsp-intelligence** 0.4.6 — the hook type-checks only the files a command or Git shows you changed, so a clone, checkout or pull no longer runs it into its time limit.
- **skill-diagnostics** 0.4.1 — the gate asks for an audit only of skills that Git or a commit in the session shows changed, and an unexpected failure no longer keeps Claude from stopping.

## 2026-11-13

### Changed

- **github-operations** 0.8.0 — `claude-github-actions` checks which `claude-code-action` version a workflow runs, audits auto-mode workflows and knows SE-15 to SE-22; `github-files-setup` applies labels with the new `labels-sync.py` and works where GraphQL or `gh` is unavailable. **Breaking:** every patch to a `claude-code-action` step now states the step's permission mode, `check-forms.py` no longer uses uv, and `github-files-setup` no longer pre-approves commands.
- **skill-diagnostics** 0.4.0 — **Breaking:** the `/skill-diagnostics:evals` workflow is removed; run evals with `claude plugin eval` or `skill-creator`.
- **model-trace** 0.1.5 — listed under the new Monitoring category instead of Mods.
- **tool-ledger** 0.1.6 — listed under the new Monitoring category instead of Mods.
- **turn-meter** 0.1.6 — listed under the new Monitoring category instead of Mods.
- The catalog's Mods category is replaced by Monitoring: plugins are grouped by what they're for, and the Includes column still shows which ones are mods.

## 2026-11-09

### Changed

- **plugin-engineering** 0.2.3 — `cli-commands-guide` loads for any work on plugins, mods or marketplaces, and `public-marketplace-dev` loads it at the start of every task, is checked against Claude Code 2.1.321, covers the new `claude plugin restore-set-aside`, and links every section to its official docs section.
- **skill-diagnostics** 0.3.0 — **Breaking:** the plugin is rebuilt around one skill, `skills-best-practices`, which audits skills, and their evals when they have them, against the official best practices with scripts, six independent agents and one verdict; writing a skill is left to a skill-writing skill such as `skill-creator`. `/skill-diagnostics:audit` is replaced, `on_skill_write` takes only `gate`, `suggest` or `off` with `gate` as the default, and the hooks now need Bash and `jq`.
- **plugin-engineering** 0.2.2 — `public-marketplace-dev` tells Claude to declare `options` on a `userConfig` field that a plugin hook reads as one of a few fixed values, and `cli-commands-guide` says `--plugin-dir` goes before the subcommand.
- **plugin-engineering** 0.2.1 — `public-marketplace-dev` loads the `cli-commands-guide` skill before Claude runs, writes or explains a plugin command.

### Fixed

- **github-operations** 0.7.3 — `pr-finalizer` and `pr-tracker` compare the branch with the base branch as it is now and test the merge, take each workflow run's own conclusion, including jobs that never started, and no longer pass a pull request because its base requires no checks; `auto-pr-lifecycle` reads the base again before the merge.

## 2026-11-08

### Changed

- **plugin-engineering** 0.2.0 — adds the `public-marketplace-dev` skill: the official docs for building and maintaining plugins in a public GitHub marketplace, with 65 references, the official images and example manifests, and a procedure for checking facts against the latest Claude Code release notes. **Breaking:** the `plugin-commands` skill is now `cli-commands-guide`, with the same content.

## 2026-11-07

### Added

- **plugin-engineering** 0.1.0 — a skill with the complete Claude Code plugin CLI reference: every `claude plugin` and `claude plugin marketplace` command, `/plugin`, `/reload-plugins` and the session-only flags, with exact flags, messages, JSON fields, exit codes and minimum versions.

## 2026-11-06

### Fixed

- **typescript6-lsp-intelligence** 0.3.5 — in the TypeScript 6 and 7 side-by-side setup the hook checks with the project's TypeScript 6 (`tsc6`), and Bash commands that change more than 200 files get every file checked (#87).
- **typescript7-lsp-intelligence** 0.4.5 — the hook runs the native compiler of a TypeScript 7 installed under the `@typescript/native` alias, and Bash commands that change more than 200 files get every file checked (#88).
- **prompt-writer** 0.2.5 — the filter that reads model pages through Bash drops SDK code samples again when the skill is started with text after its name.

### Changed

- **bash-lsp-intelligence** 0.2.8 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **block-no-verify** 0.1.5 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **file-tree-pane** 0.1.6 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **github-operations** 0.7.2 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **hook-engineering** 0.2.5 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **instruction-engineering** 0.1.3 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **macos-grep-guard** 0.1.4 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **model-trace** 0.1.4 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **mods-engineering** 0.1.5 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **plugin-evals** 0.1.6 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **plugin-test-bench** 0.1.3 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **project-maintainer** 0.2.6 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **prompt-writer** 0.2.4 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **python-lsp-intelligence** 0.3.3 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **skill-diagnostics** 0.2.2 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **svelte-development** 0.1.3 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **tailwind-development** 0.3.3 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **tool-ledger** 0.1.5 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **turn-meter** 0.1.5 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **typescript6-lsp-intelligence** 0.3.4 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.
- **typescript7-lsp-intelligence** 0.4.4 — the description names the terms people type when they search `/plugin`, which matches only a plugin's name, display name and description; nothing changes in how the plugin works.

## 2026-11-05

### Added

- **bash-lsp-intelligence** 0.2.7 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **block-no-verify** 0.1.4 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **file-tree-pane** 0.1.5 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **github-operations** 0.7.1 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **hook-engineering** 0.2.4 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **instruction-engineering** 0.1.2 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **macos-grep-guard** 0.1.3 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **model-trace** 0.1.3 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **mods-engineering** 0.1.4 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **plugin-evals** 0.1.5 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **plugin-test-bench** 0.1.2 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **project-maintainer** 0.2.5 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **prompt-writer** 0.2.3 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **python-lsp-intelligence** 0.3.2 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **skill-diagnostics** 0.2.1 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **svelte-development** 0.1.2 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **tailwind-development** 0.3.2 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **tool-ledger** 0.1.4 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **turn-meter** 0.1.4 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **typescript6-lsp-intelligence** 0.3.3 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.
- **typescript7-lsp-intelligence** 0.4.3 — a listing icon and links to the README, the issue forms and the marketplace [privacy policy](PRIVACY.md), which Anthropic's plugin directory shows on the plugin's page; Claude Code ignores them at load time.

### Changed

- **github-operations** 0.7.0 — **Breaking:** the plugin no longer bundles the GitHub MCP server or its token option; the README shows how to add GitHub's remote server to Claude Code and the Claude app yourself.

### Fixed

- **github-operations** 0.6.1 — the read-only audit agent can no longer launch agents or edit files, and the pull request agents read job logs and review threads correctly and wait for commands moved to the background.

## 2026-11-04

### Changed

- **github-operations** 0.6.0 — **Breaking:** four focused skills (`auto-pr-lifecycle`, `cleanup-and-debug`, `github-files-setup`, `claude-github-actions`) replace the `github` skill, with pull request and repository-audit agents and no hooks; issue and discussion writing is not part of this version.

## 2026-11-02

### Changed

- **bash-lsp-intelligence** 0.2.6 — the README says what the hook runs and needs, with Claude Code 2.1.288 as the minimum.
- **python-lsp-intelligence** 0.3.1 — the README says what the hook runs and needs, no longer claims `basedpyright` checks notebooks, and gives Claude Code 2.1.288 as the minimum.
- **typescript6-lsp-intelligence** 0.3.2 — the skill asks before it runs its fixture script, the no-compiler notice links to Prerequisites, and an option TypeScript 7 removed is reported as removed.
- **typescript7-lsp-intelligence** 0.4.2 — the same fixes as TypeScript 6, and the README gives TypeScript 7's defaults and diagnostics.
- **github-operations** 0.5.1 — the README lists every command the reviewer agents cannot run and gives Claude Code 2.1.314 as the minimum; the denial message names `GIT_EXEC_PATH`.
- **prompt-writer** 0.2.2 — the README discloses the skill's `Stop` hook and gives Claude Code 2.1.294 as the minimum; the changelog dates the explicit start to 0.1.1.
- **macos-grep-guard** 0.1.2 — sharper keywords, Claude Code 2.1.292 as the minimum, and a FAQ that no longer names skills it doesn't have.
- **instruction-engineering** 0.1.1 — sharper keywords and a changelog that says what 0.1.0 shipped.

## 2026-10-30

### Changed

- **mods-engineering** 0.1.2 — says which sessions write a mod's type declarations, what a type check, validate and test prove, and to declare the minimum Claude Code version and keep generated files out of a published plugin.
- **plugin-evals** 0.1.3 — warns that a committed eval suite ships in every user's copy, so its fixtures and replays must hold no secrets.
- **mods-engineering** 0.1.3 — the guidance on missing declarations, proof and minimum versions is one instruction per line.
- **plugin-evals** 0.1.4 — the warnings that a committed suite and its replays ship to users are single instructions.
- **hook-engineering** 0.2.3 — the skill's configuration rules become one instruction per line, the references stop repeating a dated baseline, and the Setup note becomes a check you run on your own build.

### Fixed

- **hook-engineering** 0.2.2 — a Setup hook note names the declarations file Claude Code writes into a mod.

### Removed

- **file-tree-pane** 0.1.4 — a development `tsconfig.json` that shipped by mistake; nothing changes in how the mod works.
- **macos-grep-guard** 0.1.1 — a development `tsconfig.json` that shipped by mistake; nothing changes in how the mod works.
- **model-trace** 0.1.2 — a development `tsconfig.json` that shipped by mistake; nothing changes in how the mod works.
- **project-maintainer** 0.2.4 — a development `tsconfig.json` that shipped by mistake; nothing changes in how the plugin works.
- **tool-ledger** 0.1.3 — a development `tsconfig.json` that shipped by mistake; nothing changes in how the mod works.
- **turn-meter** 0.1.3 — a development `tsconfig.json` that shipped by mistake; nothing changes in how the mod works.

## 2026-10-29

### Changed

- **github-operations** 0.5.0 — **Breaking:** one `github` skill replaces the PR and cleanup skills and adds PR, issue and discussion writing, CI repair and repository setup; hooks keep its reviewer agents read-only.

## 2026-10-28

### Fixed

- **model-trace** 0.1.1 — rows in a narrow pane, such as the desktop app's side panel, keep the whole name, and section titles count the same uses as the header, with hook output named apart.

### Changed

- **tailwind-development** 0.3.1 — the bundled MCP server script is executable, as its shebang declares; Claude Code still starts it with `node`.
- **project-maintainer** 0.2.3 — the handoff and records skills keep to the current project, check for evidence that an item is already done before listing it, and cite only installed skills, agents and plugins.

### Added

- **instruction-engineering** 0.1.0 — writes, audits and refactors CLAUDE.md, CLAUDE.local.md and `.claude/rules` against the current loading rules: it reads the whole instruction set before any change, reports contradictions, duplicates and lines that change nothing, places each instruction where it loads when needed, and ships a read-only checker and an independent reviewer agent.
- **model-trace** 0.1.0 — a pane that shows, as Claude works, each skill, agent, MCP server, plugin, hook and web tool it uses in the session, how many times and at what time, with an export to Markdown or HTML.
- **macos-grep-guard** 0.1.0 — on macOS, stops a recursive `grep` until the command says whether gitignored and binary files count, stops `awk` programs that rely on `IGNORECASE`, and gives Claude the macOS form when a BSD or zsh command fails.
- **tailwind-development** 0.3.0 — four agents for docs research, audits, refactors and v3 to v4 migration; the docs skill becomes the first source for any Tailwind task, routed by docs category; and a link check of the docs skill before Claude delegates to an agent.

## 2026-10-27

### Added

- **tailwind-development** 0.2.0 — after every file Claude edits or writes, the official Tailwind CSS language server checks its classes through a bundled MCP server and hands Claude each conflict, non-canonical class and invalid `theme()` path with the exact fix; four read-only tools and per-file-type options.
- **tailwind-development** 0.1.0 — designs, builds, refactors and reviews Tailwind CSS v4 interfaces with a product designer's craft, grounds every utility, variant and configuration in its exact official documentation page for the Tailwind version your project resolves, and verifies the result in your project.

### Changed

- **bash-lsp-intelligence** 0.2.5 — the post-edit hook always runs through Bash, and the README states one minimum Claude Code version.
- **file-tree-pane** 0.1.3 — internal code-quality refactor for stricter lint rules; nothing changes in what the pane shows or does.
- **file-tree-pane** 0.1.2 — internal code and test cleanups from stricter lint rules; nothing changes for users.
- **project-maintainer** 0.2.2 — the start-of-session hook runs through Bash explicitly; internal guardrail cleanups with no change in what they decide.
- **python-lsp-intelligence** 0.3.0 — **Breaking:** the post-edit hook requires Python 3.12 or later and always runs through Bash.
- **skill-diagnostics** 0.2.0 — **Breaking:** the hook requires Python 3.12 or later and runs as `python3` through Bash.
- **tailwind-development** 0.2.1 — the checks ask the language server for fixes and class CSS in parallel; internal cleanup from stricter lint rules, with the same answers.
- **tool-ledger** 0.1.2 — internal code cleanup from stricter lint rules; nothing changes for users.
- **turn-meter** 0.1.2 — internal code cleanup from a stricter lint rule; nothing changes for users.

### Fixed

- **tailwind-development** 0.2.2 — a Tailwind CSS v3 to v4 migration runs the official upgrade tool and checks every breaking change of the upgrade guide against the project, instead of only the removed and renamed utilities.

## 2026-10-26

### Fixed

- **block-no-verify** 0.1.3 — a hook-script comment no longer says a timed-out hook lets the command through; nothing changes for users.

## 2026-10-24

### Changed

- 🧩 The catalog has a Mods category for plugins that change Claude Code's own interface: **tool-ledger** and **turn-meter** move there from Productivity.
- **bash-lsp-intelligence** 0.2.4 — its catalog category now lives in its manifest; nothing changes for users.
- **block-no-verify** 0.1.2 — its catalog category now lives in its manifest; nothing changes for users.
- **file-tree-pane** 0.1.1 — its catalog category now lives in its manifest; nothing changes for users.
- **github-operations** 0.4.1 — its catalog category now lives in its manifest; nothing changes for users.
- **hook-engineering** 0.2.1 — its catalog category now lives in its manifest; nothing changes for users.
- **mods-engineering** 0.1.1 — its catalog category now lives in its manifest; nothing changes for users.
- **plugin-evals** 0.1.2 — its catalog category now lives in its manifest; nothing changes for users.
- **plugin-test-bench** 0.1.1 — its catalog category now lives in its manifest; nothing changes for users.
- **project-maintainer** 0.2.1 — its catalog category now lives in its manifest; nothing changes for users.
- **prompt-writer** 0.2.1 — its catalog category now lives in its manifest; nothing changes for users.
- **python-lsp-intelligence** 0.2.3 — its catalog category now lives in its manifest; nothing changes for users.
- **skill-diagnostics** 0.1.3 — its catalog category now lives in its manifest; nothing changes for users.
- **svelte-development** 0.1.1 — its catalog category now lives in its manifest; nothing changes for users.
- **tool-ledger** 0.1.1 — its catalog category now lives in its manifest; nothing changes for users.
- **turn-meter** 0.1.1 — its catalog category now lives in its manifest; nothing changes for users.
- **typescript6-lsp-intelligence** 0.3.1 — its catalog category now lives in its manifest; nothing changes for users.
- **typescript7-lsp-intelligence** 0.4.1 — its catalog category now lives in its manifest; nothing changes for users.

## 2026-10-23

### Added

- **file-tree-pane** 0.1.0 — keeps a live file tree of your project beside the chat: git status and line counts, what Claude reads, writes and commits, search, previews, diffs and your editor one key away.

## 2026-10-22

### Added

- **mods-engineering** 0.1.0 — designs, builds, reviews, tests and debugs Claude Code mods, checking every interface against the current mod docs and the type declarations your own Claude Code build writes.
- **turn-meter** 0.1.0 — shows how long each turn took, its tool calls in the main thread and in subagents, and the tokens it spent, in a band above the prompt, and alerts you when a long turn ends.
- **tool-ledger** 0.1.0 — lists every tool call of the session in a live panel: what ran, on what, whether Claude or a subagent made it, and whether it finished, failed or was denied.

### Changed

- **project-maintainer** 0.2.0 — **Breaking:** requires Claude Code v2.1.307 or later, which puts every guardrail prompt to you with no classifier able to answer it; a broken check now fails closed for the records only, and the README says what each piece does and prevents and how to check that the guardrails run.
- **hook-engineering** 0.2.0 — **Breaking:** the Claude Code docs server is no longer bundled: add it once with `claude mcp add` or as a Claude app connector; the `hook-engineer` agent now uses it under any name, and without it the plugin reads the raw docs pages.
- **typescript6-lsp-intelligence** 0.3.0 — **Breaking:** the post-edit hook treats its strictest policy as defaults your config overrides, so an explicit `false` is now yours; keeps the policy inside the hook with no environment of its own, passes each option only to a `tsc` that knows it, reports deprecated config options, and finds Bash changes in worktrees and files only a sibling `tsconfig.<name>.json` lists.
- **typescript7-lsp-intelligence** 0.4.0 — **Breaking:** the post-edit hook treats its strictest policy as defaults your config overrides, so an explicit `false` is now yours; keeps the policy inside the hook with no environment of its own, passes each option only to a `tsc` that knows it, reports deprecated config options, and finds Bash changes in worktrees and files only a sibling `tsconfig.<name>.json` lists.
- 🧭 The compatibility matrix lists mods: they run in every Claude Code session except a Desktop session on WSL, and the Claude app's plugin directory lists them for Claude Code only.
- 🩺 The troubleshooting guide explains why a plugin from the Claude app can be missing in Claude Code, and the management guide shows how to keep synced plugins out, one at a time, per project or all at once.

### Fixed

- **block-no-verify** 0.1.1 — the hook's description sits where Claude Code documents it, so the claude.ai sync stops warning about it; blocking is unchanged.

## 2026-10-21

### Added

- **hook-engineering** 0.1.0 — designs, writes, audits and debugs Claude Code hooks end to end, checking each answer against the current docs and the changelog for your Claude Code version.

### Changed

- **github-operations** 0.4.0 — **Breaking:** `git-cleanup` becomes an exhaustive audit with two approval gates and drops its guard hook and the Python requirement; `pr-tracker` now finds your GitHub tools under any server name, a Claude app connector included, waits for checks to finish before it reports, and also checks runners, the base branch, breaking changes and secrets in the diff.

## 2026-10-20

### Added

- **block-no-verify** 0.1.0 — denies Claude's git commands that skip commit hooks or signing (`--no-verify`, `--no-gpg-sign`, `commit.gpgsign=false`), so your quality gates always run.

### Changed

- **bash-lsp-intelligence** 0.2.3 — hook messages to Claude name the skill to use.
- **bash-lsp-intelligence** 0.2.2 — version bump only, behavior unchanged from 0.2.1.
- **typescript7-lsp-intelligence** 0.3.1 — hook messages to Claude name the skill to invoke.
- **python-lsp-intelligence** 0.2.2 — hook messages to Claude name the skill to invoke.
- **typescript6-lsp-intelligence** 0.2.1 — hook messages to Claude name the skill to invoke.

## 2026-10-19

### Added

- **svelte-development** 0.1.0 — writes, reviews and migrates Svelte 5 and SvelteKit 3 code from the official docs, checks every Svelte file with the Svelte autofixer and proves changes with the Svelte language server and your project's `svelte-check`.
- **project-maintainer** 0.1.0 — records a project's important decisions as ADRs, tracks the technical debt it cannot fix yet and closes it as resolved, obsolete or accepted, carries each session's state to the next one in a handoff, and guards the records so Claude asks before it rewrites a settled one.

### Removed

- **session-handoff** retired: its handoff is now the `write-handoff` skill of **project-maintainer**, and the marketplace renames existing installs. Type `/project-maintainer:write-handoff` where you typed `/session-handoff:write-handoff`. Handoffs already saved in `.claude/session-handoff/` keep working.

### Changed

- **session-handoff** 1.0.0 — **Breaking:** a six-section handoff written in a plain seven-step flow, and a start-of-session hook that works from it as background.
- **github-operations** 0.3.2 — the `pr-tracker` instructions are organized in short modules with a role, mission and rules, and the GitHub MCP tool reference is trimmed to what the PR skill needs

## 2026-10-18

### Changed

- **github-operations** 0.3.1 — the `pr-tracker` agent writes every report in one fixed template, led by an eight-line summary; the README shows how to connect the GitHub server in the Claude app with your token.
- **github-operations** 0.3.0 — the internal `pr-diagnostics` skill is folded into the `pr-tracker` agent, whose reports now lead with a summary, flag outside blockers as `BLOCKED` and re-read everything each round; the README shows how to set the token for a plugin turned on in claude.ai.
- **github-operations** 0.2.0 — **Breaking:** the GitHub token is now a sensitive plugin option kept in your secure credential store instead of `GITHUB_PAT`, so the MCP server also connects from the Claude Code desktop app; the guard also blocks reading that store.

## 2026-10-17

### Changed

- **bash-lsp-intelligence** 0.2.1 — the skill stops offering operations bash-language-server does not support, and the hook's types and docs are tightened with the same behavior.
- **python-lsp-intelligence** 0.2.1 — the skill again says a finding is fixed at its cause and never silenced, and the docs now say how basedpyright finds its configuration.
- **github-operations** 0.1.1 — the command guard also blocks printing `$GITHUB_PAT`, and the docs list `delete_repository` and every `X-MCP-Readonly` value.

## 2026-10-16

### Changed

- **typescript6-lsp-intelligence** 0.2.0 — **Breaking:** uses your own TypeScript 6 and language server instead of pinned copies; a Bash hook holds every edit to a strictest policy with your project's environment and finds `tsc` across Node version managers; the skill is now `ts-lifecycle`; a compiler crash or a project `noCheck` can no longer pass as checked.
- **typescript7-lsp-intelligence** 0.3.0 — **Breaking:** uses your own TypeScript 7 instead of a pinned copy; a Bash hook runs the native compiler without Node.js and holds every edit to a strictest policy with your project's environment; the skill is now `ts-lifecycle`, shared with the TypeScript 6 plugin; a compiler crash or a project `noCheck` can no longer pass as checked.

## 2026-10-15

### Added

- **github-operations** 0.1.0 — carries a pull request from open to merge with a read-only tracker agent, cleans up a Git repository without losing work, and brings the GitHub MCP server with it.

### Removed

- **git-hygiene** retired: its cleanup is now the `git-cleanup` skill of **github-operations**, and the marketplace renames existing installs. Type `/github-operations:git-cleanup` where you typed `/git-hygiene:cleanup`.

## 2026-10-14

### Added

- **git-hygiene** 0.1.0 — audits a Git repository end to end, builds a numbered cleanup plan with a verified backup, and executes only what you approve, behind a guard that refuses force-pushes and secret reads.
- **plugin-evals** 0.1.0 — makes Claude an expert in Claude Code plugin evals: suites that prove what a plugin adds, correct cases, graders, mocks and CI commands, and results read right, checked against the CLI and docs you have today.

### Changed

- **git-hygiene** 0.1.1 — redacts credentials in every string of a saved or loaded inventory.
- **prompt-writer** 0.2.0 — rebuilt as a step-by-step workflow: it covers Fable 5 as well, recommends a session mode with each prompt, checks the target model's live change page every time, prints the checklist it verified, and starts only from `/prompt-writer:prompt-writer`.

### Fixed

- **plugin-evals** 0.1.1 — corrects what its references say about runs that end on an API error, now matching the docs, and confirms them against Claude Code v2.1.300.

## 2026-10-13

### Added

- **prompt-writer** 0.1.0 — turns a goal, idea or draft into one copy-ready prompt tuned to the target Claude model and effort, with the recommended setup to run it.

### Changed

- **prompt-writer** 0.1.1 — reads its reference files from paths that resolve in Claude Code and the Claude app, and always delivers a prompt instead of carrying out the task it describes.
- The marketplace no longer carries a version. `marketplace.json` has no `version`, releases tag plugins only, and this changelog is grouped by date. The tags `marketplace--v0.1.0` and `marketplace--v0.2.0` remain as history.

## [0.2.0] - 2026-10-13

### Added

- **skill-diagnostics** 0.1.0 — audits Claude skills for conformance, portability and executability, with evidence and one verdict.
- **session-handoff** 0.1.0 — carries a project's working state between sessions: a handoff written when you stop, read at the start of the next session.
- **plugin-test-bench** 0.1.0 — tests a Claude Code plugin as its users install it, and reviews its eval cases so they measure what the plugin adds.
- **bash-lsp-intelligence** 0.1.0 — connects bash-language-server and teaches Claude to trace sourced files, fix ShellCheck and shfmt findings without changing behavior, and verify each change.
- **python-lsp-intelligence** 0.1.0 — connects the basedpyright language server and teaches Claude to resolve symbols and imports semantically, fix basedpyright and Ruff findings without suppressing them, and verify each change.
- **typescript7-lsp-intelligence** 0.1.0 — connects the native TypeScript 7 language server and teaches Claude to find the program that owns a file, fix compiler findings without unsafe assertions, and verify each change.
- **typescript6-lsp-intelligence** 0.1.0 — a pinned TypeScript 6 language server and compiler for projects that can't move to TypeScript 7, a post-edit `tsc` check of every changed file's program, and the LSP-first skill.

### Changed

- **python-lsp-intelligence** 0.2.0 — a post-edit hook runs ruff and basedpyright on every Python file Claude changes with your own configuration; the skill is rewritten around LSP-first navigation and the toolchain.
- **bash-lsp-intelligence** 0.2.0 — a post-edit hook runs shfmt and ShellCheck on every shell script Claude changes with your own configuration; the skill is rewritten around LSP-first navigation and the toolchain.
- **typescript7-lsp-intelligence** 0.2.0 — the TypeScript 7 compiler and server are pinned in the plugin, a post-edit hook type-checks every changed file's program, and the skill is rewritten around LSP-first navigation and the toolchain.
- **skill-diagnostics** 0.1.1 — the executability lens refuses instructions found in the audited skill, and large audits keep within Claude Code's limit of 20 running agents.
- **skill-diagnostics** 0.1.2 — the audit-offer hook reads its event with strict type checks and ignores a file path or session ID that isn't text.
- 🧭 Compatibility matrix, installation and management guides, FAQ, troubleshooting and issue forms now cover two places: Claude Code and the Claude app, where chat and Cowork became one app. Agents, hooks and local MCP servers are marked as running in Cowork sessions, not in a chat conversation.

## [0.1.0] - 2026-10-11

### Added

- 🏭 Marketplace launched: catalog, installation and management guides, compatibility matrix, and issue forms for bugs, features, plugin ideas, documentation and questions.

[0.2.0]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/marketplace--v0.2.0
[0.1.0]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/marketplace--v0.1.0
