"""Self-contained interactive HTML Console UI for the ECC Harness & Memory Vault."""

from __future__ import annotations

from fastapi.responses import HTMLResponse

ECC_CONSOLE_HTML = r"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="color-scheme" content="light dark" />
  <title>OMNIVERSE — ECC Harness &amp; Memory Vault</title>
  <style>
    :root {
      color-scheme: light dark;
      --bg-light: #f4f7fb;
      --bg-dark: #0a0f1e;
      --panel-light: #ffffff;
      --panel-dark: #121a30;
      --border-light: #cfd9e8;
      --border-dark: #243359;
      --text-light: #10203a;
      --text-dark: #e8eefc;
      --muted-light: #4b5d7a;
      --muted-dark: #97a9cc;
      --accent-light: #0369a1;
      --accent-dark: #38bdf8;
      --ok-light: #047857;
      --ok-dark: #34d399;
      --err-light: #b91c1c;
      --err-dark: #f87171;
      --bg: var(--bg-dark);
      --panel: var(--panel-dark);
      --border: var(--border-dark);
      --text: var(--text-dark);
      --muted: var(--muted-dark);
      --accent: var(--accent-dark);
      --ok: var(--ok-dark);
      --err: var(--err-dark);
    }
    @media (prefers-color-scheme: light) {
      :root {
        --bg: var(--bg-light);
        --panel: var(--panel-light);
        --border: var(--border-light);
        --text: var(--text-light);
        --muted: var(--muted-light);
        --accent: var(--accent-light);
        --ok: var(--ok-light);
        --err: var(--err-light);
      }
    }
    @supports (color: light-dark(white, black)) {
      :root {
        --bg: light-dark(var(--bg-light), var(--bg-dark));
        --panel: light-dark(var(--panel-light), var(--panel-dark));
        --border: light-dark(var(--border-light), var(--border-dark));
        --text: light-dark(var(--text-light), var(--text-dark));
        --muted: light-dark(var(--muted-light), var(--muted-dark));
        --accent: light-dark(var(--accent-light), var(--accent-dark));
        --ok: light-dark(var(--ok-light), var(--ok-dark));
        --err: light-dark(var(--err-light), var(--err-dark));
      }
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
    }
    main {
      max-inline-size: 1120px;
      margin-inline: auto;
      padding: 1.5rem 1rem 3rem;
      display: grid;
      gap: 1.25rem;
    }
    header h1 { margin: 0 0 0.25rem; font-size: clamp(1.4rem, 2.5vw, 2rem); }
    header p { margin: 0; color: var(--muted); }
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
      gap: 0.9rem;
    }
    .card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 1rem 1.15rem;
    }
    .kpi-label { font-size: 0.85rem; color: var(--muted); }
    .kpi-value { font-size: 1.6rem; font-weight: 700; margin-block-start: 0.25rem; }
    .badge-ok { color: var(--ok); font-weight: 600; }
    .badge-err { color: var(--err); font-weight: 600; }
    .table-wrapper {
      overflow: auto;
      max-inline-size: 100%;
      max-block-size: min(440px, 70vh);
      container-type: inline-size;
      border: 1px solid var(--border);
      border-radius: 10px;
    }
    table {
      inline-size: 100%;
      border-collapse: separate;
      border-spacing: 0;
      font-size: 0.92rem;
    }
    caption {
      text-align: start;
      padding: 0.65rem 0.9rem;
      font-weight: 600;
      color: var(--muted);
    }
    thead { position: sticky; inset-block-start: 0; z-index: 1; background: var(--panel); }
    th, td {
      text-align: start;
      padding: 0.6rem 0.85rem;
      border-block-end: 1px solid var(--border);
    }
    tbody th { position: sticky; inset-inline-start: 0; background: var(--panel); }
    @container (width < 600px) {
      table, thead, tbody, tr, th, td { display: block; }
      thead { display: none; }
      tr { margin-block-end: 0.75rem; border: 1px solid var(--border); border-radius: 8px; }
      td::before { font-weight: 600; color: var(--muted); }
      td:nth-child(2)::before { content: "Category: "; }
      td:nth-child(3)::before { content: "Points: "; }
      td:nth-child(4)::before { content: "Status: "; }
    }
    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 1rem;
    }
    .field {
      display: flex;
      flex-direction: column;
      gap: 0.25rem;
      margin-block-end: 0.9rem;
    }
    label { font-weight: 600; font-size: 0.9rem; }
    .hint { font-size: 0.8rem; color: var(--muted); }
    input, textarea {
      font: inherit;
      font-size: max(1rem, 1em);
      padding: 0.6rem 0.75rem;
      min-block-size: 44px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: var(--bg);
      color: var(--text);
    }
    input:user-invalid, textarea:user-invalid { border-color: var(--err); }
    input:focus-visible, textarea:focus-visible, button:focus-visible, .table-wrapper:focus-visible {
      outline: 3px solid var(--accent);
      outline-offset: 2px;
    }
    button[type="submit"] {
      font: inherit;
      font-weight: 600;
      padding: 0.6rem 1.1rem;
      min-block-size: 44px;
      border-radius: 8px;
      border: none;
      background: var(--accent);
      color: #08121e;
      cursor: pointer;
    }
    .status-msg { margin-block-start: 0.6rem; font-size: 0.9rem; min-block-size: 1.4rem; }
    .mem-item {
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 0.75rem 0.9rem;
      margin-block-start: 0.65rem;
      background: var(--bg);
    }
    .mem-meta { font-size: 0.8rem; color: var(--muted); }
  </style>
</head>
<body>
  <main>
    <header>
      <h1>ECC Harness &amp; Memory Vault</h1>
      <p>Live deterministic harness audit, npm supply-chain IOC scanner, and create-only <code>ecc.memory.v1</code> vault.</p>
    </header>

    <section class="kpi-grid" aria-label="ECC Summary Metrics">
      <div class="card">
        <div class="kpi-label">ECC Upstream</div>
        <div class="kpi-value" id="kpi-version">—</div>
      </div>
      <div class="card">
        <div class="kpi-label">Harness Audit Score</div>
        <div class="kpi-value" id="kpi-audit">—</div>
      </div>
      <div class="card">
        <div class="kpi-label">Supply-Chain IOC Scan</div>
        <div class="kpi-value" id="kpi-ioc">—</div>
      </div>
      <div class="card">
        <div class="kpi-label">Tracked IOC Packages</div>
        <div class="kpi-value" id="kpi-ioc-count">—</div>
      </div>
    </section>

    <section class="card">
      <div tabindex="0" role="region" aria-labelledby="audit-caption" class="table-wrapper">
        <table>
          <caption id="audit-caption">Deterministic Harness Audit Checks</caption>
          <thead>
            <tr>
              <th scope="col">Check</th>
              <th scope="col">Category</th>
              <th scope="col">Points</th>
              <th scope="col">Status</th>
            </tr>
          </thead>
          <tbody id="audit-rows">
            <tr><td colspan="4">Loading live audit…</td></tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="grid-2">
      <div class="card">
        <h2 id="search-heading">Search Memory Vault</h2>
        <search>
          <form id="search-form" action="/api/v1/ecc/memory" method="GET" aria-labelledby="search-heading">
            <div class="field">
              <label for="vault-q">Lexical query</label>
              <input id="vault-q" name="q" type="search" autocorrect="off" autocapitalize="none" spellcheck="false" />
              <span class="hint">Leave blank to list all unreviewed vault entries.</span>
            </div>
            <button type="submit">Search Vault</button>
          </form>
        </search>
        <div id="memory-status" class="status-msg" role="status" aria-live="polite"></div>
        <div id="memory-results"></div>
      </div>

      <div class="card">
        <h2 id="save-heading">Save Create-Only Memory</h2>
        <form id="save-form" action="/api/v1/ecc/memory" method="POST" aria-labelledby="save-heading">
          <div class="field">
            <label for="mem-id">Memory ID <span aria-hidden="true">*</span></label>
            <input id="mem-id" name="memory_id" type="text" required pattern="[a-z0-9][a-z0-9_-]{0,95}"
                   autocorrect="off" autocapitalize="none" spellcheck="false" aria-describedby="mem-id-hint" />
            <span id="mem-id-hint" class="hint">Lowercase letters, digits, hyphens, or underscores (create-only).</span>
          </div>
          <div class="field">
            <label for="mem-title">Title <span aria-hidden="true">*</span></label>
            <input id="mem-title" name="title" type="text" required maxlength="200" />
          </div>
          <div class="field">
            <label for="mem-tags">Tags</label>
            <input id="mem-tags" name="tags" type="text" aria-describedby="mem-tags-hint" />
            <span id="mem-tags-hint" class="hint">Comma-separated labels (e.g. security, antigravity).</span>
          </div>
          <div class="field">
            <label for="mem-body">Content <span aria-hidden="true">*</span></label>
            <textarea id="mem-body" name="body" rows="4" required maxlength="16384" aria-describedby="mem-body-hint"></textarea>
            <span id="mem-body-hint" class="hint">Secrets and private keys are rejected before writing.</span>
          </div>
          <button type="submit">Save Memory</button>
          <div id="save-status" class="status-msg" role="status" aria-live="polite"></div>
        </form>
      </div>
    </section>
  </main>

  <script>
    (function () {
      const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({
        '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
      }[c]));

      async function loadOverview() {
        const [health, audit, ioc] = await Promise.all([
          fetch('/api/v1/ecc/health').then((r) => r.json()),
          fetch('/api/v1/ecc/audit').then((r) => r.json()),
          fetch('/api/v1/ecc/ioc-scan').then((r) => r.json()),
        ]);
        document.getElementById('kpi-version').textContent = `v${health.ecc_source_version}`;
        document.getElementById('kpi-audit').textContent = `${audit.overall_score}/${audit.max_score}`;
        const iocEl = document.getElementById('kpi-ioc');
        iocEl.textContent = ioc.passed ? `PASS (${ioc.inspected_files})` : `FAIL (${ioc.findings.length})`;
        iocEl.className = `kpi-value ${ioc.passed ? 'badge-ok' : 'badge-err'}`;
        document.getElementById('kpi-ioc-count').textContent = `${health.ioc_packages} pkgs`;

        const tbody = document.getElementById('audit-rows');
        tbody.innerHTML = audit.checks.map((c) => `
          <tr>
            <th scope="row">${esc(c.check_id)}</th>
            <td>${esc(c.category)}</td>
            <td>${esc(c.points)}</td>
            <td class="${c.passed ? 'badge-ok' : 'badge-err'}">${c.passed ? 'PASS' : 'FAIL'}</td>
          </tr>
        `).join('');
      }

      async function searchMemory(q) {
        const statusEl = document.getElementById('memory-status');
        const listEl = document.getElementById('memory-results');
        const data = await fetch(`/api/v1/ecc/memory?q=${encodeURIComponent(q)}`).then((r) => r.json());
        statusEl.textContent = data.incomplete
          ? `Incomplete scan: ${data.reason}`
          : `${data.results.length} entry(ies) found (${data.scanned_files} files scanned).`;
        listEl.innerHTML = data.results.map((m) => `
          <article class="mem-item">
            <strong>${esc(m.title)}</strong>
            <div class="mem-meta">id=${esc(m.id)} · trust=${esc(m.trust)} · tags=${esc((m.tags || []).join(', ') || 'none')}</div>
            <p>${esc(m.body)}</p>
          </article>
        `).join('');
      }

      document.getElementById('search-form').addEventListener('submit', (e) => {
        e.preventDefault();
        searchMemory(document.getElementById('vault-q').value.trim());
      });

      document.getElementById('save-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        const saveStatus = document.getElementById('save-status');
        const idInput = document.getElementById('mem-id');
        const payload = {
          memory_id: idInput.value.trim(),
          title: document.getElementById('mem-title').value.trim(),
          tags: document.getElementById('mem-tags').value.split(',').map((t) => t.trim()).filter(Boolean),
          body: document.getElementById('mem-body').value,
        };
        const resp = await fetch('/api/v1/ecc/memory', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload),
        });
        const body = await resp.json();
        if (!resp.ok) {
          idInput.setAttribute('aria-invalid', 'true');
          saveStatus.className = 'status-msg badge-err';
          saveStatus.textContent = body.detail || 'Save failed.';
          return;
        }
        idInput.removeAttribute('aria-invalid');
        saveStatus.className = 'status-msg badge-ok';
        saveStatus.textContent = `Saved '${body.id}' (trust: ${body.trust}).`;
        e.target.reset();
        searchMemory('');
      });

      loadOverview().catch(() => {});
      searchMemory('').catch(() => {});
    })();
  </script>
</body>
</html>
"""


def render_ecc_console_html() -> HTMLResponse:
    """Return the self-contained ECC Harness & Memory Vault console page."""
    return HTMLResponse(content=ECC_CONSOLE_HTML)
