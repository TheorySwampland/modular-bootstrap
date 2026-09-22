/* Enhance static language links and the existing leanblueprint controls. */
document.addEventListener("DOMContentLoaded", () => {
    const chinese = document.documentElement.lang.startsWith("zh");
    const label = (english, chineseText) => chinese ? chineseText : english;
    const anchorData = document.getElementById("language-anchors");
    let explicitAnchors = [];
    try {
        const parsed = JSON.parse(anchorData?.textContent || "[]");
        if (Array.isArray(parsed)) explicitAnchors = parsed;
    } catch {
        // The ordinary language links remain useful without anchor metadata.
    }
    const anchors = new Set(explicitAnchors);
    const languageLinks = document.querySelectorAll("[data-language-target]");
    languageLinks.forEach(link => {
        const page = link.getAttribute("href")?.split("#")[0];
        if (!page) return;
        const update = () => {
            let anchor;
            try {
                anchor = decodeURIComponent(location.hash.slice(1));
            } catch {
                anchor = "";
            }
            link.setAttribute("href", page + (anchors.has(anchor) ? location.hash : ""));
        };
        update();
        window.addEventListener("hashchange", update);
    });

    try {
        localStorage.setItem("modular-bootstrap-language", chinese ? "zh" : "en");
    } catch {
        // Reading and language navigation also work when storage is disabled.
    }

    function keyboardButton(element, name) {
        if (!element) return;
        element.setAttribute("role", "button");
        element.setAttribute("tabindex", "0");
        if (name) {
            element.setAttribute("aria-label", name);
            element.setAttribute("title", name);
        }
        element.addEventListener("keydown", event => {
            if (event.key === "Enter" || event.key === " ") {
                event.preventDefault();
                element.dispatchEvent(new MouseEvent("click", { bubbles: true }));
            }
        });
    }

    keyboardButton(document.getElementById("toc-toggle"), label("Show or hide contents", "展开或收起目录"));
    keyboardButton(document.getElementById("showmore-minus"), label("Show less detail", "减少显示细节"));
    keyboardButton(document.getElementById("showmore-plus"), label("Show more detail", "显示更多细节"));
    keyboardButton(document.getElementById("legend_title"), label("Show or hide the legend", "展开或收起图例"));

    document.querySelectorAll(".proof_heading").forEach((heading, index) => {
        const content = heading.parentElement.querySelector(".proof_content");
        if (!content) return;
        content.id ||= `accessible-proof-${index}`;
        heading.setAttribute("aria-controls", content.id);
        keyboardButton(heading, label("Expand or collapse proof", "展开或收起证明"));
        const update = () => heading.setAttribute("aria-expanded", getComputedStyle(content).display !== "none");
        new MutationObserver(update).observe(content, { attributes: true, attributeFilter: ["style", "hidden"] });
        update();
    });

    document.querySelectorAll(".closebtn, .dep-closebtn").forEach(button => {
        button.setAttribute("aria-label", label("Close", "关闭"));
    });
    document.querySelectorAll("button.modal").forEach(button => {
        button.setAttribute("aria-label", button.classList.contains("lean") ? label("Lean declarations", "Lean 声明") : label("Dependencies", "依赖关系"));
    });
    document.querySelectorAll(".prev_up_next a").forEach(link => {
        const icon = link.querySelector("use");
        const reference = icon?.getAttribute("xlink:href") || "";
        const direction = reference.endsWith("arrow-left") ? label("Previous section", "上一节")
            : reference.endsWith("arrow-right") ? label("Next section", "下一节")
            : label("Contents", "目录");
        link.setAttribute("aria-label", `${direction}: ${link.title}`);
    });
});
