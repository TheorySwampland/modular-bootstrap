# 输入布局说明

本文件说明 `source/` 的本地布局与上游打包方式的差异。来源和使用边界见 [输入说明](README.md)。

## 上游布局

上游每轮研究包都把前一轮完整复制进自己的 `inputs/`，形成 13 层嵌套：`kappa_round17/inputs/kappa_round16/inputs/…/round5/inputs/round4/`。第 18、19 轮和构造比较另外复制了部分前序文件，并嵌入了三个 ZIP。

## 本地布局

2026-10-18 起，每轮只占一个同级目录，不再含 `inputs/`：

| 目录 | 内容 |
| --- | --- |
| `source/round-01/` 至 `source/round-19/` | 各轮自身的文件 |
| `source/comparison/` | 构造比较 |
| `source/reference/` | 早期定量输入 |

## 迁移规则

* 第 5–16 轮从第 17 轮的嵌套 `inputs/` 中逐层移出，放到 `source/round-05/` 至 `source/round-16/`。
* 以下副本已删除，因为它们与保留的文件逐字节相同；`manifest.json` 的 `deduplicated_files` 记录了每个副本对应的保留位置：
    * 嵌套的 `round4/` 与 `source/round-04/` 中的同名文件相同。
    * 第 18 轮的 `inputs/round16_replay/` 与 `round17_analysis.md`，以及第 19 轮的 `inputs/round10/`、`inputs/round13/` 和 `inputs/round18/`，都与对应轮次目录中的同名文件相同。
    * 三个嵌入 ZIP（`round17.zip`、`no_theta_half_open_kappa_comparison.zip` 和 `conjecture_D_kappa_round13.zip`）的每个成员都与展平后对应目录中的文件相同。
* 以下文件已改写，`manifest.json` 中保留上游 `sha256`，另记 `local_sha256` 和 `local_change`：
    * 第 5–13 轮的验证程序：`--replay-prior` 指向的路径从 `inputs/<前一轮>` 改为同级的 `../round-NN/`。
    * `source/round-08/prior-replay.json`：在新布局下重新生成。与原记录相比，回放输出相同，只有脚本路径标签不同。

## 历史路径

上游正文、`dependency-preservation.json`、`provenance.json` 和各轮 `manifest.json` 中的 `inputs/...` 路径保持原文。把其中的 `inputs/kappa_roundN/` 或 `inputs/roundN/` 读作同级的 `source/round-NN/`。第 15 轮 `exploratory/` 中的 `/mnt/data/...` 是上游作者环境中的绝对路径，同样保持原文。

## 迁移验证

* 所有保留文件与 `manifest.json` 的 `sha256` 或 `local_sha256` 一致。
* 在副本中运行 `verify_round13.py --verify --replay-prior`，逐层回放第 13 轮到第 4 轮，全部通过，且没有改动任何文件。
* 第 14、15、16、18、19 轮和构造比较的验证程序全部通过。
* 第 17 轮的 `verify_cusp_packet.py` 重新生成的证书除耗时字段外与存档一致。
* 第 1–3 轮没有重跑。
