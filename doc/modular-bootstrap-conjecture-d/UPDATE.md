# 更新指南

工作目录是 `doc/modular-bootstrap-conjecture-d/`。项目维护两篇独立编号的双语文稿：谱隙族与猜想 D 的反例（Theorem 2.2），以及平滑 BTZ 熵（Proposition 2.3）。正文按数学论证组织，历史版本由 Git 保存。

## 文件入口

| 内容 | 谱隙文稿 | 熵文稿 |
| --- | --- | --- |
| 英文 PDF 入口 | `blueprint/src/gap.tex` | `blueprint/src/entropy.tex` |
| 中文 PDF 入口 | `blueprint/src/gap-zh.tex` | `blueprint/src/entropy-zh.tex` |
| 英文正文与摘要 | `blueprint/src/gap/` | `blueprint/src/entropy/` |
| 中文正文与摘要 | `blueprint/src/gap/zh/` | `blueprint/src/entropy/zh/` |
| 英文 PDF | `output/pdf/gap.pdf` | `output/pdf/entropy.pdf` |
| 中文 PDF | `output/pdf/gap-zh.pdf` | `output/pdf/entropy-zh.pdf` |
| 英文网页 | `blueprint/web/en/gap/` | `blueprint/web/en/entropy/` |
| 中文网页 | `blueprint/web/zh/gap/` | `blueprint/web/zh/entropy/` |

每篇的 `content.tex` 列出其章节输入。输入路径相对 `blueprint/src/`，例如 `\input{entropy/section/statement}`。PDF 与网页读取同一正文；网站通过共同首页和配套文稿导航连接两篇文章。Lean 源码浏览器位于网站的 `source/`，下载文件位于 `pdf/`。

## 修改正文

先确定变化属于哪篇文章。谱隙文稿完整解释 Thm 2.2 对每个充分大实数 $a$ 的构造，中心荷为 $c=12a+1$；熵文稿解释同一固定谱隙族的两条极限及平滑熵展开，并用固定截断值的一致构造证明它们。谱族先于平滑核和展开阶数选定。共同技术在谱隙文稿中详细给出，熵文稿重述足够使用的条件并指出来源。

同步修改同一篇文章的中英文文本，保留相同的数学表达式、量词、标签、定理环境、`\lean` 声明及 `\uses`、`\proves` 关系。两篇文章之间不要求标签或公式相同。术语尽量标准，必要时首次出现附英文；允许翻译公式内 `\text{...}` 的普通文字。

多行但只有一个编号的恒等式使用 `equation` 内嵌 `aligned`。这使整条公式保持在同一页，也避免 plasTeX 对嵌套计数环境或特殊换行命令的编号差异。正文的普通分页命令只影响 PDF；修改后仍要检查网页。

```sh
uv sync
make source-check
make all
uv run python script/validate_output.py
make serve
```

只重建一份 PDF 时可使用：

```sh
uv run python script/build.py pdf --article entropy --language zh
```

`make all` 是交付与发布入口，生成四份 PDF 和完整网站。打开 <http://127.0.0.1:8000/> 检查各阅读入口、语言切换及 PDF 下载。

## 更新正式基线

当前固定提交是 `ac9346665002e365ed2eaacc71bf0da5117ab849`，项目为 `research/modular-bootstrap-conjecture-d-lean-3/output`。精确目录树与源码指纹以 `baseline.json` 为准。文档构建从已提交的 Git 对象读取源码，后续工作区改动不会自动进入文稿。

该项目自 2026-12-13 起在 [modular-bootstrap--lean](https://github.com/TheorySwampland/modular-bootstrap--lean) 继续，目录路径不变，本仓只留有此前的历史。改用更新的版本前，先把它的 Git 对象取到本仓：

```sh
git fetch https://github.com/TheorySwampland/modular-bootstrap--lean.git main
```

1. 由研究单元完成正式结果的审阅和提交，再选定完整版本号。比较旧、新版本的定理陈述与正文引用的证明接口：

    ```sh
    git diff <old-source-revision> <reviewed-source-revision> -- ../../research/modular-bootstrap-conjecture-d-lean-3/output
    ```

2. 更新受影响的两种语言、声明映射、证明依赖与对应关系附录。谱隙和熵可在不同模块变化，但同一次发布使用一个明确的项目快照。特别检查固定参数与一致量词、能量约定、后裔和真空计数以及渐近余项阶数。

3. 审阅完毕后更新记录：

    ```sh
    uv run python script/source_browser.py --refresh-baseline --project research/modular-bootstrap-conjecture-d-lean-3/output --source-revision <reviewed-full-commit>
    make source-check
    make all
    ```

4. 更新本文、README、两篇对应关系附录中的版本说明，以及 `work/validation.md` 和机器可读验证结果。验证记录应描述实际执行的检查，不沿用旧版本的页数、散列或浏览器结果。

源码定位检查涵盖所选快照中谱隙库与 BTZ 熵库的声明。它检查声明位置与固定快照，并比较每篇文章自身的中英文公式和引用；它不自动证明文字与形式化命题等价，也不替代研究单元的 Lean 构建与公理审计。完整 clone 保留所需 Git 对象；浅 clone 若缺少指定提交，先补取对应历史。

## 验证

运行 `uv run python script/validate_output.py` 检查四份产物的编号、双语结构、源码链接、下载文件、宏包散列与 PDF 裁边，并重写 `work/output-check.json`。这个命令读取已有构建；修改正文后应先运行 `make all`。视觉复查集中在主定理、改动页和较长公式；只有全局版式变化或抽查发现问题时，再扩大检查范围。

* 源码检查通过，各篇两种语言的标签、数学表达式及证明结构一致。
* 四个 PDF 的最终日志没有未定义引用、缺字、溢出或重复标签。将代表性的改动页渲染为图片，检查标题、公式和页码；启用裁边时用 `pdftoppm -cropbox` 查看实际可见页面。
* 分别比较两篇文章的中英文 PDF 编号，以及 PDF 与网页中的定理、公式和引用编号。
* 自动扫描网页公式和四个 PDF 下载，抽查新增定理的语言切换及 Lean 源码行链接。导航、证明展开和依赖图若有结构变更，再测试相应交互。
* 抽查窄屏；修改路径或发布位置时检查带 URL 前缀的部署。公式允许在局部区域横向滚动，导航与正文不应被裁切。
* 验证源码页来自固定提交；正式检查状态继续引用研究单元已有记录。

## 依赖与发布

Python 依赖由 `pyproject.toml` 和 `uv.lock` 管理；系统提供 Graphviz 和 TeX。英文采用 pdfLaTeX，中文采用 XeLaTeX、CTeX 和 Fandol。共享的五个 Yurie 宏包保存在 `vendor/yurie/`；更新时同时维护上游版本、散列与许可证，并检查脱离个人 TeX 目录的构建。

四个 PDF 入口都采用模板中的 `\usepackage{yurie-dev}` 和 `\yurieDev{ref}`。它提供淡绿色纸面、左上柔绿色页码及默认外边距裁切，不改变正文版心与数学编号。保留 `ref` 选项以维持正常引用功能。网页仅采用对应配色，保持自然滚动。

发布前运行 `make all`，将整个 `blueprint/web/` 目录上传至静态服务器，保留 `en/`、`zh/`、`source/`、`pdf/` 和所有资源。MathJax 从 CDN 加载，需要网络连接。

Git 提交正文、入口、构建脚本、依赖锁文件、基线及当前验证记录。生成的 PDF、HTML、辅助文件、虚拟环境与检查截图不提交。按基础构建、数学内容和交付说明等可审阅主题分批提交。
