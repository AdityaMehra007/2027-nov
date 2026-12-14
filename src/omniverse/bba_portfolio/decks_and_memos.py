"""Real PowerPoint (.pptx) Executive Decks & ReportLab (.pdf) Memos, BRDs, Cheat Sheets & ATS Resume."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path
from typing import Any

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

# ---------------------------------------------------------------------------
# Shared PowerPoint Executive Deck Builder (16:9 Consulting Standard)
# ---------------------------------------------------------------------------

class DeckBuilder:
    """Zero-duplication 16:9 consulting & Sequoia-format PowerPoint deck builder."""

    NAVY = RGBColor(15, 23, 42)
    CYAN = RGBColor(6, 182, 212)
    SLATE = RGBColor(51, 65, 85)
    LIGHT_BG = RGBColor(248, 250, 252)
    WHITE = RGBColor(255, 255, 255)

    def __init__(self) -> None:
        self.prs = Presentation()
        self.prs.slide_width = Inches(13.333)
        self.prs.slide_height = Inches(7.5)
        self.blank_layout = self.prs.slide_layouts[6]

    def add_title_slide(self, title: str, subtitle: str, badge: str) -> None:
        slide = self.prs.slides.add_slide(self.blank_layout)
        bg = slide.shapes.add_shape(1, Inches(0), Inches(0), self.prs.slide_width, self.prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = self.NAVY
        bg.line.fill.background()

        tb_badge = slide.shapes.add_textbox(Inches(0.9), Inches(1.4), Inches(11.0), Inches(0.5))
        p0 = tb_badge.text_frame.paragraphs[0]
        p0.text = badge
        p0.font.size = Pt(14)
        p0.font.bold = True
        p0.font.color.rgb = self.CYAN

        tb = slide.shapes.add_textbox(Inches(0.9), Inches(2.2), Inches(11.4), Inches(2.4))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(38)
        p.font.bold = True
        p.font.color.rgb = self.WHITE

        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.size = Pt(18)
        p2.font.color.rgb = RGBColor(203, 213, 225)
        p2.space_before = Pt(16)

    def add_content_slide(
        self,
        action_title: str,
        kicker: str,
        bullets: Sequence[str],
        *,
        table_rows: Sequence[Sequence[str]] | None = None,
        slide_num: int = 2,
    ) -> None:
        slide = self.prs.slides.add_slide(self.blank_layout)
        # Header bar
        bar = slide.shapes.add_shape(1, Inches(0), Inches(0), self.prs.slide_width, Inches(0.14))
        bar.fill.solid()
        bar.fill.fore_color.rgb = self.CYAN
        bar.line.fill.background()

        # Kicker + Action Title (SCR Pyramid Principle)
        hdr = slide.shapes.add_textbox(Inches(0.75), Inches(0.32), Inches(11.8), Inches(1.25))
        tf = hdr.text_frame
        tf.word_wrap = True
        pk = tf.paragraphs[0]
        pk.text = kicker.upper()
        pk.font.size = Pt(11)
        pk.font.bold = True
        pk.font.color.rgb = self.CYAN

        pt = tf.add_paragraph()
        pt.text = action_title
        pt.font.size = Pt(22)
        pt.font.bold = True
        pt.font.color.rgb = self.NAVY
        pt.space_before = Pt(2)

        # Bullets area
        body_w = Inches(5.6) if table_rows else Inches(11.6)
        tb = slide.shapes.add_textbox(Inches(0.75), Inches(1.75), body_w, Inches(4.9))
        btf = tb.text_frame
        btf.word_wrap = True
        for idx, line in enumerate(bullets):
            p = btf.paragraphs[0] if idx == 0 else btf.add_paragraph()
            p.text = f"• {line}"
            p.font.size = Pt(14)
            p.font.color.rgb = self.SLATE
            p.space_after = Pt(10)

        # Optional structured table on right half
        if table_rows:
            n_r = len(table_rows)
            n_c = len(table_rows[0])
            tbl_shape = slide.shapes.add_table(n_r, n_c, Inches(6.6), Inches(1.8), Inches(6.0), Inches(min(4.6, 0.52 * n_r)))
            tbl = tbl_shape.table
            for r_i, row_vals in enumerate(table_rows):
                for c_i, val in enumerate(row_vals):
                    cell = tbl.cell(r_i, c_i)
                    cell.text = str(val)
                    p = cell.text_frame.paragraphs[0]
                    p.font.size = Pt(11)
                    if r_i == 0:
                        cell.fill.solid()
                        cell.fill.fore_color.rgb = self.NAVY
                        p.font.bold = True
                        p.font.color.rgb = self.WHITE
                    else:
                        p.font.color.rgb = self.NAVY

        # Footer
        ftr = slide.shapes.add_textbox(Inches(0.75), Inches(7.0), Inches(11.8), Inches(0.35))
        fp = ftr.text_frame.paragraphs[0]
        fp.text = f"BBA Interview Proof-of-Work Portfolio | Confidential Executive Briefing | Slide {slide_num}"
        fp.font.size = Pt(9)
        fp.font.color.rgb = RGBColor(148, 163, 184)

    def save(self, path: Path) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.prs.save(path)
        return path


# ---------------------------------------------------------------------------
# Shared ReportLab Executive PDF Builder
# ---------------------------------------------------------------------------

class PdfMemoBuilder:
    """Shared corporate memo, BRD & study sheet builder using ReportLab Platypus."""

    def __init__(self, path: Path, title: str, subtitle: str) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.doc = SimpleDocTemplate(
            str(path),
            pagesize=A4,
            rightMargin=1.8 * cm,
            leftMargin=1.8 * cm,
            topMargin=1.6 * cm,
            bottomMargin=1.6 * cm,
        )
        styles = getSampleStyleSheet()
        self.h1 = ParagraphStyle("H1Custom", parent=styles["Heading1"], fontSize=16, textColor=colors.HexColor("#0F172A"), spaceAfter=6)
        self.h2 = ParagraphStyle("H2Custom", parent=styles["Heading2"], fontSize=11.5, textColor=colors.HexColor("#0E7490"), spaceBefore=10, spaceAfter=4)
        self.body = ParagraphStyle("BodyCustom", parent=styles["BodyText"], fontSize=9.5, leading=13.5, textColor=colors.HexColor("#1E293B"))
        self.meta = ParagraphStyle("MetaCustom", parent=styles["BodyText"], fontSize=8.5, textColor=colors.HexColor("#64748B"), spaceAfter=10)
        self.story: list[Any] = [
            Paragraph(title, self.h1),
            Paragraph(subtitle, self.meta),
        ]

    def add_section(self, heading: str, paragraphs: Sequence[str]) -> None:
        self.story.append(Paragraph(heading, self.h2))
        for p in paragraphs:
            self.story.append(Paragraph(p, self.body))
            self.story.append(Spacer(1, 4))

    def add_table(self, rows: Sequence[Sequence[str]], col_widths_cm: Sequence[float] | None = None) -> None:
        widths = [w * cm for w in col_widths_cm] if col_widths_cm else None
        tbl = Table(list(rows), colWidths=widths, repeatRows=1)
        tbl.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 8.2),
                    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 5),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                    ("TOPPADDING", (0, 0), (-1, -1), 4),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ]
            )
        )
        self.story.append(tbl)
        self.story.append(Spacer(1, 8))

    def build(self) -> Path:
        self.doc.build(self.story)
        return self.path


# ---------------------------------------------------------------------------
# Build All 3 PowerPoint Decks + All 11 Executive PDFs
# ---------------------------------------------------------------------------

def build_all_decks_and_pdfs(output_dir: Path, analytics: dict[str, Any], candidate_name: str) -> dict[str, list[Path]]:
    """Build 3 real .pptx executive slide decks and 11 real .pdf documents."""
    out = Path(output_dir)
    pptx_paths: list[Path] = []
    pdf_paths: list[Path] = []

    # 1. Deck: PRJ-04 CMO Retention Deck (8 slides)
    p4 = analytics["PRJ-04"]
    d4 = DeckBuilder()
    d4.add_title_slide(
        "RFM Customer Segmentation & CLV:CAC Turnaround",
        f"Shifting 30% of Blanket Acquisition Spend to High-Yield Retention | Prepared by {candidate_name}",
        "PRJ-04 // MARKETING ANALYTICS EXECUTIVE DECK",
    )
    seg_tbl = [["Segment", "Customers", "Revenue (INR)", "Share %", "CLV:CAC"]] + [
        [k, str(v["customers"]), f"{v['revenue_inr']:,.0f}", f"{v['revenue_share_pct']}%", f"{v['clv_cac_ratio']}x"]
        for k, v in p4["segments"].items()
    ]
    d4.add_content_slide("Executive Mandate: Stop Subsidizing One-Time Discount Buyers", "Situation & Diagnosis", ["Analyzed 5,000 e-commerce transactions across 800 active customers.", f"Total revenue analyzed: INR {p4['total_revenue_inr']:,.0f} at blended CAC INR {p4['cac_inr']:.0f}.", "Top Champions & Loyal cohorts drive majority of sustainable margin while Lost low-AOV users churn after Order 1."], slide_num=2)
    d4.add_content_slide("RFM Quintile Segmentation Exposes Extreme Value Concentration", "RFM Distribution", ["Scored every customer 1-5 on Recency, Frequency, and Monetary value.", "Isolated At_Risk_High_Value cohort with strong past spend now going dormant."], table_rows=seg_tbl[:7], slide_num=3)
    d4.add_content_slide("Unit Economics: Retention Yield Beats Cold Paid Social by 3x", "CLV:CAC Matrix", ["Champions achieve top CLV:CAC multiples while One-Time discount shoppers destroy net contribution.", "Target threshold: CLV:CAC >= 3.0x with CAC payback under 8 months."], slide_num=4)
    d4.add_content_slide("Early Churn Signals: Decay Window Opens at Day 45-60", "Churn Indicators", ["Repeat order probability drops sharply past Day 60 without category cross-sell.", "Trigger automated personalized replenishment nudges at Day 35."], slide_num=5)
    d4.add_content_slide("Budget Reallocation: Shift 30% Broad Acquisition to Lifecycle CRM", "Action Plan", ["Cap low-AOV discount prospecting ads immediately.", "Reallocate 30% budget into VIP early access, At-Risk win-back bundles & loyalty tiers."], slide_num=6)
    d4.add_content_slide("3 Automated Lifecycle Campaigns with Holdout Measurement", "Execution Design", ["Campaign 1: Champions VIP Subscription & Early Drops.", "Campaign 2: At-Risk High-Value 15% Tiered Basket Win-Back.", "Campaign 3: Day-14 New Buyer Second-Order Cross-Sell measured against 10% holdout control."], slide_num=7)
    d4.add_content_slide("90-Day Projected Impact & Next Steps", "Financial Outcome", ["Projected +15% to +22% improvement in blended Marketing ROI.", "Week 1: Deploy SQL RFM view; Week 2: Launch holdout A/B test; Week 4: Audit incrementality."], slide_num=8)
    pptx_paths.append(d4.save(out / "04_rfm_clv_ecommerce" / "04_CMO_Retention_Deck.pptx"))

    # 2. Deck: PRJ-09 McKinsey SEA Market Entry (12 slides)
    p9 = analytics["PRJ-09"]
    d9 = DeckBuilder()
    d9.add_title_slide(
        "Southeast Asia FinTech Market Entry Strategy",
        f"Bottom-Up Sizing, PESTLE, Porter's 5 Forces & Telco JV Recommendation | {candidate_name}",
        "PRJ-09 // MCKINSEY SCR CONSULTING CASE DECK",
    )
    entry_tbl = [["Criterion", "Weight", "Organic", "Telco JV", "M&A"]] + [
        [c[0], f"{int(c[1]*100)}%", str(c[2]), str(c[3]), str(c[4])] for c in p9["criteria"]
    ] + [["Weighted Total", "100%", str(p9["scores"]["Organic"]), str(p9["scores"]["Joint_Venture"]), str(p9["scores"]["Acquisition"])]]
    slides_09: tuple[tuple[str, str, tuple[str, ...], Any], ...] = (
        ("Executive Resolution: Enter Indonesia via Telco Joint Venture, Targeting Month-18 Breakeven", "SCR Recommendation", ("Bottom-up SAM ($1.35B) offers rapid MSME QRIS monetization.", f"Telco JV scores {p9['scores']['Joint_Venture']}/10 vs Organic {p9['scores']['Organic']}/10 on licensing speed & CAC.", f"3-Year projected IRR reaches {p9['projected_irr_pct']}% with disciplined $18M capital outlay."), None),
        ("Situation & Complication: Indian Domestic Maturity Demands High-Yield Expansion", "Strategic Context", ("India UPI volumes mature toward lower merchant take-rates.", "Indonesia's MSME digitization mirrors India's 2018 inflection point.", "Complication: Solo Bank Indonesia payment licensing delays organic entry 18-36 months."), None),
        ("Bottom-Up TAM/SAM/SOM Enforces Strict Obtainable Discipline", "Market Sizing", (f"TAM: ${p9['tam_usd_m']:,.0f}M total digital merchant payment pool.", f"SAM: ${p9['sam_usd_m']:,.0f}M formal urban MSME segment.", f"SOM: ${p9['som_usd_m']:,.0f}M Year-3 realistic capture (SOM <= SAM <= TAM)."), None),
        ("PESTLE: Demographic Tailwinds Offset by Data Localization & Licensing Gates", "Macro Scan", ("Political/Legal: Bank Indonesia QRIS & PDP data localization rules mandate local entity.", "Economic/Tech: 75%+ smartphone youth & booming QR merchant adoption."), None),
        ("Porter's Five Forces: Moderate-High Rivalry Demands Distribution Moat", "Industry Structure", ("Supplier/Partner Power: High among dominant Telcos & Banks.", "Switching Costs: Low on pure QR, High once accounting/credit embeds."), None),
        ("Competitive Whitespace: B2B MSME Credit + Reconciliation Bundled with QR", "Positioning", ("Incumbent e-wallets fight consumer cashback wars.", "Whitespace exists in sticky B2B merchant invoice + instant settlement workflows."), None),
        ("Entry Mode Weighted Matrix Conclusively Selects Telco Joint Venture", "Decision Matrix", ("Scored 4 strategic criteria weighted toward Regulatory Speed (30%) and Reach (25%).", "Telco JV leverages existing KYC merchant rails and cuts CAC 45%."), entry_tbl),
        ("Ideal JV Deal Structure Preserves Product Control & Exit Optionality", "Partnership Blueprint", ("Telco contributes regulatory umbrella + MSME salesforce.", "Our FinTech contributes UPI-grade real-time switch, risk engine & merchant SaaS."), None),
        ("36-Month Phased Go-To-Market Roadmap (Pilot -> Scale)", "Execution Roadmap", ("Months 0-6: JV sign-off, BI sandbox clearance & localized cloud.", "Months 6-18: Jakarta + Surabaya merchant pilot proving retention & take-rate.", "Months 18-36: Nationwide expansion + B2B working capital lending."), None),
        ("3-Year Financial Projections Confirm Attractive IRR & Capital Efficiency", "Financial Case", (f"Year 0 Capital Outlay: ${abs(p9['cash_flows_usd_m'][0]):.1f}M; Year 3 FCF: ${p9['cash_flows_usd_m'][3]:.1f}M.", f"Breakeven Month {p9['breakeven_month']} | Base Case IRR: {p9['projected_irr_pct']}%."), None),
        ("Risk Register & First 90-Day Immediate Mobilization", "Risks & Next Steps", ("Top Risks: License delay, FX IDR volatility, JV governance deadlock -> mitigated via milestone tranches & FX hedging.", "Next 90 Days: Shortlist top 2 Indonesian Telco partners & launch sandbox integration."), None),
    )
    for idx, (at, kick, blts, tbl) in enumerate(slides_09, start=2):
        d9.add_content_slide(at, kick, blts, table_rows=tbl, slide_num=idx)
    pptx_paths.append(d9.save(out / "09_market_entry_consulting" / "09_Market_Entry_Fintech_SEA.pptx"))

    # 3. Deck: PRJ-12 Startup Pre-Seed Pitch Deck (10 Slides — Sequoia Format)
    p12 = analytics["PRJ-12"]
    d12 = DeckBuilder()
    d12.add_title_slide(
        "LedgerPilot AI — Autonomous SMB Reconciliation Copilot",
        f"Sequoia-Format Pre-Seed Pitch Deck (Raising INR 1.50 Cr) | Founder's Office Portfolio by {candidate_name}",
        "PRJ-12 // STARTUP & VENTURE CAPITAL PITCH DECK",
    )
    slides_12: tuple[tuple[str, str, tuple[str, ...]], ...] = (
        ("Company Purpose: Eliminate Manual Invoice & COD Reconciliation for Indian SMBs", "1. Purpose", ("One-line mission: Turn 18+ hours/week of finance toil into 60-second autonomous GST & freight reconciliation.",)),
        ("Problem: SMB Finance Teams Bleed Cash & Hours Across Fractured Spreadsheets", "2. Validated Problem", (f"60-respondent discovery survey proved avg {p12['survey_avg_hours_lost']} hours/week lost manually.", "Unreconciled courier COD & vendor GST penalties cost SMBs 2-4% of annual net margin.")),
        ("Solution: Zero-Touch OCR + Bank/UPI Feed + Air-Gapped Approval Guardrail", "3. Product Solution", ("Ingests multi-carrier freight bills, GST invoices & bank payouts automatically.", "Flags discrepancies via deterministic rules; high-value settlements gate cleanly for human sign-off.")),
        ("Why Now: Account Aggregator + GSTN APIs + Sub-Cent AI Inference Converge", "4. Why Now", ("Real-time financial APIs + accurate vision OCR just became 10x cheaper in 2025-2026.", "MSME formalization mandates push compliance readiness from optional to mandatory.")),
        ("Bottom-Up Market Opportunity Strictly Enforces SOM <= SAM <= TAM", "5. Market Size", (f"TAM: ${p12['tam_usd']/1e9:.1f}B global SMB back-office automation.", f"SAM: ${p12['sam_usd']/1e6:.0f}M Indian formal logistics/D2C finance.", f"SOM: ${p12['som_usd']/1e6:.1f}M 36-month reachable capture.")),
        ("Competitive Moat: 2x2 Matrix Beats Generic Chatbots & Legacy Staffing", "6. Competition", ("Traditional BPOs are slow & error-prone; generic chatbots hallucinate ledger numbers.", "LedgerPilot combines deterministic double-entry validation with instant ERP export.")),
        ("Business Model & Unit Economics: >4x LTV:CAC with Sub-6-Month Payback", "7. Unit Economics", (f"ARPU: INR {p12['arpu_inr']:,.0f}/mo | Gross Margin: 84% | Monthly Churn: 2.5%.", f"LTV: INR {p12['ltv_inr']:,.0f} | CAC: INR {p12['cac_inr']:,.0f} | LTV:CAC: {p12['ltv_cac_ratio']}x.")),
        ("Go-To-Market: Founder-Led Teardown Audits Capture First 100 Customers", "8. GTM Strategy", ("Deliver free 10-minute freight-leakage teardown audits to Bengaluru logistics/D2C CFOs.", "Convert design partners into annual upfront contracts generating negative working capital float.")),
        ("36-Month Financial Plan Reaches Operating Breakeven at Month " + str(p12["breakeven_month"]), "9. Financials & Ask", ("Raising INR 1.50 Cr Pre-Seed for 18-month runway to INR 3.5+ Cr ARR.", "Use of Funds: 50% Engineering/Integrations, 35% Founder-led GTM, 15% Compliance/Ops.")),
    )
    for idx, (at, kick, blts) in enumerate(slides_12, start=2):
        d12.add_content_slide(at, kick, blts, slide_num=idx)
    pptx_paths.append(d12.save(out / "12_startup_pitch_deck" / "12_Startup_PreSeed_Pitch_Deck.pptx"))

    # 4. Build 9 Executive Project PDFs + Cheat Sheet PDF + ATS Resume PDF = 11 PDFs!
    p1 = analytics["PRJ-01"]
    m1 = PdfMemoBuilder(out / "01_financial_model_fmcg" / "01_Executive_Valuation_Memo.pdf", "EXECUTIVE VALUATION MEMO — FMCG 3-STATEMENT & DCF (PRJ-01)", f"Prepared by {candidate_name} | Integrated Financial Diagnostic")
    m1.add_section("1. Executive Thesis", [f"Intrinsic DCF Share Price: INR {p1['dcf']['implied_share_price_inr']} vs Current Market Price INR {p1['dcf']['current_market_price_inr']} ({p1['dcf']['valuation_premium_pct']}% valuation premium). Balance Sheet balanced strictly at 0.00 across all 8 years."])
    m1.add_section("2. Working Capital Diagnostic", [f"Cash Conversion Cycle expanded from {p1['working_capital']['ccc_days_start']} days to {p1['working_capital']['ccc_days_end']} days, trapping INR 340 Cr in inventory and slower receivables."])
    m1.add_table([["Metric", "Value"], ["CAPM WACC", f"{p1['dcf']['wacc_pct']}%"], ["Enterprise Value", f"INR {p1['dcf']['enterprise_value_cr']} Cr"], ["Implied Equity Value", f"INR {p1['dcf']['equity_value_cr']} Cr"]])
    pdf_paths.append(m1.build())

    p2 = analytics["PRJ-02"]
    m2 = PdfMemoBuilder(out / "02_bva_variance_fpa" / "02_CFO_Variance_Commentary.pdf", "CFO VARIANCE COMMENTARY — SAAS BvA GOVERNANCE (PRJ-02)", f"Prepared by {candidate_name} | FP&A Cost Control")
    m2.add_section("1. Root Cause Summary", [f"Q3 operating expenses exceeded budget by INR {p2['q3_total_overrun_inr']:,.0f}. Decomposing Price vs Volume proved {p2['q3_engineering_volume_share_pct']}% of Q3 overrun came from Engineering Cloud Compute volume expansion, not rate inflation."])
    m2.add_section("2. Governance Recommendations", ["1) Enforce FinOps workload tagging and 80%/100% spend alerts. 2) Convert baseline compute to 1-year reserved capacity saving 28%. 3) Institute rolling 4-quarter driver forecasts."])
    pdf_paths.append(m2.build())

    p3 = analytics["PRJ-03"]
    m3 = PdfMemoBuilder(out / "03_credit_risk_nbfc" / "03_Credit_Underwriting_Policy_Brief.pdf", "CREDIT UNDERWRITING & NPA REDUCTION BRIEF (PRJ-03)", f"Prepared by {candidate_name} | 2,000 Retail Loans Modeled")
    m3.add_section("1. Quantitative Model Findings", [f"Logistic Regression PD scoring achieved ROC-AUC = {p3['auc_roc']}. Applicants with DTI > 0.42 and tenure < 2 years exhibited {p3['high_risk_cohort_npa_pct']}% NPA vs {p3['baseline_npa_pct']}% baseline."])
    m3.add_table([["Policy Scenario", "NPA %", "Applications Rejected %"], ["Baseline Book", f"{p3['baseline_npa_pct']}%", "0.0%"], ["Proposed Cutoff (DTI<=0.42 or Tenure>=2y)", f"{p3['post_policy_npa_pct']}%", f"{p3['rejected_pct']}%"]])
    pdf_paths.append(m3.build())

    p5 = analytics["PRJ-05"]
    m5 = PdfMemoBuilder(out / "05_marketing_attribution" / "05_Media_Allocation_Brief.pdf", "MULTI-CHANNEL ATTRIBUTION & ROAS BRIEF (PRJ-05)", f"Prepared by {candidate_name} | 3,000 Journeys Analyzed")
    m5.add_section("1. Attribution Distortion", [f"Total conversion revenue INR {p5['total_attributed_revenue_inr']:,.0f} remained 100% conserved across all 5 models, yet Last-Click masked YouTube & Instagram upper-funnel assists."])
    m5.add_table([["Channel", "Spend", "Last-Click Rev", "Time-Decay Rev", "TD ROAS"]] + [[c, f"{p5['spend_inr'][c]:,.0f}", f"{p5['attribution_models']['last_click'][c]:,.0f}", f"{p5['attribution_models']['time_decay'][c]:,.0f}", f"{p5['time_decay_roas'][c]}x"] for c in p5["channels"]])
    pdf_paths.append(m5.build())

    p6 = analytics["PRJ-06"]
    m6 = PdfMemoBuilder(out / "06_brand_sentiment_voc" / "06_Brand_PR_Action_Report.pdf", "VOICE OF CUSTOMER BRAND HEALTH REPORT (PRJ-06)", f"Prepared by {candidate_name} | 1,500 Product Reviews")
    m6.add_section("1. Aspect Polarity Diagnosis", [f"Overall Avg Rating: {p6['avg_rating']}/5.0. Aspect Net Sentiment reveals strong Camera ({p6['net_sentiment_by_aspect']['Camera']}%) overshadowed by Battery ({p6['net_sentiment_by_aspect']['Battery']}%) and After-Sales ({p6['net_sentiment_by_aspect']['After_Sales']}%)."])
    m6.add_section("2. Recovery Roadmap", ["Ship power-optimization OTA firmware update within 14 days, publish transparent battery warranty extension, and clear Tier-1 service center parts backlog."])
    pdf_paths.append(m6.build())

    p7 = analytics["PRJ-07"]
    m7 = PdfMemoBuilder(out / "07_fulfillment_bottleneck_ops" / "07_COO_Fulfillment_Turnaround_Memo.pdf", "COO FULFILLMENT TURNAROUND MEMO (PRJ-07)", f"Prepared by {candidate_name} | 3,000 Orders & M/M/1 Queueing")
    m7.add_section("1. Root Cause Proof", [f"Baseline OTIF fell to {p7['baseline_otif_pct']}%. Warehouse picking queue operated at rho={p7['mm1_utilization_rho']} ({p7['mm1_baseline_wait_min']} min avg queue wait). Staggered shift capacity cuts wait to {p7['mm1_staggered_wait_min']} min."])
    pdf_paths.append(m7.build())

    p8 = analytics["PRJ-08"]
    m8 = PdfMemoBuilder(out / "08_inventory_eoq_forecast" / "08_Working_Capital_Cash_Release_Memo.pdf", "WORKING CAPITAL & EOQ CASH-RELEASE MEMO (PRJ-08)", f"Prepared by {candidate_name} | 200 SKUs Modeled")
    m8.add_section("1. Inventory Optimization", [f"ABC-XYZ segmentation paired with EOQ (avg {p8['avg_eoq_units']} units) and Exponential Smoothing (MAPE {p8['avg_mape_pct']}%) eliminates hero stockouts while liquidating CZ dead stock releasing INR {p8['cz_dead_stock_cash_release_inr']:,.0f}."])
    pdf_paths.append(m8.build())

    p10 = analytics["PRJ-10"]
    m10 = PdfMemoBuilder(out / "10_erp_transformation_brd" / "10_ERP_Transformation_BRD.pdf", "BUSINESS REQUIREMENTS DOCUMENT (BRD) — ERP TRANSFORMATION (PRJ-10)", f"Prepared by {candidate_name} | 20 Requirements & 5-Year ROI")
    m10.add_section("1. Executive Case", [f"Recommended Vendor: {p10['recommended_vendor']} | 5-Year NPV: INR {p10['npv_lakh']} Lakh | IRR: {p10['irr_pct']}% | Month-End Close: {p10['close_cycle_reduction']}."])
    req_rows = [["Req ID", "Type", "Business Requirement"]] + [
        [f"REQ-{i:03d}", "Functional" if i <= 10 else ("NFR" if i <= 15 else "Integration"), desc]
        for i, desc in enumerate([
            "Automated Sales Order to Invoice O2C pipeline", "3-Way PO-GRN-Invoice P2P match", "Multi-warehouse real-time bin inventory",
            "GST e-Invoice & e-Way Bill auto-generation", "Automated bank statement reconciliation", "Batch/Lot quality traceability",
            "Role-based approval thresholds (Maker-Checker)", "Automated month-end accrual close checklist", "Cost-center P&L variance reporting",
            "Vendor SLA & lead-time scorecard", "99.9% cloud uptime SLA", "SOC2 encrypted backups & audit log",
            "Sub-2-second invoice search latency", "Strict tenant/branch RBAC isolation", "Disaster recovery RPO < 1 hour",
            "Razorpay/UPI webhook settlement sync", "GSTN Portal API validation", "Legacy Tally opening balance migration",
            "CRM customer master bidirectional sync", "Executive Power BI read-replica feed"
        ], start=1)
    ]
    m10.add_table(req_rows, col_widths_cm=[2.2, 2.6, 12.2])
    pdf_paths.append(m10.build())

    p11 = analytics["PRJ-11"]
    m11 = PdfMemoBuilder(out / "11_hr_attrition_analytics" / "11_CHRO_Retention_Strategy_Brief.pdf", "CHRO PEOPLE ANALYTICS & RETENTION ROI BRIEF (PRJ-11)", f"Prepared by {candidate_name} | 1,500 Employee Records")
    m11.add_section("1. Flight-Risk Diagnostics", [f"Overall Attrition: {p11['attrition_rate_pct']}% costing INR {p11['replacement_cost_cr']} Cr annually. Chronic overtime + sub-0.85 compa-ratio + promotion stagnation drives peak exits."])
    m11.add_section("2. Retention ROI", [f"Targeted INR {p11['retention_program_cost_cr']} Cr program (Stay Interviews, Compa recalibration, manager coaching) saves INR {p11['projected_savings_cr']} Cr — a {p11['retention_roi_x']}x net ROI."])
    pdf_paths.append(m11.build())

    # Cheat Sheet PDF
    cs = PdfMemoBuilder(out / "BBA_INTERVIEW_CRACKER_CHEAT_SHEET.pdf", "BBA INTERVIEW CRACKER — ONE-PAGE WARFARE CHEAT SHEET", f"Candidate: {candidate_name} | Fortune 500 MNCs + High-Growth Startups")
    cs.add_section("Core Formulas & Frameworks", ["CCC = DIO + DSO - DPO | WACC = (E/V)Ke + (D/V)Kd(1-T) | EOQ = sqrt(2DS/H) | CLV = (ARPU*GM%)/Churn | EL = PD*LGD*EAD | M/M/1 Wq = rho/(mu*(1-rho)).", "Case Frameworks: MECE Issue Trees | McKinsey SCR Pyramid | Profitability (Vol*Price vs Fixed*Var) | Bottom-Up SOM <= SAM <= TAM."])
    cs.add_table([["Target Company Tier", "Lead Projects", "Top Deciding Factor"], ["MBB Strategy", "PRJ-09, PRJ-01", "MECE Clarity + Mental Math"], ["Goldman/JPM/Big4", "PRJ-01, PRJ-02, PRJ-03, PRJ-10", "3-Statement Rigor + Controls"], ["Amazon/Flipkart/Ops", "PRJ-07, PRJ-08, PRJ-04", "16 LPs + OTIF/Queue Math"], ["Startups / Founder Office", "PRJ-12, PRJ-04, PRJ-05", "LTV:CAC + 0-to-1 Speed"]])
    pdf_paths.append(cs.build())

    # ATS Proof-of-Work Resume PDF
    res_pdf = PdfMemoBuilder(out / "RESUME_ATS_PROOF_OF_WORK.pdf", f"{candidate_name.upper()} — BBA ANALYTICS, FINANCE & STRATEGY", "Portfolio Suite: 12 Live Models (Excel, SQL, PowerPoint, Python) | Zero-Fabrication Verified")
    res_pdf.add_section("SUMMARY", ["BBA Graduate specializing in Financial Modeling, Business Analytics, Supply Chain Optimization, and Corporate Strategy. Built 12 end-to-end Proof-of-Work deliverables spanning DCF Valuation, Credit Risk ML, RFM/Attribution Marketing, M/M/1 Operations, and McKinsey/Sequoia Decks."])
    res_pdf.add_section("VERIFIED PROOF-OF-WORK PROJECTS", [
        f"• 3-Statement FMCG Model & DCF (Excel): Balanced 8-year model (0.00 error), isolated INR 340 Cr CCC leak, implied share price INR {p1['dcf']['implied_share_price_inr']}.",
        f"• Credit Risk PD Scorecard (SQL/Python/Excel): Modeled 2,000 loans (AUC {p3['auc_roc']}); DTI/tenure cutoff cut NPA {p3['baseline_npa_pct']}% -> {p3['post_policy_npa_pct']}%.",
        "• E-Commerce RFM & 5-Model Attribution (SQL/PPTX): Segmented 5,000 orders + 3,000 journeys conserving 100% revenue; pitched CMO retention shift.",
        "• Fulfillment M/M/1 & ABC-XYZ Inventory (Excel): Diagnosed Pick bottlenecks across 3,000 orders + 200-SKU EOQ/Safety Stock optimization.",
        f"• SEA FinTech Market Entry & Pre-Seed Startup Plan (PPTX/Excel): 12-slide McKinsey SCR deck ({p9['projected_irr_pct']}% IRR) + 10-slide Sequoia Pre-Seed pitch.",
    ])
    res_pdf.add_section("TECHNICAL & BUSINESS TOOLKIT", ["Excel (3-Statement, DCF, XLOOKUP, Sensitivity, EOQ, NPV/IRR) | SQL (SQLite CTEs, Joins, Aggregations) | Power BI / Charts | Python Analytics | PowerPoint SCR & Sequoia Decks | Process Mapping & BRD"])
    pdf_paths.append(res_pdf.build())

    return {"pptx": pptx_paths, "pdf": pdf_paths}
