"""Static Portfolio Showcase HTML, ATS Proof-of-Work Resume, Notion Import & FastAPI Console UI."""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any, Dict, List

from omniverse.bba_portfolio.catalog import (
    APTITUDE_FORMULAS_25,
    BBA_12_PROJECTS,
    BEHAVIORAL_STAR_BANK_30,
    CASE_AND_GUESSTIMATE_BANK,
    FLAGSHIP_COMPANY_PLAYBOOKS,
    GD_TOPIC_BRIEFS,
    MASTER_AI_PROMPTS_25,
    PAST_PRESENT_FUTURE_MATRIX,
    TECHNICAL_QA_BANK,
)


def write_project_readmes(output_dir: Path, analytics: Dict[str, Any]) -> List[Path]:
    """Generate comprehensive README.md files inside each of the 12 project folders."""
    out = Path(output_dir)
    paths: List[Path] = []
    for prj in BBA_12_PROJECTS:
        pdir = out / prj.folder_name
        pdir.mkdir(parents=True, exist_ok=True)
        lines = [
            f"# {prj.code}: {prj.title}",
            "",
            f"**Domain:** {prj.domain}  ",
            f"**Target Roles:** {', '.join(prj.target_roles)}  ",
            f"**Target Companies:** {', '.join(prj.target_companies)}  ",
            f"**Dataset:** `{prj.dataset_name}`  ",
            "",
            "## Business Problem",
            prj.business_problem,
            "",
            "## Deliverable Files in This Folder",
        ]
        for f in prj.deliverable_files:
            lines.append(f"- [`{f}`](./{f})")
        lines.extend(
            [
                "",
                "## Headline Verified Metrics",
                *[f"- {m}" for m in prj.headline_metrics],
                "",
                "## 30-Second Interview Elevator Pitch",
                f"> {prj.elevator_pitch_30s}",
                "",
                "## 3-Minute Walkthrough",
                prj.walkthrough_3min,
                "",
                "## Top 5 Interview Cross-Examination Q&As",
            ]
        )
        for idx, (q, a) in enumerate(prj.grilling_qas, start=1):
            lines.append(f"{idx}. **{q}**  \n   {a}")
        rpath = pdir / "README.md"
        rpath.write_text("\n".join(lines) + "\n", encoding="utf-8")
        paths.append(rpath)
    return paths


def write_resume_html_and_notion(output_dir: Path, analytics: Dict[str, Any], candidate_name: str) -> Dict[str, Path]:
    """Generate clean printable ATS Proof-of-Work Resume HTML and Notion import Markdown."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    p1, p3, p7, p9, p12 = analytics["PRJ-01"], analytics["PRJ-03"], analytics["PRJ-07"], analytics["PRJ-09"], analytics["PRJ-12"]
    cname = html.escape(candidate_name)

    resume_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>{cname} — BBA Proof-of-Work Resume</title>
<style>
body{{font-family:'Segoe UI',Arial,sans-serif;max-width:820px;margin:24px auto;padding:28px 34px;color:#0f172a;line-height:1.42;background:#fff}}
header{{border-bottom:2px solid #0f172a;padding-bottom:10px;margin-bottom:14px}}
h1{{margin:0;font-size:24px;letter-spacing:.5px}}
.contact{{font-size:12px;color:#475569;margin-top:4px}}
h2{{font-size:13px;text-transform:uppercase;letter-spacing:1.2px;color:#0e7490;border-bottom:1px solid #cbd5e1;padding-bottom:3px;margin:16px 0 8px}}
.item{{margin-bottom:10px}}
.item-title{{font-weight:700;font-size:13px}}
ul{{margin:4px 0 0 18px;padding:0;font-size:12.5px}}
li{{margin-bottom:3px}}
@media print{{body{{margin:0;padding:12px}}}}
</style>
</head>
<body>
<header>
  <h1>{cname.upper()}</h1>
  <div class="contact">BBA Graduate (Finance, Analytics & Strategy) · Portfolio Hub: <code>index.html</code> · GitHub · LinkedIn</div>
</header>
<h2>Professional Summary</h2>
<p style="font-size:12.5px;margin:0">Analytical BBA graduate with 12 end-to-end Proof-of-Work portfolio assets spanning 3-Statement DCF Modeling, Logistic Credit Risk Scoring, RFM &amp; 5-Model Marketing Attribution, M/M/1 Supply Chain Optimization, McKinsey SCR Strategy Decks, and Sequoia Pre-Seed Financial Plans.</p>
<h2>Proof-of-Work Portfolio Projects</h2>
<div class="item">
  <div class="item-title">3-Statement FMCG Financial Model &amp; DCF Valuation | Microsoft Excel (PRJ-01)</div>
  <ul>
    <li>Constructed 8-year integrated IS/BS/CFS model maintaining exact 0.00 balance checks across Bull/Base/Bear toggles.</li>
    <li>Isolated INR 340 Cr cash locked in 45->72 day Cash Conversion Cycle expansion; derived INR {p1['dcf']['implied_share_price_inr']} intrinsic price vs INR {p1['dcf']['current_market_price_inr']} market price.</li>
  </ul>
</div>
<div class="item">
  <div class="item-title">Retail NBFC Credit Risk PD Model &amp; SQL Audit | Python, SQLite, Excel (PRJ-03)</div>
  <ul>
    <li>Trained Logistic Regression PD model across 2,000 retail loans (ROC-AUC {p3['auc_roc']}); cut simulated NPA {p3['baseline_npa_pct']}% -> {p3['post_policy_npa_pct']}% while preserving &gt;85% approvals.</li>
  </ul>
</div>
<div class="item">
  <div class="item-title">E-Commerce RFM Segmentation &amp; 5-Model Attribution | SQL, Excel, PowerPoint (PRJ-04, PRJ-05)</div>
  <ul>
    <li>Segmented 5,000 customer orders into RFM quintiles and conserved 100% revenue across 5 multi-touch models over 3,000 journeys to optimize blended ROAS.</li>
  </ul>
</div>
<div class="item">
  <div class="item-title">Fulfillment M/M/1 Bottleneck &amp; 200-SKU EOQ Inventory Engine | Excel, Python (PRJ-07, PRJ-08)</div>
  <ul>
    <li>Diagnosed warehouse picking queues across 3,000 orders ({p7['mm1_baseline_wait_min']}m -> {p7['mm1_staggered_wait_min']}m staggered wait) and built ABC-XYZ + EOQ + SES forecast calculators.</li>
  </ul>
</div>
<div class="item">
  <div class="item-title">SEA FinTech Market Entry (12-Slide SCR) &amp; Pre-Seed Startup Deck (10-Slide) | PowerPoint, Excel (PRJ-09, PRJ-12)</div>
  <ul>
    <li>Sized bottoms-up Indonesia digital payments TAM/SAM/SOM recommending Telco JV ({p9['projected_irr_pct']}% IRR) and modeled 36M B2B SaaS burn achieving {p12['ltv_cac_ratio']}x LTV:CAC.</li>
  </ul>
</div>
<h2>Core Technical &amp; Business Skills</h2>
<p style="font-size:12.5px;margin:0"><strong>Financial &amp; Strategy:</strong> 3-Statement Modeling, DCF/WACC, BvA Price/Volume Variance, TAM/SAM/SOM, MECE/SCR, BRD &amp; NPV/IRR | <strong>Analytics &amp; Tools:</strong> Advanced Excel (XLOOKUP, INDEX-MATCH, Sensitivity, Charts), SQL (CTEs, Window Aggregations), Power BI, Python, PowerPoint, Prompt Engineering</p>
<h2>Education</h2>
<p style="font-size:12.5px;margin:0"><strong>Bachelor of Business Administration (BBA)</strong> — Finance, Analytics &amp; Operations Track</p>
</body>
</html>"""
    r_html_path = out / "RESUME_ATS_PROOF_OF_WORK.html"
    r_html_path.write_text(resume_html, encoding="utf-8")

    notion_lines = [
        f"# {candidate_name} — BBA Business Portfolio (Notion Import Pack)",
        "",
        "## About Me",
        "BBA Graduate building verifiable Excel, SQL, PowerPoint & Analytics Proof-of-Work deliverables for Fortune 500 MNCs and High-Growth Startups.",
        "",
        "## 12 Portfolio Projects",
    ]
    for prj in BBA_12_PROJECTS:
        notion_lines.extend([
            f"### {prj.code}: {prj.title}",
            f"- **Domain:** {prj.domain}",
            f"- **Problem:** {prj.business_problem}",
            f"- **Pitch:** {prj.elevator_pitch_30s}",
            f"- **Files:** {', '.join(prj.deliverable_files)}",
            "",
        ])
    n_path = out / "NOTION_PORTFOLIO_IMPORT.md"
    n_path.write_text("\n".join(notion_lines) + "\n", encoding="utf-8")
    return {"resume_html": r_html_path, "notion_md": n_path}


def render_static_portfolio_html(analytics: Dict[str, Any], candidate_name: str) -> str:
    """Render standalone offline interactive HTML showcase linking all 12 real deliverables."""
    payload = {
        "candidate": candidate_name,
        "projects": [
            {
                **p.to_dict(),
                "folder_link": f"./{p.folder_name}/README.md",
                "file_links": [{"name": fn, "href": f"./{p.folder_name}/{fn}"} for fn in p.deliverable_files],
            }
            for p in BBA_12_PROJECTS
        ],
        "timeline": [d.to_dict() for d in PAST_PRESENT_FUTURE_MATRIX],
        "companies": [c.to_dict() for c in FLAGSHIP_COMPANY_PLAYBOOKS],
        "formulas": [{"name": n, "eq": eq, "ex": ex} for n, eq, ex in APTITUDE_FORMULAS_25],
        "gd_topics": list(GD_TOPIC_BRIEFS),
        "cases": list(CASE_AND_GUESSTIMATE_BANK),
        "tech_qa": list(TECHNICAL_QA_BANK),
        "stars": list(BEHAVIORAL_STAR_BANK_30),
        "prompts": list(MASTER_AI_PROMPTS_25),
    }
    data_json = json.dumps(payload).replace("</", "<\\/")
    cname = html.escape(candidate_name)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>{cname} — BBA Fortune 500 &amp; Startup Interview Portfolio</title>
<style>
:root{{--bg:#090d16;--card:#111827;--border:#1f2937;--cyan:#06b6d4;--green:#10b981;--amber:#f59e0b;--text:#f1f5f9;--muted:#94a3b8}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--bg);color:var(--text);font-family:'Segoe UI',system-ui,sans-serif;line-height:1.5;padding:24px}}
.wrap{{max-width:1280px;margin:0 auto}}
header{{background:linear-gradient(135deg,#0f172a,#1e293b);border:1px solid var(--border);border-radius:14px;padding:24px 28px;margin-bottom:20px}}
h1{{font-size:1.75rem;color:#fff}}
.sub{{color:var(--cyan);font-size:.92rem;margin-top:4px;font-weight:600}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin-top:16px}}
.stat{{background:#0b1220;border:1px solid var(--border);border-radius:10px;padding:10px 14px}}
.stat b{{font-size:1.3rem;color:var(--cyan);display:block}}
.stat span{{font-size:.75rem;color:var(--muted)}}
.nav{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:18px}}
.nav button{{background:#1e293b;color:#cbd5e1;border:1px solid #334155;padding:8px 14px;border-radius:8px;cursor:pointer;font-weight:600;font-size:.85rem}}
.nav button.active,.nav button:hover{{background:var(--cyan);color:#090d16;border-color:var(--cyan)}}
.section{{display:none}}.section.active{{display:block}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(360px,1fr));gap:14px}}
.card{{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:18px}}
.badge{{display:inline-block;background:rgba(6,182,212,.14);color:var(--cyan);font-size:.72rem;padding:2px 8px;border-radius:999px;font-weight:700;margin-bottom:6px}}
.card h3{{font-size:1.05rem;color:#fff;margin-bottom:6px}}
.muted{{color:var(--muted);font-size:.84rem;margin-bottom:8px}}
.files{{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}}
.files a{{background:#0b1220;border:1px solid #334155;color:#38bdf8;text-decoration:none;padding:4px 9px;border-radius:6px;font-size:.76rem}}
.files a:hover{{border-color:var(--cyan)}}
input.search{{width:100%;max-width:420px;padding:9px 14px;border-radius:8px;border:1px solid #334155;background:#0b1220;color:#fff;margin-bottom:14px}}
pre.code{{background:#0b1220;border:1px solid #1f2937;padding:12px;border-radius:8px;white-space:pre-wrap;font-size:.82rem;color:#e2e8f0;margin-top:8px}}
details{{margin-top:8px;border-top:1px solid #1f2937;padding-top:6px}}
summary{{cursor:pointer;color:var(--amber);font-size:.84rem;font-weight:600}}
.qa-row{{font-size:.82rem;margin:6px 0;padding-left:8px;border-left:2px solid var(--cyan)}}
</style>
</head>
<body>
<div class="wrap">
<header>
  <h1>{cname} — BBA Fortune 500 MNC &amp; Startup Interview Portfolio</h1>
  <div class="sub">12 Live Proof-of-Work Deliverables (Excel Formulas, PowerPoint Decks, PDFs, SQLite) · Past-Present-Future Mastery</div>
  <div class="stats">
    <div class="stat"><b>12</b><span>Formula Excel Models</span></div>
    <div class="stat"><b>3</b><span>Executive PPTX Decks</span></div>
    <div class="stat"><b>11</b><span>PDF Memos, BRD &amp; Resume</span></div>
    <div class="stat"><b>103+</b><span>Deep Company Playbooks</span></div>
    <div class="stat"><b>120+</b><span>Technical Q&amp;As</span></div>
    <div class="stat"><b>25</b><span>Master AI Prompts</span></div>
  </div>
  <div class="files" style="margin-top:14px">
    <a href="./RESUME_ATS_PROOF_OF_WORK.html">📄 ATS Resume (HTML)</a>
    <a href="./RESUME_ATS_PROOF_OF_WORK.pdf">📑 ATS Resume (PDF)</a>
    <a href="./BBA_INTERVIEW_CRACKER_CHEAT_SHEET.pdf">⚡ Interview Cheat Sheet (PDF)</a>
    <a href="./NOTION_PORTFOLIO_IMPORT.md">🗂️ Notion Import Pack</a>
    <a href="./BBA_CAREER_V2B_PAST_PRESENT_FUTURE_MASTER_PROMPT.md">🔱 V2B Master Prompt</a>
  </div>
</header>

<div class="nav">
  <button class="active" onclick="showTab('projects',this)">📊 12 Projects</button>
  <button onclick="showTab('ppf',this)">⏳ Past-Present-Future</button>
  <button onclick="showTab('companies',this)">🏢 MNCs &amp; Startups</button>
  <button onclick="showTab('warfare',this)">🎯 Interview Warfare (Q&amp;A / Cases / GD)</button>
  <button onclick="showTab('prompts',this)">🤖 25 Master Prompts</button>
</div>

<div id="projects" class="section active"><div class="grid" id="projects-grid"></div></div>
<div id="ppf" class="section"><div class="grid" id="ppf-grid"></div></div>
<div id="companies" class="section">
  <input class="search" id="comp-q" placeholder="Filter company (Amazon, McKinsey, Goldman, Razorpay...)" oninput="renderCompanies()"/>
  <div class="grid" id="comp-grid"></div>
</div>
<div id="warfare" class="section">
  <input class="search" id="qa-q" placeholder="Search 120 technical Q&amp;As, cases, GD topics, formulas..." oninput="renderWarfare()"/>
  <div class="grid" id="warfare-grid"></div>
</div>
<div id="prompts" class="section"><div class="grid" id="prompts-grid"></div></div>
</div>

<script>
const DATA = {data_json};
function esc(s){{return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}}
function showTab(id,btn){{
  document.querySelectorAll('.section').forEach(el=>el.classList.remove('active'));
  document.querySelectorAll('.nav button').forEach(b=>b.classList.remove('active'));
  document.getElementById(id).classList.add('active');
  btn.classList.add('active');
}}
function init(){{
  const pg=document.getElementById('projects-grid');
  DATA.projects.forEach(p=>{{
    const files=p.file_links.map(f=>`<a href="${{esc(f.href)}}">${{esc(f.name)}}</a>`).join('');
    const qas=p.grilling_qas.map(([q,a])=>`<div class="qa-row"><b>${{esc(q)}}</b><br/>${{esc(a)}}</div>`).join('');
    pg.innerHTML+=`<div class="card"><span class="badge">${{esc(p.code)}} · ${{esc(p.domain)}}</span><h3>${{esc(p.title)}}</h3><div class="muted">${{esc(p.business_problem)}}</div><div style="font-size:.82rem;color:#e2e8f0"><b>Pitch:</b> ${{esc(p.elevator_pitch_30s)}}</div><div class="files">${{files}}</div><details><summary>5 Grilling Q&amp;As</summary>${{qas}}</details></div>`;
  }});
  const ppf=document.getElementById('ppf-grid');
  DATA.timeline.forEach(d=>{{
    ppf.innerHTML+=`<div class="card"><span class="badge">${{esc(d.domain_id)}}</span><h3>${{esc(d.domain_name)}}</h3><div class="qa-row"><b>PAST (1900-2015):</b> ${{esc(d.past_era_1900_2015)}}</div><div class="qa-row"><b>PRESENT (2016-2026):</b> ${{esc(d.present_era_2016_2026)}}</div><div class="qa-row"><b>FUTURE (2027-2050+):</b> ${{esc(d.future_era_2027_2050)}}</div></div>`;
  }});
  const prg=document.getElementById('prompts-grid');
  DATA.prompts.forEach(pr=>{{
    prg.innerHTML+=`<div class="card"><span class="badge">${{esc(pr.id)}}</span><h3>${{esc(pr.title)}}</h3><pre class="code">${{esc(pr.prompt)}}</pre></div>`;
  }});
  renderCompanies();renderWarfare();
}}
function renderCompanies(){{
  const q=(document.getElementById('comp-q').value||'').toLowerCase();
  const cg=document.getElementById('comp-grid');cg.innerHTML='';
  DATA.companies.filter(c=>!q||c.company_name.toLowerCase().includes(q)||c.tier.toLowerCase().includes(q)||c.sector.toLowerCase().includes(q)).slice(0,45).forEach(c=>{{
    cg.innerHTML+=`<div class="card"><span class="badge">${{esc(c.tier)}}</span><h3>${{esc(c.company_name)}}</h3><div class="muted">Roles: ${{esc(c.bba_roles.join(', '))}}</div><div style="font-size:.82rem"><b>Projects:</b> ${{esc(c.recommended_projects.join(', '))}}<br/><b>Edge:</b> ${{esc(c.winning_angle)}}</div></div>`;
  }});
}}
function renderWarfare(){{
  const q=(document.getElementById('qa-q').value||'').toLowerCase();
  const wg=document.getElementById('warfare-grid');wg.innerHTML='';
  DATA.tech_qa.filter(t=>!q||t.question.toLowerCase().includes(q)||t.domain.toLowerCase().includes(q)||t.gold_answer.toLowerCase().includes(q)).slice(0,30).forEach(t=>{{
    wg.innerHTML+=`<div class="card"><span class="badge">${{esc(t.id)}} · ${{esc(t.domain)}}</span><h3>${{esc(t.question)}}</h3><div style="font-size:.84rem;color:#cbd5e1">${{esc(t.gold_answer)}}</div></div>`;
  }});
  DATA.cases.filter(c=>!q||c.prompt.toLowerCase().includes(q)||c.type.toLowerCase().includes(q)).slice(0,12).forEach(c=>{{
    wg.innerHTML+=`<div class="card"><span class="badge">${{esc(c.id)}} · ${{esc(c.type)}}</span><h3>${{esc(c.prompt)}}</h3><div class="muted"><b>MECE:</b> ${{esc(c.mece_structure)}}</div><div style="font-size:.84rem;color:#10b981">${{esc(c.answer_summary)}}</div></div>`;
  }});
}}
init();
</script>
</body>
</html>"""


def render_bba_portfolio_console_html() -> str:
    """Render live FastAPI-backed interactive /bba-portfolio web console."""
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>OMNIVERSE // BBA Fortune 500 &amp; Startup Interview OS</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#090d16;color:#f1f5f9;font-family:'Segoe UI',system-ui,sans-serif;padding:24px}
.wrap{max-width:1240px;margin:0 auto}
h1{color:#06b6d4;letter-spacing:.08em;font-size:1.6rem}
.sub{color:#94a3b8;font-size:.88rem;margin:4px 0 18px}
.tabs{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px}
.tabs button{background:#111827;color:#cbd5e1;border:1px solid #334155;padding:8px 14px;border-radius:8px;cursor:pointer;font-weight:600}
.tabs button:hover{border-color:#06b6d4;color:#06b6d4}
.box{background:#111827;border:1px solid #1f2937;border-radius:12px;padding:16px;margin-bottom:16px}
input{padding:8px 12px;border-radius:8px;border:1px solid #334155;background:#0b1220;color:#fff;width:280px;margin-right:8px}
button.primary{background:#06b6d4;color:#090d16;border:none;padding:8px 16px;border-radius:8px;font-weight:700;cursor:pointer}
pre{background:#0b1220;border:1px solid #1f2937;padding:14px;border-radius:8px;white-space:pre-wrap;max-height:460px;overflow:auto;font-size:.82rem}
</style>
</head>
<body>
<div class="wrap">
  <h1>BBA INTERVIEW DOMINATION OS (V2,000,000,000.0)</h1>
  <div class="sub">12 Proof-of-Work Projects · Past-Present-Future Continuum · 500+ MNCs &amp; Startups · Complete Interview Warfare</div>
  <div class="tabs">
    <button onclick="hit('/api/v1/bba/projects')">12 Projects</button>
    <button onclick="hit('/api/v1/bba/past-present-future')">Past-Present-Future (12)</button>
    <button onclick="hit('/api/v1/bba/companies?limit=50')">500+ Companies</button>
    <button onclick="hit('/api/v1/bba/warfare')">Interview Warfare Bank</button>
    <button onclick="hit('/api/v1/bba/prompt?fmt=markdown&include_body=false')">V2B Prompt Metadata</button>
    <button class="primary" onclick="buildAll()">Materialize All 12 Projects</button>
  </div>
  <div class="box">
    <input id="cmp" placeholder="Company name (e.g. McKinsey, Amazon, Razorpay)" value="Amazon"/>
    <input id="role" placeholder="Target Role" value="Operations Manager"/>
    <button class="primary" onclick="battleBrief()">Generate Company Battle Brief</button>
  </div>
  <pre id="out">Click any tab above or generate a custom Company Battle Brief.</pre>
</div>
<script>
async function hit(url){
  const out=document.getElementById('out');out.textContent='Loading '+url+' ...';
  const r=await fetch(url);out.textContent=JSON.stringify(await r.json(),null,2);
}
async function battleBrief(){
  const c=encodeURIComponent(document.getElementById('cmp').value);
  const ro=encodeURIComponent(document.getElementById('role').value);
  await hit('/api/v1/bba/companies/battle-brief?company='+c+'&role_title='+ro);
}
async function buildAll(){
  const out=document.getElementById('out');out.textContent='Building all 12 Excel, PPTX, PDF, SQL & HTML deliverables...';
  const r=await fetch('/api/v1/bba/build-everything',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({candidate_name:'Aditya Mehra'})});
  out.textContent=JSON.stringify(await r.json(),null,2);
}
</script>
</body>
</html>"""
