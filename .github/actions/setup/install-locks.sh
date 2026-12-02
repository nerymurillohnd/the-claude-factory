#!/usr/bin/env bash
# The setup action's first step: the npm that devEngines requires, the Python from .python-version,
# and the same `npm run setup` a maintainer runs (npm ci, each plugin's own lockfile, uv sync with
# the tools group), so CI and local setup can't drift apart. Runs from the repository root.
set -euo pipefail

# devEngines holds a caret range; the exact version it names is installed, so CI stays pinned.
# Node 26 ships npm 11, and no lockfile can hold the npm that installs the lockfile.
npm_version="$(node -p 'require("./package.json").devEngines.packageManager.version.replace(/^\^/, "")')"
# Installed outside the checkout, where devEngines doesn't apply to the npm being replaced.
(cd "${RUNNER_TEMP:?runs only on a GitHub Actions runner}" && npm install -g "npm@${npm_version}" --no-audit --no-fund)
uv python install
npm run setup
