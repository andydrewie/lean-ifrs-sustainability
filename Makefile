# SPDX-License-Identifier: Apache-2.0
.PHONY: check
check:
	@set -eu; pin=$$(cat lean-toolchain); expected=$${pin##*:v}; \
	  case "$$(lean --version)" in "Lean (version $$expected,"*) ;; \
	    *) echo "Expected $$pin" >&2; exit 1 ;; esac
	@set -eu; output=$$(mktemp); trap 'rm -f "$$output"' EXIT; \
	  sh examples/scope3/run.sh > "$$output"; \
	  diff -u examples/scope3/sample-output.md "$$output"; \
	  sh examples/scope3/run.sh --matrix > "$$output"; \
	  diff -u examples/scope3/scenario-matrix.tsv "$$output"
	sh tests/check.sh
	python3 tests/test_scope3_cli.py
	python3 tools/check_index.py
	python3 tools/check_coverage.py --check
	python3 tools/overview.py --check
	python3 tools/explorer.py --check
	python3 tools/render_figures.py --check
	python3 examples/inventory/handoff.py --check
	python3 tools/test_monitor_sources.py
