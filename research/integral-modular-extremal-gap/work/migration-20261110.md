# Migration 2026-11-10

The repository moved from `$HOME/Project/Research/modular-bootstrap/` to `$HOME/Project/Research/Topic/modular-bootstrap/` on 2026-11-10, when `$HOME/Project/Research/` was split into category directories. The full mapping is `$HOME/Project/Research/.archive/migration/migration.yaml`.

`work/physical-obstacle-profile.json` still records the old path. It carries hashes of its own that may cover the recorded paths, so it keeps its original bytes.

Read `$HOME/Project/Research/modular-bootstrap/` in it as `$HOME/Project/Research/Topic/modular-bootstrap/`.

A check that opens the recorded paths runs after temporarily linking the old location; remove the link afterwards:

```sh
ln -s "$HOME/Project/Research/Topic/modular-bootstrap" "$HOME/Project/Research/modular-bootstrap"
# run the check
rm "$HOME/Project/Research/modular-bootstrap"
```
