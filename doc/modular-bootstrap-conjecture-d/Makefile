.PHONY: all pdf web source-check checkdecls serve

all: pdf web

pdf:
	uv run python script/build.py pdf

web:
	uv run python script/build.py web

source-check:
	uv run python script/source_browser.py --check-only

# Optional: requires the external Lean project and checkdecls to be built.
checkdecls:
	uv run python script/build.py checkdecls --lean-project "$(LEAN_PROJECT)"

serve:
	uv run python script/build.py serve
