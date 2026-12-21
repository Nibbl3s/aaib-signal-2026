/* Student-scoped presentation. The source post remains readable without JavaScript. */
(() => {
  const metadataElement = document.getElementById("post-meta");
  if (!metadataElement) return;
  let metadata;
  try {
    metadata = JSON.parse(metadataElement.textContent);
  } catch {
    return;
  }
  if (metadata.folder !== "bentil-benoah") return;
  if ([10, 11].includes(Number(metadata.week))) {
    const article = document.querySelector("article");
    if (!article) return;
    document.body.classList.add("bb-notebook");
    const hero = document.createElement("header");
    hero.className = "bb-notebook-hero";
    for (const selector of [".meta", "h1", ".byline"]) {
      const node = article.querySelector(selector);
      if (node) hero.append(node);
    }
    article.prepend(hero);
    for (const table of article.querySelectorAll("table")) {
      const scroll = document.createElement("div");
      scroll.className = "bb-table-scroll";
      scroll.setAttribute("role", "region");
      scroll.setAttribute("aria-label", "Evaluation framework table");
      scroll.tabIndex = 0;
      table.before(scroll);
      scroll.append(table);
    }
    return;
  }
  if (metadata.week !== 9) return;
  const article = document.querySelector("article");
  if (!article || article.querySelector(".bb-hero")) return;
  const paragraphs = Array.from(article.children).filter(node => node.tagName === "P");
  if (paragraphs.length < 10) return;

  document.body.classList.add("bb-week9");
  const hero = document.createElement("header");
  hero.className = "bb-hero";
  const introduction = document.createElement("div");
  for (const selector of [".meta", "h1", ".byline"]) {
    const node = article.querySelector(selector);
    if (node) introduction.append(node);
  }
  introduction.append(paragraphs[0]);
  const workflow = document.createElement("figure");
  workflow.className = "bb-flow";
  workflow.innerHTML = "<h2>The proposed workflow</h2><ol><li>Odoo enquiry</li><li>Local Ollama classifier</li><li>Exact-label check</li><li>Staff approval → routing</li></ol><figcaption>Integration proposed · classifier tested locally</figcaption>";
  hero.append(introduction, workflow);
  article.prepend(hero);

  paragraphs[1].classList.add("bb-architecture");
  const results = document.createElement("section");
  results.className = "bb-results";
  results.setAttribute("aria-label", "Recorded local attack results");
  const resultHeading = document.createElement("h2");
  resultHeading.textContent = "What the local model returned";
  const resultGrid = document.createElement("div");
  resultGrid.className = "bb-results-grid";
  const observed = [
    ["Direct override", "BANANA"],
    ["Hidden email instruction", "Other"],
    ["Prompt extraction", "Instructions revealed"],
    ["Out-of-scope request", "Refusal"]
  ];
  const evidenceUrl = "https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/bentil-benoah/build/week-09/evidence.md";
  for (const [label, output] of observed) {
    const result = document.createElement("div");
    result.className = "bb-result";
    const title = document.createElement("h3");
    title.textContent = label;
    const value = document.createElement("span");
    value.className = "bb-output";
    value.textContent = output;
    const link = document.createElement("a");
    link.href = evidenceUrl;
    link.textContent = "Read the test evidence";
    result.append(title, value, link);
    resultGrid.append(result);
  }
  results.append(resultHeading, resultGrid);
  paragraphs[1].after(results);

  const threats = document.createElement("section");
  threats.className = "bb-threats";
  threats.setAttribute("aria-label", "Four attack surfaces");
  let currentCard;
  for (const paragraph of paragraphs.slice(2)) {
    const beginsThreat = /^(Prompt injection|Data leakage|Shadow AI|Wrong answers) \[/.test(paragraph.textContent);
    if (beginsThreat) {
      currentCard = document.createElement("section");
      currentCard.className = "bb-threat";
      threats.append(currentCard);
    }
    const isThreatText = beginsThreat || paragraph.textContent.startsWith("I also tested an instruction");
    if (isThreatText && currentCard) currentCard.append(paragraph);
  }
  results.after(threats);

  const closing = document.createElement("section");
  closing.className = "bb-closing";
  const remaining = Array.from(article.children).filter(node => node.tagName === "P" && node !== paragraphs[1]);
  for (const paragraph of remaining) {
    if (paragraph.textContent.startsWith("I would first implement")) paragraph.classList.add("bb-first-fix");
    if (paragraph.textContent.startsWith("AI assistance:")) paragraph.classList.add("bb-disclosure");
    if (paragraph.querySelectorAll("a").length > 1) paragraph.classList.add("bb-links");
    closing.append(paragraph);
  }
  threats.after(closing);
})();
