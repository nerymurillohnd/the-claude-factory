# Changelog

All notable changes to **Svelte Development** are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/2.0.0/), and this plugin adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.3.1] - 2026-12-02

### Fixed

- The `upstream` and `base` metadata of both skills are written without quotes they don't need. Nothing changes in how the plugin works.

## [0.3.0] - 2026-11-26

### Changed

- When svelte-language-server, svelte-check or `@sveltejs/mcp` is missing, the skills give you its install command to run at the prompt after `!`, so Claude sees the result and checks again. Claude still never installs anything itself.
- Errors the project check already reported before a change are no longer only listed: Claude gives each one its cause and fix, fixes it in its own change when you or your project's instructions ask for every error fixed, and offers the fix otherwise.

## [0.2.1] - 2026-11-25

### Changed

- The procedure checklist in `svelte-docs-and-autofixer` now says it is plain text. Nothing changes in how the plugin works.

## [0.2.0] - 2026-11-23

### Changed

- **Breaking:** the plugin now needs Node.js 24 or later to run svelte-language-server, up from Node.js 18. Node.js 24 is the oldest Node.js this marketplace supports for code that runs on your machine. If `node --version` shows an older version, update Node.js before you update the plugin. The `svelte-lsp-intelligence` skill now gives Claude the same minimum.

## [0.1.5] - 2026-11-19

### Fixed

- The `svelte-best-practices` skill now sends Claude to the current source of Astro's Svelte renderer, which moved to the `@astrojs/svelte-renderer` package in `@astrojs/svelte` 9.1.3, and its Astro notes cite `@astrojs/svelte` 9.1.6 and its Node.js 22.23.4 minimum. The docs map no longer lists SvelteKit's removed "Migrating from Sapper" guide.

## [0.1.4] - 2026-11-19

### Changed

- The `svelte-code-auditor` and `svelte-component-editor` agents now open with their role, their expertise and a goal that sums up their existing rules, and mark each section with a plain label instead of a Markdown heading. Their rules, steps, checklists and report formats are unchanged.

## [0.1.3] - 2026-11-06

### Changed

- The plugin's description now names the tools and terms people type when they search for a plugin like this one in `/plugin`, which matches only the plugin's name, display name and description. Nothing changes in how the plugin works.

## [0.1.2] - 2026-11-05

### Added

- A listing icon and links to this README, the issue forms and the marketplace's privacy policy, which Anthropic's plugin directory shows on the plugin's page. Claude Code ignores these fields when it loads the plugin, so nothing changes in how it works.

## [0.1.1] - 2026-10-24

### Changed

- The marketplace now reads this plugin's catalog category from its manifest; nothing changes in how the plugin works.

## [0.1.0] - 2026-10-19

### Added

- `svelte-best-practices` skill: writes, reviews and explains Svelte 5 and SvelteKit 3 code by current practice (runes, snippets, events, routes, load, forms and remote functions, hooks, env, config, adapters and security) and migrates Svelte 4 and SvelteKit 2 projects, with references for the Svelte CLI (`sv`), Astro, Tailwind CSS, the changelogs and known errors in the official docs.
- `svelte-docs-and-autofixer` skill: looks up the official Svelte, SvelteKit and Svelte CLI docs and checks Svelte code with the Svelte autofixer through the plugin's Svelte MCP tools, including code pasted in the chat, and creates Svelte playground links.
- `svelte-lsp-intelligence` skill: answers where a component, prop, function or type is defined, used or called, and what a change would break, through the Svelte language server, and proves a change with the project's own check (`npm run check` or `svelte-check`).
- `svelte-component-editor` agent: writes and edits Svelte components and modules and SvelteKit route files, checking each change against the docs, the autofixer, the language server and the project check before handing it back.
- `svelte-code-auditor` agent: audits Svelte and SvelteKit code without changing your source files (legacy syntax, runes misuse, SvelteKit 2 leftovers, server and client boundary leaks, CSRF and origin settings, unsafe HTML, accessibility, Astro island props, Tailwind CSS 4 setup) and reports findings with file, line, severity and fix.
- Svelte MCP server: the Svelte team's remote server at `https://mcp.svelte.dev/mcp`, with no download or install.
- Svelte language server: `svelteserver` for `.svelte` files, with diagnostics after each edit, when `svelte-language-server` 0.18.5 or later is installed on your `PATH`.

[Unreleased]: https://github.com/nerymurillohnd/the-claude-factory/compare/svelte-development--v0.3.1...HEAD
[0.3.1]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/svelte-development--v0.3.1
[0.3.0]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/svelte-development--v0.3.0
[0.2.1]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/svelte-development--v0.2.1
[0.2.0]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/svelte-development--v0.2.0
[0.1.5]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/svelte-development--v0.1.5
[0.1.4]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/svelte-development--v0.1.4
[0.1.3]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/svelte-development--v0.1.3
[0.1.2]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/svelte-development--v0.1.2
[0.1.1]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/svelte-development--v0.1.1
[0.1.0]: https://github.com/nerymurillohnd/the-claude-factory/releases/tag/svelte-development--v0.1.0
