.PHONY: all pdf pdf-en pdf-zh web source-check checkdecls serve

all: pdf web

pdf:
	uv run python script/build.py pdf

pdf-en:
	uv run python script/build.py pdf-en

pdf-zh:
	uv run python script/build.py pdf-zh

web:
	uv run python script/build.py web

source-check:
	uv run python script/source_browser.py --check-only

# Optional: requires the external Lean project and checkdecls to be built.
checkdecls:
	uv run python script/build.py checkdecls --lean-project "$(LEAN_PROJECT)"

serve:
	uv run python script/build.py serve
