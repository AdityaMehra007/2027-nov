"""Self-contained interactive HTML Explorer UI for the public-apis FTS5 catalog."""

from __future__ import annotations

from fastapi.responses import HTMLResponse

EXPLORER_HTML = r"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>OMNIVERSE — Public APIs &amp; MCP Explorer</title>
  <style>
    :root {
      --bg: #0b1020;
      --panel: #121a30;
      --border: #223055;
      --text: #e8eefc;
      --muted: #93a4c7;
      --accent: #38bdf8;
      --ok: #34d399;
      --warn: #fbbf24;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      background: radial-gradient(circle at top right, #162347 0%, var(--bg) 55%);
      color: var(--text);
      min-height: 100vh;
    }
    .wrap { max-width: 1200px; margin: 0 auto; padding: 24px 16px 64px; }
    header { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 12px; margin-bottom: 20px; }
    h1 { margin: 0; font-size: 1.65rem; letter-spacing: -0.02em; }
    .sub { color: var(--muted); font-size: 0.92rem; }
    .kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; margin-bottom: 18px; }
    .kpi { background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 14px 16px; }
    .kpi .label { font-size: 0.78rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.05em; }
    .kpi .val { font-size: 1.55rem; font-weight: 700; margin-top: 4px; color: var(--accent); }
    .controls {
      background: var(--panel); border: 1px solid var(--border); border-radius: 12px;
      padding: 14px; display: grid; grid-template-columns: 2fr repeat(4, 1fr); gap: 10px; margin-bottom: 16px;
    }
    @media (max-width: 820px) { .controls { grid-template-columns: 1fr 1fr; } }
    input, select, button {
      background: #0d1528; color: var(--text); border: 1px solid var(--border);
      border-radius: 8px; padding: 9px 11px; font-size: 0.92rem; outline: none;
    }
    input:focus, select:focus { border-color: var(--accent); }
    button { cursor: pointer; font-weight: 600; transition: border-color .15s; }
    button:hover { border-color: var(--accent); }
    .tabs { display: flex; gap: 8px; margin-bottom: 14px; }
    .tab.active { background: var(--accent); color: #06101e; border-color: var(--accent); }
    .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 12px; }
    .card {
      background: var(--panel); border: 1px solid var(--border); border-radius: 12px;
      padding: 14px; display: flex; flex-direction: column; gap: 8px;
    }
    .card-top { display: flex; justify-content: space-between; gap: 8px; align-items: start; }
    .card a { color: var(--accent); font-weight: 700; text-decoration: none; font-size: 1.02rem; }
    .card a:hover { text-decoration: underline; }
    .desc { color: var(--muted); font-size: 0.88rem; line-height: 1.4; flex: 1; }
    .badges { display: flex; flex-wrap: wrap; gap: 6px; }
    .badge { font-size: 0.72rem; padding: 2px 8px; border-radius: 999px; border: 1px solid var(--border); color: var(--muted); }
    .badge.ok { color: var(--ok); border-color: rgba(52,211,153,0.4); }
    .badge.warn { color: var(--warn); border-color: rgba(251,191,36,0.4); }
    .status { color: var(--muted); font-size: 0.85rem; margin-bottom: 10px; }
    .copy { font-size: 0.75rem; padding: 4px 8px; }
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <div>
        <h1>Public APIs &amp; MCP Explorer</h1>
        <div class="sub">SQLite WAL + FTS5 BM25 search &middot; Press <code>/</code> to search</div>
      </div>
      <div class="sub" id="commitInfo">Loading catalog...</div>
    </header>

    <section class="kpis">
      <div class="kpi"><div class="label">Total APIs</div><div class="val" id="kpiApis">—</div></div>
      <div class="kpi"><div class="label">Categories</div><div class="val" id="kpiCats">—</div></div>
      <div class="kpi"><div class="label">MCP Servers</div><div class="val" id="kpiMcp">—</div></div>
      <div class="kpi"><div class="label">No-Auth APIs</div><div class="val" id="kpiNoAuth">—</div></div>
    </section>

    <div class="tabs">
      <button class="tab active" id="tabApis">Public APIs</button>
      <button class="tab" id="tabMcp">MCP Servers</button>
    </div>

    <div class="controls" id="apiControls">
      <input id="q" type="search" placeholder="Search APIs (e.g. weather, stock, ocr, crypto)..." />
      <select id="category"><option value="">All categories</option></select>
      <select id="auth">
        <option value="">Any Auth</option>
        <option value="No">No Auth</option>
        <option value="apiKey">apiKey</option>
        <option value="OAuth">OAuth</option>
      </select>
      <select id="https">
        <option value="">HTTPS: Any</option>
        <option value="Yes">HTTPS: Yes</option>
        <option value="No">HTTPS: No</option>
      </select>
      <select id="cors">
        <option value="">CORS: Any</option>
        <option value="Yes">CORS: Yes</option>
        <option value="No">CORS: No</option>
        <option value="Unknown">CORS: Unknown</option>
      </select>
    </div>

    <div class="controls" id="mcpControls" style="display:none; grid-template-columns: 2fr 1fr 1fr;">
      <input id="mq" type="search" placeholder="Search MCP servers (e.g. finance, jobs, search)..." />
      <select id="transport">
        <option value="">Any Transport</option>
        <option value="HTTP">HTTP</option>
        <option value="stdio">stdio</option>
      </select>
      <select id="mauth">
        <option value="">Any Auth</option>
        <option value="No">No Auth</option>
        <option value="apiKey">apiKey</option>
        <option value="OAuth">OAuth</option>
      </select>
    </div>

    <div class="status" id="status"></div>
    <main class="grid" id="results"></main>
  </div>

  <script>
    const API_BASE = "/api/v1/public-apis";
    let mode = "apis";
    let timer = null;

    const esc = (s) => String(s || "").replace(/[&<>"']/g, (c) => (
      { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]
    ));

    function copyText(text, btn) {
      navigator.clipboard.writeText(text).then(() => {
        const old = btn.textContent;
        btn.textContent = "Copied";
        setTimeout(() => (btn.textContent = old), 1200);
      });
    }

    async function loadSummary() {
      const [sumRes, catRes] = await Promise.all([
        fetch(`${API_BASE}/summary`),
        fetch(`${API_BASE}/categories`),
      ]);
      const sum = await sumRes.json();
      const cats = await catRes.json();
      document.getElementById("kpiApis").textContent = sum.total_apis.toLocaleString();
      document.getElementById("kpiCats").textContent = sum.total_categories.toLocaleString();
      document.getElementById("kpiMcp").textContent = sum.total_mcp_servers.toLocaleString();
      document.getElementById("kpiNoAuth").textContent = (sum.api_auth_counts.No || 0).toLocaleString();
      document.getElementById("commitInfo").textContent = `public-apis @ ${sum.source_commit}`;

      const sel = document.getElementById("category");
      for (const c of cats.categories) {
        const opt = document.createElement("option");
        opt.value = c.category;
        opt.textContent = `${c.category} (${c.count})`;
        sel.appendChild(opt);
      }
    }

    async function runSearch() {
      const grid = document.getElementById("results");
      const status = document.getElementById("status");
      if (mode === "apis") {
        const params = new URLSearchParams({
          q: document.getElementById("q").value.trim(),
          limit: "60",
        });
        for (const id of ["category", "auth", "https", "cors"]) {
          const val = document.getElementById(id).value;
          if (val) params.set(id, val);
        }
        const res = await fetch(`${API_BASE}/search?${params}`);
        const data = await res.json();
        status.textContent = `Showing ${data.count} APIs`;
        grid.innerHTML = data.results.map((r) => `
          <article class="card">
            <div class="card-top">
              <a href="${esc(r.url)}" target="_blank" rel="noopener noreferrer">${esc(r.name)}</a>
              <button class="copy" onclick='copyText(${JSON.stringify(r.url)}, this)'>Copy URL</button>
            </div>
            <div class="desc">${esc(r.description)}</div>
            <div class="badges">
              <span class="badge">${esc(r.category)}</span>
              <span class="badge ${r.auth === "No" ? "ok" : "warn"}">Auth: ${esc(r.auth)}</span>
              <span class="badge ${r.https === "Yes" ? "ok" : "warn"}">HTTPS: ${esc(r.https)}</span>
              <span class="badge">CORS: ${esc(r.cors)}</span>
            </div>
          </article>`).join("");
      } else {
        const params = new URLSearchParams({
          q: document.getElementById("mq").value.trim(),
          limit: "120",
        });
        const t = document.getElementById("transport").value;
        const a = document.getElementById("mauth").value;
        if (t) params.set("transport", t);
        if (a) params.set("auth", a);
        const res = await fetch(`${API_BASE}/mcp-servers?${params}`);
        const data = await res.json();
        status.textContent = `Showing ${data.count} MCP servers`;
        grid.innerHTML = data.results.map((r) => `
          <article class="card">
            <div class="card-top">
              <a href="${esc(r.url)}" target="_blank" rel="noopener noreferrer">${esc(r.name)}</a>
              <button class="copy" onclick='copyText(${JSON.stringify(r.url)}, this)'>Copy URL</button>
            </div>
            <div class="desc">${esc(r.description)}</div>
            <div class="badges">
              <span class="badge ok">${esc(r.transport)}</span>
              <span class="badge ${r.auth === "No" ? "ok" : "warn"}">Auth: ${esc(r.auth)}</span>
            </div>
          </article>`).join("");
      }
    }

    const schedule = () => { clearTimeout(timer); timer = setTimeout(runSearch, 140); };
    for (const id of ["q", "mq"]) document.getElementById(id).addEventListener("input", schedule);
    for (const id of ["category", "auth", "https", "cors", "transport", "mauth"]) {
      document.getElementById(id).addEventListener("change", runSearch);
    }

    document.getElementById("tabApis").onclick = () => {
      mode = "apis";
      document.getElementById("tabApis").classList.add("active");
      document.getElementById("tabMcp").classList.remove("active");
      document.getElementById("apiControls").style.display = "grid";
      document.getElementById("mcpControls").style.display = "none";
      runSearch();
    };
    document.getElementById("tabMcp").onclick = () => {
      mode = "mcp";
      document.getElementById("tabMcp").classList.add("active");
      document.getElementById("tabApis").classList.remove("active");
      document.getElementById("apiControls").style.display = "none";
      document.getElementById("mcpControls").style.display = "grid";
      runSearch();
    };

    document.addEventListener("keydown", (e) => {
      if (e.key === "/" && document.activeElement.tagName !== "INPUT") {
        e.preventDefault();
        document.getElementById(mode === "apis" ? "q" : "mq").focus();
      }
    });

    loadSummary().then(runSearch).catch((err) => {
      document.getElementById("status").textContent = "Failed to load catalog: " + err;
    });
  </script>
</body>
</html>
"""


def render_public_apis_explorer_html() -> HTMLResponse:
    return HTMLResponse(content=EXPLORER_HTML)
