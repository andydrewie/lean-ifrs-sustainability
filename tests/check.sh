#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
# From the repository root: sh tests/check.sh
set -eu
cd "$(dirname "$0")/.."
compiled=$(mktemp -d)
trap 'rm -rf "$compiled"' EXIT
lean -o "$compiled/ReviewLogic.olean" ReviewLogic.lean
LEAN_PATH="$compiled" lean --run tests/MethodControls.lean
