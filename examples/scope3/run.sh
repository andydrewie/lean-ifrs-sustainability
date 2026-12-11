#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
set -eu
cd "$(dirname "$0")/../.."
compiled=$(mktemp -d)
trap 'rm -rf "$compiled"' EXIT
lean -o "$compiled/ReviewLogic.olean" ReviewLogic.lean
cd examples/scope3
export LEAN_PATH="$compiled"
lean -o "$compiled/PairedReports.olean" PairedReports.lean
lean --run Run.lean "$@"
