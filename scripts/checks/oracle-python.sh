#!/usr/bin/env bash
set -euo pipefail

# CI glue for the plugin tests, so none of them skips (.claude/rules/plugins/testing.md):
#   - puts first on PATH a Python <version> venv whose python3 imports ruamel.yaml, the oracle of
#     skills-engineering's differential frontmatter test, at the version uv.lock pins;
#   - exports PYTHON_BELOW_FLOOR, a Python 3.11, for the tests that plugin scripts refuse to run
#     below the 3.12 floor.
# The tests run the oracle as `python3 -I`, which ignores PYTHONPATH but reads the venv's .pth
# files, so a .pth points at the package uv already unpacked; nothing is installed with pip.
# Usage: oracle-python.sh <version>, in a GitHub Actions step (writes GITHUB_PATH and GITHUB_ENV).
# It refuses to run outside GitHub Actions: on a maintainer's machine it would install Pythons that
# outlive the run. Locally the below-the-floor tests skip; reproduce Floors as testing.md says.

version="${1:?usage: oracle-python.sh <python version>}"
if [[ ${GITHUB_ACTIONS:-} != true ]]; then
  echo "oracle-python.sh: runs only in GitHub Actions (GITHUB_ACTIONS=true); nothing installed" >&2
  exit 1
fi
venv="${RUNNER_TEMP:?RUNNER_TEMP is unset; run this in GitHub Actions}/oracle-python-${version}"

root="$(git rev-parse --show-toplevel)"
cd "${root}"
locked="$(uv export --locked --no-hashes --no-emit-project --all-groups)"
ruamel="$(grep -i '^ruamel-yaml==' <<< "${locked}")"

# --no-bin: nothing reads python3.X links, and uv would add them to ~/.local/bin by default.
uv python install --no-bin 3.11 "${version}"
uv venv --quiet --no-project --python "${version}" "${venv}"
site="$(uv run --no-project --python "${version}" --with "${ruamel}" python -c \
  'import pathlib, ruamel.yaml; print(pathlib.Path(ruamel.yaml.__file__).parents[2])')"
purelib="$("${venv}/bin/python" -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
printf '%s\n' "${site}" > "${purelib}/ruamel-oracle.pth"
"${venv}/bin/python3" -I -c 'import ruamel.yaml, sys; print(sys.version, ruamel.yaml.__version__)'

below="$(uv python find --no-project 3.11)"
printf '%s/bin\n' "${venv}" >> "${GITHUB_PATH:?}"
printf 'PYTHON_BELOW_FLOOR=%s\n' "${below}" >> "${GITHUB_ENV:?}"
