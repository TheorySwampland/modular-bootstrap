# 更新指南

本文说明如何更新 Conjecture D 的中英文文稿、PDF 和网页。工作目录为 `doc/modular-bootstrap-conjecture-d/`，下文的构建命令均在该目录运行。

## 文件入口

| 内容 | 英文 | 中文 |
| --- | --- | --- |
| PDF 的 TeX 入口 | `blueprint/src/print.tex` | `blueprint/src/print-zh.tex` |
| 网页的 TeX 入口 | `blueprint/src/web.tex` | `blueprint/src/web-zh.tex` |
| 共享于 PDF、网页的正文 | `blueprint/src/section/` | `blueprint/src/zh/section/` |
| 摘要 | `blueprint/src/abstract.tex` | `blueprint/src/zh/abstract.tex` |
| 正文章节清单 | `blueprint/src/content.tex` | `blueprint/src/zh/content.tex` |
| 生成的 PDF | `output/pdf/conjecture-d.pdf` | `output/pdf/conjecture-d-zh.pdf` |
| 生成的网页入口 | `blueprint/web/index.html` | `blueprint/web/zh/index.html` |

两种语言共用 `baseline.json` 指定的 Lean 源码版本、章节标签和公式编号。网页共用 `blueprint/web/source/` 中的源码浏览器。编辑 TeX 源文件即可同时更新对应语言的 PDF 和网页；生成目录中的文件会在下次构建时重写。

## 只更新文字或版式

修改对应的正文、摘要或模板。内容有变化时，同步修改另一语言的相应位置；标点、语序和本地化版式可以不同。使用标准术语，首次出现且有辨识价值时附英文，避免反复加括号。

两版应保持相同的数学表达式、定理结构、`\label`、`\lean`、`\uses` 和 `\proves`。公式内部 `\text{...}` 的文字可以翻译。命题条件、量词、端点约定和参数选取顺序也必须一致，这些语义需要人工核对。

```sh
uv sync
make source-check
make pdf
make web
make serve
```

`make pdf` 生成两份 PDF；只调整单一语言版式时可用 `make pdf-en` 或 `make pdf-zh`。`make web` 始终生成两个语言版本和语言切换入口。打开 <http://127.0.0.1:8000/> 或 <http://127.0.0.1:8000/zh/> 检查结果。

## Lean 基线有变化

先由研究单元确认并提交新的正式结果。基线位于 `../../research/modular-bootstrap-conjecture-d-lean-2/output/`；其证明验证状态见该单元的 `work/STATE.md`，数学含义见 `output/HUMAN-REVIEW.md`。文档构建不会代替 Lean 的编译或公理审计。

1. 查看 `baseline.json` 中的 `last_project_commit`，比较旧基线与已提交的新源码：

    ```sh
    git diff <old-source-commit> HEAD -- ../../research/modular-bootstrap-conjecture-d-lean-2/output
    ```

2. 核对公开定理的假设和结论，以及正文使用的证明步骤。同步更新两种语言的文字、公式、声明名和依赖关系，以及 `traceability.tex` 中的基线提交号、日期和 Lean 版本；需要时更新 `work/` 下的对应关系说明。仅移动文件或重命名声明也可能影响源码链接。

3. 完成上述审阅后，显式记录新基线：

    ```sh
    uv run python script/source_browser.py --refresh-baseline
    make source-check
    ```

    此命令要求 Lean 输出目录已提交且没有未提交改动，并先检查两种语言的对应关系和声明位置，再重写 `baseline.json`。它记录的是维护者已经审阅的版本，不会证明新定理与文稿在语义上等价。

4. 重新构建两份 PDF 和完整网页，完成下面的检查，并更新 `work/validation.md`。若撤销本次文档更新，应同时恢复与旧文稿对应的基线记录。

## 检查结果

* `make source-check` 必须通过。它核对 Lean 源码指纹、引用的声明、两版交叉引用、定理环境和数学表达式；允许翻译公式内部的普通文字。它不能判断译文是否准确，也不运行 Lean。
* 查看 `blueprint/src/.aux/print.log` 和 `print-zh.log`，处理未定义引用、缺字和公式溢出。中文采用 XeLaTeX、CTeX 和 TeX 自带的 Fandol 字体；英文采用 pdfLaTeX。
* 打开两份 PDF，检查目录、定理编号、公式、分页和中文标点。改动涉及版式或字体时，将相关页面渲染为图片检查，不能只依赖文字提取。
* 在浏览器检查首页、修改过的章节、证明展开、依赖图和 Lean 源码链接。切换中英文后应停留在对应章节；检查有标签的定理链接，并至少检查一次窄屏布局。
* 更新验证记录时写明实际执行的检查、结果及基线。旧的浏览器测试记录和对应关系表需要按本次变化重新检查，不能直接当作新结果。

## 依赖有变化

Python 依赖在 `pyproject.toml` 和 `uv.lock` 中。修改依赖后运行 `uv lock`、`uv sync`，再构建两种输出。系统还需要 Graphviz 和 TeX；安装精简 TeX 时，须补齐 CTeX、Fandol 以及 [宏包说明](vendor/yurie/README.md) 列出的标准包和字体。

四个 Yurie 宏包固定在 `vendor/yurie/`，构建会优先使用这些版本。更新它们时保留上游许可证，更新 `manifest.json` 中的提交号和散列，并重新验证脱离个人 TeX 目录的构建。模板来源路径只是出处记录，不是运行时依赖。

若添加章节，在两版正文清单中同步添加对应文件，并使用相同的章节标签。网页语言切换依靠相应页面和标签定位；构建后检查新章节的双向切换和图中的链接。

## 发布与提交

网页是静态文件。将整个 `blueprint/web/` 目录部署到静态服务器，保留 `zh/`、`source/`、样式和脚本的相对目录关系。公式渲染目前从 CDN 加载 MathJax，读者需要网络连接。两份 PDF 可另行上传为下载附件。

Git 中提交 TeX 源码、构建脚本、依赖及锁文件、基线和必要的验证记录。PDF、HTML、`.aux`、虚拟环境和渲染截图已经忽略。按可审阅的主题分批提交，例如构建功能、中英文内容、维护说明与验证记录。部署时使用同一次构建生成的两种语言版本和源码浏览器。
