#!/usr/bin/env bash
# ShellCheck, shfmt and actionlint: the same releases the maintainers run, each checked against its
# SHA-256 before it is installed into /usr/local/bin.
set -euo pipefail

bin=/usr/local/bin
cd "${RUNNER_TEMP:?runs only on a GitHub Actions runner}"

get() {
  # get <file> <url> <sha256>
  curl -sSfL --retry 6 -o "$1" "$2"
  echo "$3  $1" | sha256sum --check --strict
}

get shellcheck.tar.xz https://github.com/koalaman/shellcheck/releases/download/v0.11.0/shellcheck-v0.11.0.linux.x86_64.tar.xz \
  8c3be12b05d5c177a04c29e3c78ce89ac86f1595681cab149b65b97c4e227198
tar -xJf shellcheck.tar.xz
sudo install -m 755 shellcheck-v0.11.0/shellcheck "${bin}/shellcheck"

get shfmt https://github.com/mvdan/sh/releases/download/v3.14.1/shfmt_v3.14.1_linux_amd64 \
  76e77641faa025814b77f153b29796b8e6fa2fca03e0c76a691608b86c7ea7bf
sudo install -m 755 shfmt "${bin}/shfmt"

get actionlint.tar.gz https://github.com/rhysd/actionlint/releases/download/v1.7.12/actionlint_1.7.12_linux_amd64.tar.gz \
  8aca8db96f1b94770f1b0d72b6dddcb1ebb8123cb3712530b08cc387b349a3d8
tar -xzf actionlint.tar.gz actionlint
sudo install -m 755 actionlint "${bin}/actionlint"
