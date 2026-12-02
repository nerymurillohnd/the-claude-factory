#!/usr/bin/env bash
# Claude Code from Anthropic's signed apt repository, at the exact build CLAUDE_CODE_VERSION names
# (set in action.yml). apt verifies the package against the repository key, and the key is checked
# against the fingerprint the setup docs publish
# (https://code.claude.com/docs/en/setup#install-with-linux-package-managers). No sign-in:
# claude plugin validate, test and install need none.
set -euo pipefail

: "${CLAUDE_CODE_VERSION:?set CLAUDE_CODE_VERSION to the Claude Code build to install}"
keyring=/etc/apt/keyrings/claude-code.asc

sudo install -d -m 0755 /etc/apt/keyrings
sudo curl -sSfL --retry 6 https://downloads.claude.ai/keys/claude-code.asc -o "${keyring}"
# signed-by= trusts every key in the file, so it must hold exactly one primary key, this one.
primaries="$(gpg --show-keys --with-colons "${keyring}" \
  | awk -F: '$1 == "pub" { want = 1; next } want && $1 == "fpr" { print $10; want = 0 }')"
if [[ ${primaries} != 31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE ]]; then
  echo "unexpected Claude Code signing keys: ${primaries//$'\n'/ }" >&2
  exit 1
fi
echo "deb [signed-by=${keyring}] https://downloads.claude.ai/claude-code/apt/latest latest main" \
  | sudo tee /etc/apt/sources.list.d/claude-code.list > /dev/null
sudo apt-get update -qq
sudo apt-get install -y -qq "claude-code=${CLAUDE_CODE_VERSION}-1"
installed="$(claude --version)"
if [[ ${installed} != "${CLAUDE_CODE_VERSION} "* ]]; then
  echo "expected Claude Code ${CLAUDE_CODE_VERSION}, got ${installed}" >&2
  exit 1
fi
