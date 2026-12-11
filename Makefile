# SPDX-License-Identifier: Apache-2.0
.PHONY: check
check:
	@set -eu; pin=$$(cat lean-toolchain); expected=$${pin##*:v}; \
	  case "$$(lean --version)" in "Lean (version $$expected,"*) ;; \
	    *) echo "Expected $$pin" >&2; exit 1 ;; esac
	lean ReviewLogic.lean
	python3 tools/check_index.py
	python3 tools/check_coverage.py --check
