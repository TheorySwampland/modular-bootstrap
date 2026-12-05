# Migration

## Language Tag

2026-12-06 起，中文模板的语言标签由 `zh-CN` 改为 `zh`：

* `template/ENTRY.zh-CN.md` → [`template/ENTRY.zh.md`](ENTRY.zh.md)
* `template/ENTRY.lean.alpha.zh-CN.md` → [`template/ENTRY.lean.alpha.zh.md`](ENTRY.lean.alpha.zh.md)

`archive/modular-bootstrap-conjecture-d/input/source-manifest.json` 的 `entry_template` 仍写旧名。它记录提交 `77ead81` 中该模板的路径与 SHA-256，改动会使来源无法核对；按上表对照即可。
