/* The site entry is bilingual without changing its relative article links. */
document.addEventListener("DOMContentLoaded", () => {
    const choices = document.querySelectorAll("[data-site-language]");
    const translations = document.querySelectorAll("[data-language]");
    const storageKey = "modular-bootstrap-language";

    function selectLanguage(language) {
        const selected = language === "zh" ? "zh" : "en";
        document.documentElement.lang = selected === "zh" ? "zh-CN" : "en";
        const title = document.documentElement.dataset[selected === "zh" ? "titleZh" : "titleEn"];
        if (title) document.title = title;
        translations.forEach(element => {
            element.hidden = element.dataset.language !== selected;
        });
        choices.forEach(button => {
            button.setAttribute("aria-pressed", String(button.dataset.siteLanguage === selected));
        });
        try {
            localStorage.setItem(storageKey, selected);
        } catch {
            // Switching remains available with private or disabled storage.
        }
    }

    choices.forEach(button => {
        button.addEventListener("click", () => selectLanguage(button.dataset.siteLanguage));
    });

    let initialLanguage = document.documentElement.lang.startsWith("zh") ? "zh" : "en";
    try {
        const saved = localStorage.getItem(storageKey);
        if (saved === "en" || saved === "zh") initialLanguage = saved;
    } catch {
        // Use the language of the static document.
    }
    selectLanguage(initialLanguage);
});
