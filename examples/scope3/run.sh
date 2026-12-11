#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
set -eu
cd "$(dirname "$0")/../.."
compiled=$(mktemp -d)
trap 'rm -rf "$compiled"' EXIT
lean -o "$compiled/ReviewLogic.olean" ReviewLogic.lean
LEAN_PATH="$compiled" lean --run examples/scope3/PairedReports.lean "$@"
