document.addEventListener("DOMContentLoaded", async () => {
  const input = document.getElementById("ku-query");
  if (!input) return;
  const list = document.getElementById("ku-results");
  const count = document.getElementById("ku-count");
  try {
    const response = await fetch("_static/ku-index.json");
    if (!response.ok) throw new Error("index unavailable");
    const data = await response.json();
    const normalize = s => s.normalize("NFKC").toLowerCase();
    function render() {
      const query = normalize(input.value.trim()).split(/\s+/).filter(Boolean);
      const found = data.filter(d => query.every(q => normalize(d.search).includes(q)));
      list.replaceChildren();
      count.textContent = found.length + " 件";
      for (const d of found) {
        const item = document.createElement("li");
        const a = document.createElement("a");
        a.href = d.url;
        a.textContent = d.title + " — " + d.title_en;
        item.append(a, document.createTextNode(" (" + d.status + ")"));
        list.append(item);
      }
    }
    input.addEventListener("input", render);
    render();
  } catch (error) {
    count.textContent = "検索索引を読み込めません。知識一覧をご利用ください。";
  }
});
