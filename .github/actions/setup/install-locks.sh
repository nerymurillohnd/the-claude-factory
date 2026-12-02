#!/usr/bin/env bash
# The setup action's first step: the npm that devEngines requires, the Python from .python-version,
# and the same `npm run setup` a maintainer runs (npm ci, each plugin's own lockfile, uv sync with
# the tools group), so CI and local setup can't drift apart. Runs from the repository root.
set -euo pipefail

# devEngines holds a caret range; the exact version it names is installed, so CI stays pinned.
# Any other range form would install a floating npm, so it stops the job instead.
# Node 26 ships npm 11, and no lockfile can hold the npm that installs the lockfile.
npm_range="$(node -p 'require("./package.json").devEngines.packageManager.version')"
if [[ ! ${npm_range} =~ ^\^([0-9]+\.[0-9]+\.[0-9]+)$ ]]; then
  echo "install-locks: devEngines.packageManager.version is ${npm_range}, not ^X.Y.Z" >&2
  exit 1
fi
npm_version="${BASH_REMATCH[1]}"
# Installed outside the checkout, where devEngines doesn't apply to the npm being replaced.
(cd "${RUNNER_TEMP:?runs only on a GitHub Actions runner}" && npm install -g "npm@${npm_version}" --no-audit --no-fund)
uv python install
npm run setup
