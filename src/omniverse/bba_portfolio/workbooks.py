"""Real OpenPyXL Multi-Sheet Formula-Driven Excel Workbooks & Charts for all 12 BBA Projects."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import openpyxl
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


class ExcelBookBuilder:
    """Shared executive styling, formula, table & native chart builder for OpenPyXL."""

    NAVY_FILL = PatternFill("solid", fgColor="0F172A")
    SUB_FILL = PatternFill("solid", fgColor="1E293B")
    ACCENT_FILL = PatternFill("solid", fgColor="ECFEFF")
    ZEBRA_FILL = PatternFill("solid", fgColor="F8FAFC")
    INPUT_FONT = Font(name="Calibri", size=10, color="0000FF")
    FORMULA_FONT = Font(name="Calibri", size=10, color="000000")
    LINK_FONT = Font(name="Calibri", size=10, color="008000")
    HEADER_FONT = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    TITLE_FONT = Font(name="Calibri", size=14, bold=True, color="0F172A")
    BOLD_FONT = Font(name="Calibri", size=10, bold=True, color="0F172A")
    THIN_BORDER = Border(
        left=Side(style="thin", color="CBD5E1"),
        right=Side(style="thin", color="CBD5E1"),
        top=Side(style="thin", color="CBD5E1"),
        bottom=Side(style="thin", color="CBD5E1"),
    )

    def __init__(self) -> None:
        self.wb = openpyxl.Workbook()
        # Remove initial default sheet when adding named sheets cleanly
        self._default_used = False

    def add_sheet(self, title: str, freeze_cell: str = "B4") -> Any:
        if not self._default_used:
            ws = self.wb.active
            ws.title = title[:31]
            self._default_used = True
        else:
            ws = self.wb.create_sheet(title[:31])
        ws.views.sheetView[0].showGridLines = True
        ws.freeze_panes = freeze_cell
        return ws

    def write_banner(self, ws: Any, title: str, subtitle: str, max_col: int = 8) -> None:
        ws["A1"] = title
        ws["A1"].font = self.TITLE_FONT
        ws["A2"] = subtitle
        ws["A2"].font = Font(name="Calibri", size=9, italic=True, color="475569")
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_col)
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=max_col)

    def write_table_header(self, ws: Any, row: int, headers: Sequence[str], start_col: int = 1) -> None:
        for offset, h in enumerate(headers):
            c = ws.cell(row=row, column=start_col + offset, value=h)
            c.fill = self.NAVY_FILL
            c.font = self.HEADER_FONT
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            c.border = self.THIN_BORDER
        ws.row_dimensions[row].height = 24

    def set_cell(
        self,
        ws: Any,
        row: int,
        col: int,
        value: Any,
        *,
        num_format: Optional[str] = None,
        kind: str = "formula",
        bold: bool = False,
        fill: Optional[PatternFill] = None,
        align: str = "right",
    ) -> Any:
        cell = ws.cell(row=row, column=col, value=value)
        if kind == "input":
            cell.font = Font(name="Calibri", size=10, bold=bold, color="0000FF")
        elif kind == "link":
            cell.font = Font(name="Calibri", size=10, bold=bold, color="008000")
        elif kind == "label":
            cell.font = Font(name="Calibri", size=10, bold=bold, color="0F172A")
            align = "left"
        else:
            cell.font = Font(name="Calibri", size=10, bold=bold, color="000000")
        if num_format:
            cell.number_format = num_format
        if fill:
            cell.fill = fill
        cell.border = self.THIN_BORDER
        cell.alignment = Alignment(horizontal=align, vertical="center")
        return cell

    def add_bar_chart(
        self,
        ws: Any,
        *,
        title: str,
        data_min_col: int,
        data_max_col: int,
        data_min_row: int,
        data_max_row: int,
        cat_col: int,
        cat_min_row: int,
        cat_max_row: int,
        anchor: str,
    ) -> None:
        chart = BarChart()
        chart.title = title
        chart.style = 10
        chart.width = 16
        chart.height = 9
        data = Reference(ws, min_col=data_min_col, max_col=data_max_col, min_row=data_min_row, max_row=data_max_row)
        cats = Reference(ws, min_col=cat_col, min_row=cat_min_row, max_row=cat_max_row)
        chart.add_data(data, titles_from_data=True)
        chart.set_categories(cats)
        ws.add_chart(chart, anchor)

    def add_line_chart(
        self,
        ws: Any,
        *,
        title: str,
        data_min_col: int,
        data_max_col: int,
        data_min_row: int,
        data_max_row: int,
        cat_col: int,
        cat_min_row: int,
        cat_max_row: int,
        anchor: str,
    ) -> None:
        chart = LineChart()
        chart.title = title
        chart.style = 10
        chart.width = 16
        chart.height = 9
        data = Reference(ws, min_col=data_min_col, max_col=data_max_col, min_row=data_min_row, max_row=data_max_row)
        cats = Reference(ws, min_col=cat_col, min_row=cat_min_row, max_row=cat_max_row)
        chart.add_data(data, titles_from_data=True)
        chart.set_categories(cats)
        ws.add_chart(chart, anchor)

    def finalize(self, path: Path) -> Path:
        for ws in self.wb.worksheets:
            for col in ws.columns:
                max_len = 10
                col_letter = get_column_letter(col[0].column)
                for c in col:
                    val = str(c.value or "")
                    if val.startswith("="):
                        max_len = max(max_len, 14)
                    else:
                        max_len = max(max_len, min(38, len(val) + 3))
                ws.column_dimensions[col_letter].width = max_len
        path.parent.mkdir(parents=True, exist_ok=True)
        self.wb.save(path)
        return path


# ---------------------------------------------------------------------------
# Project 01: Integrated 3-Statement + Working Capital + DCF Model
# ---------------------------------------------------------------------------

def build_prj01_xlsx(out_path: Path, p1: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    years = p1["years"]
    rows = p1["rows"]
    dcf = p1["dcf"]

    # Tab 1: Executive Summary
    ws_exec = b.add_sheet("Executive_Summary", freeze_cell="A4")
    b.write_banner(ws_exec, "PRJ-01: INTEGRATED 3-STATEMENT FINANCIAL MODEL & DCF VALUATION (FMCG)", "All figures in INR Crores except share price | Blue=Inputs, Black=Formulas, Green=Cross-Sheet Links", 6)
    b.write_table_header(ws_exec, 4, ["Key Metric", "Value", "Benchmark / Status", "Analytical Insight"])
    summary_rows = [
        ("Active Scenario (1=Bull, 2=Base, 3=Bear)", "='Assumptions_Drivers'!C4", "Base Case Active", "Switch C4 on Assumptions_Drivers to stress test instantly"),
        ("FY26A Revenue (INR Cr)", "='Income_Statement'!D5", "Historical Actual", "Top-line resilience before mix premiumization"),
        ("FY31E Projected Revenue (INR Cr)", "='Income_Statement'!I5", "5-Year Forecast", "Driven by scenario growth assumptions"),
        ("FY26A EBITDA Margin %", "='Income_Statement'!D10", "300 bps Compression", "Driven by COGS raw material inflation"),
        ("Cash Conversion Cycle (FY26A Days)", "='Working_Capital_Debt'!D9", "Ballooned from 45d", "Working capital expansion trapped INR 340 Cr cash"),
        ("Balance Sheet Check (Max Abs Error)", "=MAX('Balance_Sheet'!B16:I16)", "MUST EQUAL 0.00", "Exact Assets = Liabilities + Equity accounting identity"),
        ("CAPM WACC %", "='DCF_Valuation_Sensitivity'!B9", "Discount Rate", "Blends 90% Equity (CAPM) + 10% After-Tax Debt"),
        ("Implied DCF Share Price (INR)", "='DCF_Valuation_Sensitivity'!B17", f"Market: INR {dcf['current_market_price_inr']}", "Intrinsic equity value per share from 5Y UFCF + TV"),
    ]
    for idx, (label, formula, bench, note) in enumerate(summary_rows, start=5):
        b.set_cell(ws_exec, idx, 1, label, kind="label", bold=True)
        fmt = "0.0%" if "Margin" in label or "WACC" in label else ("#,##0.00" if idx != 5 else "0")
        b.set_cell(ws_exec, idx, 2, formula, num_format=fmt, kind="link", bold=True)
        b.set_cell(ws_exec, idx, 3, bench, kind="label")
        b.set_cell(ws_exec, idx, 4, note, kind="label")

    # Tab 2: Assumptions & Drivers (with Scenario Selector)
    ws_drv = b.add_sheet("Assumptions_Drivers", freeze_cell="C6")
    b.write_banner(ws_drv, "OPERATING ASSUMPTIONS & SCENARIO ENGINE", "Change C4 (1=Bull, 2=Base, 3=Bear) to update forecast years dynamically", 10)
    b.set_cell(ws_drv, 4, 1, "Active Scenario Selector (1=Bull, 2=Base, 3=Bear):", kind="label", bold=True)
    b.set_cell(ws_drv, 4, 3, 2, kind="input", bold=True, num_format="0", fill=b.ACCENT_FILL)

    b.write_table_header(ws_drv, 6, ["Driver / Metric"] + years)
    driver_specs = [
        ("Revenue Growth %", [0.0, 0.082, 0.075, 0.095, 0.105, 0.110, 0.102, 0.095], "0.0%"),
        ("COGS % of Revenue", [0.560, 0.578, 0.598, 0.585, 0.572, 0.562, 0.555, 0.550], "0.0%"),
        ("SG&A % of Revenue", [0.220, 0.224, 0.228, 0.222, 0.218, 0.214, 0.210, 0.208], "0.0%"),
        ("CapEx % of Revenue", [0.042] * 8, "0.0%"),
        ("Effective Tax Rate %", [0.252] * 8, "0.0%"),
        ("Dividend Payout Ratio %", [0.35] * 8, "0.0%"),
        ("DSO (Receivables Days)", [r["dso"] for r in rows], "0.0"),
        ("DIO (Inventory Days)", [r["dio"] for r in rows], "0.0"),
        ("DPO (Payables Days)", [r["dpo"] for r in rows], "0.0"),
    ]
    for r_idx, (name, vals, fmt) in enumerate(driver_specs, start=7):
        b.set_cell(ws_drv, r_idx, 1, name, kind="label", bold=True)
        for c_off, val in enumerate(vals):
            b.set_cell(ws_drv, r_idx, 2 + c_off, val, kind="input", num_format=fmt)

    # Scenario uplift lookup table rows 18-20
    b.set_cell(ws_drv, 17, 1, "Scenario Parameter Table", kind="label", bold=True)
    b.write_table_header(ws_drv, 18, ["Scenario ID", "Name", "Rev Growth Delta", "COGS Delta"])
    for sc_i, (sid, sname, g_d, c_d) in enumerate([(1, "Bull Case", 0.02, -0.015), (2, "Base Case", 0.0, 0.0), (3, "Bear Case", -0.025, 0.02)], start=19):
        b.set_cell(ws_drv, sc_i, 1, sid, kind="input", num_format="0")
        b.set_cell(ws_drv, sc_i, 2, sname, kind="label")
        b.set_cell(ws_drv, sc_i, 3, g_d, kind="input", num_format="0.0%")
        b.set_cell(ws_drv, sc_i, 4, c_d, kind="input", num_format="0.0%")
    b.set_cell(ws_drv, 22, 1, "Active Growth Adj", kind="label", bold=True)
    b.set_cell(ws_drv, 22, 2, "=INDEX(C19:C21, C4)", kind="formula", num_format="0.0%", bold=True)
    b.set_cell(ws_drv, 23, 1, "Active COGS Adj", kind="label", bold=True)
    b.set_cell(ws_drv, 23, 2, "=INDEX(D19:D21, C4)", kind="formula", num_format="0.0%", bold=True)

    # Tab 3: Income Statement (100% live Excel formulas)
    ws_is = b.add_sheet("Income_Statement", freeze_cell="B5")
    b.write_banner(ws_is, "CONSOLIDATED INCOME STATEMENT (INR CRORES)", "Formula-linked to Assumptions_Drivers & Balance_Sheet Debt Schedule", 10)
    b.write_table_header(ws_is, 4, ["Line Item"] + years)
    is_labels = [
        (5, "Revenue"),
        (6, "COGS"),
        (7, "Gross Profit"),
        (8, "SG&A Expenses"),
        (9, "EBITDA"),
        (10, "EBITDA Margin %"),
        (11, "Depreciation & Amortization"),
        (12, "EBIT (Operating Income)"),
        (13, "Interest Expense"),
        (14, "EBT (Pre-Tax Profit)"),
        (15, "Income Tax"),
        (16, "Net Income (PAT)"),
        (17, "Dividends Declared"),
    ]
    for r_i, lbl in is_labels:
        b.set_cell(ws_is, r_i, 1, lbl, kind="label", bold=(r_i in (5, 7, 9, 12, 16)))

    for idx in range(len(years)):
        col = 2 + idx
        cl = get_column_letter(col)
        prev_cl = get_column_letter(col - 1)
        if idx == 0:
            b.set_cell(ws_is, 5, col, rows[0]["revenue"], kind="input", num_format="#,##0.00", bold=True)
        elif idx <= 2:
            b.set_cell(ws_is, 5, col, f"={prev_cl}5*(1+'Assumptions_Drivers'!{cl}7)", kind="formula", num_format="#,##0.00", bold=True)
        else:
            b.set_cell(ws_is, 5, col, f"={prev_cl}5*(1+'Assumptions_Drivers'!{cl}7+'Assumptions_Drivers'!$B$22)", kind="formula", num_format="#,##0.00", bold=True)

        cogs_adj = "+'Assumptions_Drivers'!$B$23" if idx >= 3 else ""
        b.set_cell(ws_is, 6, col, f"={cl}5*('Assumptions_Drivers'!{cl}8{cogs_adj})", kind="formula", num_format="#,##0.00")
        b.set_cell(ws_is, 7, col, f"={cl}5-{cl}6", kind="formula", num_format="#,##0.00", bold=True)
        b.set_cell(ws_is, 8, col, f"={cl}5*'Assumptions_Drivers'!{cl}9", kind="formula", num_format="#,##0.00")
        b.set_cell(ws_is, 9, col, f"={cl}7-{cl}8", kind="formula", num_format="#,##0.00", bold=True, fill=b.ACCENT_FILL)
        b.set_cell(ws_is, 10, col, f"={cl}9/{cl}5", kind="formula", num_format="0.0%")
        b.set_cell(ws_is, 11, col, f"='Working_Capital_Debt'!{cl}12", kind="link", num_format="#,##0.00")
        b.set_cell(ws_is, 12, col, f"={cl}9-{cl}11", kind="formula", num_format="#,##0.00", bold=True)
        b.set_cell(ws_is, 13, col, f"='Working_Capital_Debt'!{cl}15", kind="link", num_format="#,##0.00")
        b.set_cell(ws_is, 14, col, f"={cl}12-{cl}13", kind="formula", num_format="#,##0.00")
        b.set_cell(ws_is, 15, col, f"=MAX(0,{cl}14*'Assumptions_Drivers'!{cl}11)", kind="formula", num_format="#,##0.00")
        b.set_cell(ws_is, 16, col, f"={cl}14-{cl}15", kind="formula", num_format="#,##0.00", bold=True, fill=b.ACCENT_FILL)
        b.set_cell(ws_is, 17, col, f"={cl}16*'Assumptions_Drivers'!{cl}12", kind="formula", num_format="#,##0.00")

    b.add_bar_chart(ws_is, title="Revenue vs EBITDA Growth Trajectory (INR Cr)", data_min_col=1, data_max_col=9, data_min_row=5, data_max_row=9, cat_col=2, cat_min_row=4, cat_max_row=4, anchor="B20")

    # Tab 4: Working Capital & Debt Schedule (needed by IS & BS)
    ws_wc = b.add_sheet("Working_Capital_Debt", freeze_cell="B5")
    b.write_banner(ws_wc, "WORKING CAPITAL, PP&E & DEBT SCHEDULE (INR CRORES)", "Captures DSO/DIO/DPO Cash Conversion Cycle dynamics", 10)
    b.write_table_header(ws_wc, 4, ["Schedule Item"] + years)
    wc_rows = [
        (5, "Accounts Receivable (AR)"),
        (6, "Inventory"),
        (7, "Accounts Payable (AP)"),
        (8, "Net Working Capital (NWC)"),
        (9, "Cash Conversion Cycle (Days)"),
        (10, "CapEx"),
        (11, "Opening Net PP&E"),
        (12, "Depreciation (8.5% Opening PP&E)"),
        (13, "Ending Net PP&E"),
        (14, "Total Debt (Ending)"),
        (15, "Interest Expense (8.2% Opening Debt)"),
    ]
    for r_i, lbl in wc_rows:
        b.set_cell(ws_wc, r_i, 1, lbl, kind="label", bold=(r_i in (8, 9, 13, 14)))

    for idx in range(len(years)):
        col = 2 + idx
        cl = get_column_letter(col)
        prev_cl = get_column_letter(col - 1)
        b.set_cell(ws_wc, 5, col, f"='Income_Statement'!{cl}5*('Assumptions_Drivers'!{cl}13/365)", kind="link", num_format="#,##0.00")
        b.set_cell(ws_wc, 6, col, f"='Income_Statement'!{cl}6*('Assumptions_Drivers'!{cl}14/365)", kind="link", num_format="#,##0.00")
        b.set_cell(ws_wc, 7, col, f"='Income_Statement'!{cl}6*('Assumptions_Drivers'!{cl}15/365)", kind="link", num_format="#,##0.00")
        b.set_cell(ws_wc, 8, col, f"={cl}5+{cl}6-{cl}7", kind="formula", num_format="#,##0.00", bold=True)
        b.set_cell(ws_wc, 9, col, f"='Assumptions_Drivers'!{cl}13+'Assumptions_Drivers'!{cl}14-'Assumptions_Drivers'!{cl}15", kind="link", num_format="0.0", bold=True, fill=b.ACCENT_FILL)
        b.set_cell(ws_wc, 10, col, f"='Income_Statement'!{cl}5*'Assumptions_Drivers'!{cl}10", kind="link", num_format="#,##0.00")
        if idx == 0:
            b.set_cell(ws_wc, 11, col, 1450.0, kind="input", num_format="#,##0.00")
            b.set_cell(ws_wc, 14, col, 495.0, kind="input", num_format="#,##0.00")
            b.set_cell(ws_wc, 15, col, 480.0 * 0.082, kind="input", num_format="#,##0.00")
        else:
            b.set_cell(ws_wc, 11, col, f"={prev_cl}13", kind="formula", num_format="#,##0.00")
            delta_d = 15.0 if idx <= 2 else -35.0
            b.set_cell(ws_wc, 14, col, f"=MAX(0,{prev_cl}14+({delta_d}))", kind="formula", num_format="#,##0.00")
            b.set_cell(ws_wc, 15, col, f"={prev_cl}14*0.082", kind="formula", num_format="#,##0.00")
        b.set_cell(ws_wc, 12, col, f"={cl}11*0.085", kind="formula", num_format="#,##0.00")
        b.set_cell(ws_wc, 13, col, f"={cl}11+{cl}10-{cl}12", kind="formula", num_format="#,##0.00", bold=True)

    # Tab 5: Balance Sheet
    ws_bs = b.add_sheet("Balance_Sheet", freeze_cell="B5")
    b.write_banner(ws_bs, "CONSOLIDATED BALANCE SHEET (INR CRORES)", "Row 16 enforces strict Assets - (Liabilities + Equity) = 0.00 check", 10)
    b.write_table_header(ws_bs, 4, ["Balance Sheet Item"] + years)
    bs_items = [
        (5, "Cash & Equivalents"),
        (6, "Accounts Receivable"),
        (7, "Inventory"),
        (8, "Net PP&E"),
        (9, "Total Assets"),
        (11, "Accounts Payable"),
        (12, "Total Debt"),
        (13, "Share Capital"),
        (14, "Retained Earnings"),
        (15, "Total Liabilities & Equity"),
        (16, "Balance Check (Assets - L&E)"),
    ]
    for r_i, lbl in bs_items:
        b.set_cell(ws_bs, r_i, 1, lbl, kind="label", bold=(r_i in (9, 15, 16)))

    for idx in range(len(years)):
        col = 2 + idx
        cl = get_column_letter(col)
        prev_cl = get_column_letter(col - 1)
        b.set_cell(ws_bs, 5, col, f"='Cash_Flow_Statement'!{cl}15", kind="link", num_format="#,##0.00")
        b.set_cell(ws_bs, 6, col, f"='Working_Capital_Debt'!{cl}5", kind="link", num_format="#,##0.00")
        b.set_cell(ws_bs, 7, col, f"='Working_Capital_Debt'!{cl}6", kind="link", num_format="#,##0.00")
        b.set_cell(ws_bs, 8, col, f"='Working_Capital_Debt'!{cl}13", kind="link", num_format="#,##0.00")
        b.set_cell(ws_bs, 9, col, f"=SUM({cl}5:{cl}8)", kind="formula", num_format="#,##0.00", bold=True, fill=b.ACCENT_FILL)

        b.set_cell(ws_bs, 11, col, f"='Working_Capital_Debt'!{cl}7", kind="link", num_format="#,##0.00")
        b.set_cell(ws_bs, 12, col, f"='Working_Capital_Debt'!{cl}14", kind="link", num_format="#,##0.00")
        b.set_cell(ws_bs, 13, col, 200.0 if idx == 0 else f"={prev_cl}13", kind="input" if idx == 0 else "formula", num_format="#,##0.00")
        if idx == 0:
            b.set_cell(ws_bs, 14, col, f"=1810+'Income_Statement'!{cl}16-'Income_Statement'!{cl}17", kind="formula", num_format="#,##0.00")
        else:
            b.set_cell(ws_bs, 14, col, f"={prev_cl}14+'Income_Statement'!{cl}16-'Income_Statement'!{cl}17", kind="formula", num_format="#,##0.00")
        b.set_cell(ws_bs, 15, col, f"=SUM({cl}11:{cl}14)", kind="formula", num_format="#,##0.00", bold=True, fill=b.ACCENT_FILL)
        b.set_cell(ws_bs, 16, col, f"=ROUND({cl}9-{cl}15,6)", kind="formula", num_format="0.0000", bold=True)

    # Tab 6: Cash Flow Statement
    ws_cf = b.add_sheet("Cash_Flow_Statement", freeze_cell="B5")
    b.write_banner(ws_cf, "CASH FLOW STATEMENT (INR CRORES)", "Indirect method linking PAT + D&A - Delta NWC -> Ending Cash", 10)
    b.write_table_header(ws_cf, 4, ["Cash Flow Line Item"] + years)
    cf_items = [
        (5, "Net Income (PAT)"),
        (6, "Add: D&A"),
        (7, "Less: Change in NWC"),
        (8, "Cash Flow from Operations (CFO)"),
        (9, "Capital Expenditures (CapEx)"),
        (10, "Cash Flow from Investing (CFI)"),
        (11, "Net Debt Issuance / (Repayment)"),
        (12, "Dividends Paid"),
        (13, "Cash Flow from Financing (CFF)"),
        (14, "Beginning Cash"),
        (15, "Ending Cash"),
    ]
    for r_i, lbl in cf_items:
        b.set_cell(ws_cf, r_i, 1, lbl, kind="label", bold=(r_i in (8, 10, 13, 15)))

    for idx in range(len(years)):
        col = 2 + idx
        cl = get_column_letter(col)
        prev_cl = get_column_letter(col - 1)
        b.set_cell(ws_cf, 5, col, f"='Income_Statement'!{cl}16", kind="link", num_format="#,##0.00")
        b.set_cell(ws_cf, 6, col, f"='Income_Statement'!{cl}11", kind="link", num_format="#,##0.00")
        if idx == 0:
            # FY23 opening NWC = 290 + 440 - 310 = 420
            b.set_cell(ws_cf, 7, col, f"='Working_Capital_Debt'!{cl}8-420", kind="formula", num_format="#,##0.00")
            b.set_cell(ws_cf, 11, col, f"='Working_Capital_Debt'!{cl}14-480", kind="formula", num_format="#,##0.00")
            b.set_cell(ws_cf, 14, col, 620.0, kind="input", num_format="#,##0.00")
        else:
            b.set_cell(ws_cf, 7, col, f"='Working_Capital_Debt'!{cl}8-'Working_Capital_Debt'!{prev_cl}8", kind="formula", num_format="#,##0.00")
            b.set_cell(ws_cf, 11, col, f"='Working_Capital_Debt'!{cl}14-'Working_Capital_Debt'!{prev_cl}14", kind="formula", num_format="#,##0.00")
            b.set_cell(ws_cf, 14, col, f"={prev_cl}15", kind="formula", num_format="#,##0.00")

        b.set_cell(ws_cf, 8, col, f"={cl}5+{cl}6-{cl}7", kind="formula", num_format="#,##0.00", bold=True, fill=b.ACCENT_FILL)
        b.set_cell(ws_cf, 9, col, f"=-'Working_Capital_Debt'!{cl}10", kind="link", num_format="#,##0.00")
        b.set_cell(ws_cf, 10, col, f"={cl}9", kind="formula", num_format="#,##0.00", bold=True)
        b.set_cell(ws_cf, 12, col, f"=-'Income_Statement'!{cl}17", kind="link", num_format="#,##0.00")
        b.set_cell(ws_cf, 13, col, f"={cl}11+{cl}12", kind="formula", num_format="#,##0.00", bold=True)
        b.set_cell(ws_cf, 15, col, f"={cl}14+{cl}8+{cl}10+{cl}13", kind="formula", num_format="#,##0.00", bold=True, fill=b.ACCENT_FILL)

    # Tab 7: DCF Valuation & 5x5 Sensitivity Grid
    ws_dcf = b.add_sheet("DCF_Valuation_Sensitivity", freeze_cell="B4")
    b.write_banner(ws_dcf, "DISCOUNTED CASH FLOW (DCF) VALUATION & 5x5 SENSITIVITY MATRIX", "CAPM Cost of Equity, WACC, 5Y Unlevered FCF & Gordon Growth Terminal Value", 8)
    b.write_table_header(ws_dcf, 4, ["CAPM & WACC Component", "Value", "Notes"])
    wacc_rows = [
        (5, "Risk-Free Rate (10Y G-Sec)", dcf["rf_pct"] / 100.0, "input", "0.00%", "10Y Sovereign Yield"),
        (6, "Equity Beta", dcf["beta"], "input", "0.00", "FMCG Peer Unlevered/Relevered Beta"),
        (7, "Equity Risk Premium (ERP)", dcf["erp_pct"] / 100.0, "input", "0.00%", "India Market ERP"),
        (8, "Cost of Equity (Ke = Rf + Beta*ERP)", "=B5+B6*B7", "formula", "0.00%", "CAPM Output"),
        (9, "Blended WACC (90% Equity / 10% Debt)", "=0.90*B8+0.10*(0.082*(1-0.252))", "formula", "0.00%", "Corporate Hurdle Rate"),
        (10, "Terminal Perpetuity Growth Rate (g)", dcf["terminal_growth_pct"] / 100.0, "input", "0.00%", "Long-run nominal GDP anchor"),
    ]
    for r_i, lbl, val, kind, fmt, note in wacc_rows:
        b.set_cell(ws_dcf, r_i, 1, lbl, kind="label", bold=(r_i in (8, 9)))
        b.set_cell(ws_dcf, r_i, 2, val, kind=kind, num_format=fmt, bold=(r_i in (8, 9)))
        b.set_cell(ws_dcf, r_i, 3, note, kind="label")

    # 5-Year Forecast UFCF linked from IS & CF
    b.write_table_header(ws_dcf, 12, ["DCF Forecast Year"] + years[3:])
    b.set_cell(ws_dcf, 13, 1, "Unlevered Free Cash Flow (UFCF)", kind="label", bold=True)
    for idx in range(3, 8):
        col = 2 + (idx - 3)
        cl_src = get_column_letter(2 + idx)
        # EBIT*(1-tax) + DA - CapEx - Delta NWC
        b.set_cell(ws_dcf, 13, col, f"='Income_Statement'!{cl_src}12*(1-'Assumptions_Drivers'!{cl_src}11)+'Income_Statement'!{cl_src}11-'Working_Capital_Debt'!{cl_src}10-'Cash_Flow_Statement'!{cl_src}7", kind="formula", num_format="#,##0.00")

    b.set_cell(ws_dcf, 15, 1, "PV of 5Y UFCF (NPV)", kind="label", bold=True)
    b.set_cell(ws_dcf, 15, 2, "=NPV(B9, B13:F13)", kind="formula", num_format="#,##0.00", bold=True)
    b.set_cell(ws_dcf, 16, 1, "PV of Terminal Value", kind="label", bold=True)
    b.set_cell(ws_dcf, 16, 2, "=(F13*(1+B10)/(B9-B10))/((1+B9)^5)", kind="formula", num_format="#,##0.00", bold=True)
    b.set_cell(ws_dcf, 17, 1, "Implied Equity Value per Share (INR)", kind="label", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws_dcf, 17, 2, "=((B15+B16-('Balance_Sheet'!D12-'Balance_Sheet'!D5))/20)*10", kind="formula", num_format="#,##0.00", bold=True, fill=b.ACCENT_FILL)

    # 5x5 Sensitivity Matrix: WACC (rows) x Terminal Growth (cols)
    b.set_cell(ws_dcf, 20, 1, "5x5 Share Price Sensitivity (WACC vs Terminal g)", kind="label", bold=True)
    tg_vals = [0.038, 0.043, 0.048, 0.053, 0.058]
    wacc_vals = [0.105, 0.110, 0.116, 0.122, 0.128]
    b.write_table_header(ws_dcf, 21, ["WACC \\ Term g"] + [f"{g*100:.1f}%" for g in tg_vals])
    for j, g_val in enumerate(tg_vals):
        b.set_cell(ws_dcf, 22, 2 + j, g_val, kind="input", num_format="0.0%")
    for i, w_val in enumerate(wacc_vals):
        row = 23 + i
        b.set_cell(ws_dcf, row, 1, w_val, kind="input", num_format="0.0%", bold=True)
        for j in range(len(tg_vals)):
            col = 2 + j
            col_l = get_column_letter(col)
            # Dynamic Excel formula referencing row WACC ($A{row}) and col growth ({col_l}$22)
            formula = f"=((NPV($A{row},$B$13:$F$13)+(($F$13*(1+{col_l}$22)/($A{row}-{col_l}$22))/((1+$A{row})^5))-('Balance_Sheet'!$D$12-'Balance_Sheet'!$D$5))/20)*10"
            b.set_cell(ws_dcf, row, col, formula, kind="formula", num_format="#,##0.00")

    return b.finalize(out_path)


# ---------------------------------------------------------------------------
# Generic Parameterized Builders for Projects 02..12 (Live Formulas + Charts)
# ---------------------------------------------------------------------------

def _populate_simple_table(
    b: ExcelBookBuilder,
    ws: Any,
    start_row: int,
    headers: Sequence[str],
    rows: Sequence[Sequence[Tuple[Any, str, Optional[str]]]],
) -> int:
    b.write_table_header(ws, start_row, headers)
    cur = start_row + 1
    for row_data in rows:
        for c_off, (val, kind, fmt) in enumerate(row_data):
            b.set_cell(ws, cur, 1 + c_off, val, kind=kind, num_format=fmt)
        cur += 1
    return cur


def build_prj02_xlsx(out_path: Path, p2: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    ws_sum = b.add_sheet("Executive_Summary", freeze_cell="A5")
    b.write_banner(ws_sum, "PRJ-02: SAAS BUDGET VS ACTUAL (BvA) VARIANCE & FINOPS CONTROL", "SUMIFS Rollup across Monthly Ledger with Price vs Volume Decomposition", 7)
    depts = ["Engineering", "Sales", "Marketing", "G&A", "Customer Success"]
    b.write_table_header(ws_sum, 4, ["Department", "Annual Budget", "Annual Actual", "Volume Variance", "Price Variance", "Total Variance", "Variance %"])
    for idx, dept in enumerate(depts, start=5):
        b.set_cell(ws_sum, idx, 1, dept, kind="label", bold=True)
        b.set_cell(ws_sum, idx, 2, f'=SUMIF(Monthly_Ledger!C$5:C$64, A{idx}, Monthly_Ledger!H$5:H$64)', kind="formula", num_format="#,##0.00")
        b.set_cell(ws_sum, idx, 3, f'=SUMIF(Monthly_Ledger!C$5:C$64, A{idx}, Monthly_Ledger!I$5:I$64)', kind="formula", num_format="#,##0.00")
        b.set_cell(ws_sum, idx, 4, f'=SUMIF(Monthly_Ledger!C$5:C$64, A{idx}, Monthly_Ledger!J$5:J$64)', kind="formula", num_format="#,##0.00")
        b.set_cell(ws_sum, idx, 5, f'=SUMIF(Monthly_Ledger!C$5:C$64, A{idx}, Monthly_Ledger!K$5:K$64)', kind="formula", num_format="#,##0.00")
        b.set_cell(ws_sum, idx, 6, f"=C{idx}-B{idx}", kind="formula", num_format="#,##0.00", bold=True)
        b.set_cell(ws_sum, idx, 7, f"=F{idx}/B{idx}", kind="formula", num_format="0.0%", bold=True)
    b.set_cell(ws_sum, 10, 1, "TOTAL COMPANY", kind="label", bold=True, fill=b.ACCENT_FILL)
    for col_i in range(2, 7):
        cl = get_column_letter(col_i)
        b.set_cell(ws_sum, 10, col_i, f"=SUM({cl}5:{cl}9)", kind="formula", num_format="#,##0.00", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws_sum, 10, 7, "=F10/B10", kind="formula", num_format="0.0%", bold=True, fill=b.ACCENT_FILL)
    b.add_bar_chart(ws_sum, title="Annual Budget vs Actual Spend by Department", data_min_col=2, data_max_col=3, data_min_row=4, data_max_row=9, cat_col=1, cat_min_row=5, cat_max_row=9, anchor="B13")

    ws_det = b.add_sheet("Monthly_Ledger", freeze_cell="D5")
    b.write_banner(ws_det, "MONTHLY BvA PRICE & VOLUME VARIANCE LEDGER (60 RECORDS)", "H=B*C, I=D*E, Volume Var=(ActQty-BudQty)*BudPrice, Price Var=(ActPrice-BudPrice)*ActQty", 14)
    b.write_table_header(ws_det, 4, ["Month", "Quarter", "Department", "Budget Qty", "Budget Price", "Actual Qty", "Actual Price", "Budget INR", "Actual INR", "Volume Var", "Price Var", "Total Var", "Var %", "RAG Status"])
    for idx, rec in enumerate(p2["records"], start=5):
        b.set_cell(ws_det, idx, 1, rec["month"], kind="label")
        b.set_cell(ws_det, idx, 2, rec["quarter"], kind="label")
        b.set_cell(ws_det, idx, 3, rec["department"], kind="label")
        b.set_cell(ws_det, idx, 4, rec["budget_qty"], kind="input", num_format="0.0")
        b.set_cell(ws_det, idx, 5, rec["budget_unit_cost_inr"], kind="input", num_format="#,##0.00")
        b.set_cell(ws_det, idx, 6, rec["actual_qty"], kind="input", num_format="0.0")
        b.set_cell(ws_det, idx, 7, rec["actual_unit_cost_inr"], kind="input", num_format="#,##0.00")
        b.set_cell(ws_det, idx, 8, f"=D{idx}*E{idx}", kind="formula", num_format="#,##0.00")
        b.set_cell(ws_det, idx, 9, f"=F{idx}*G{idx}", kind="formula", num_format="#,##0.00")
        b.set_cell(ws_det, idx, 10, f"=(F{idx}-D{idx})*E{idx}", kind="formula", num_format="#,##0.00")
        b.set_cell(ws_det, idx, 11, f"=(G{idx}-E{idx})*F{idx}", kind="formula", num_format="#,##0.00")
        b.set_cell(ws_det, idx, 12, f"=I{idx}-H{idx}", kind="formula", num_format="#,##0.00", bold=True)
        b.set_cell(ws_det, idx, 13, f"=L{idx}/H{idx}", kind="formula", num_format="0.0%")
        b.set_cell(ws_det, idx, 14, f'=IF(M{idx}>0.1,"RED",IF(M{idx}>0.04,"AMBER","GREEN"))', kind="formula", align="center")

    return b.finalize(out_path)


def build_prj03_xlsx(out_path: Path, p3: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    ws = b.add_sheet("Credit_Risk_Summary", freeze_cell="A5")
    b.write_banner(ws, "PRJ-03: RETAIL NBFC CREDIT RISK SCORECARD & NPA POLICY SIMULATION", f"2,000 Loans | Logistic Regression AUC-ROC = {p3['auc_roc']} | LGD = 60%", 6)
    b.write_table_header(ws, 4, ["Risk Tier", "Loan Count", "Default Count", "NPA Rate %", "Expected Loss (Lakh)"])
    for i, tier in enumerate(["LOW", "MEDIUM", "HIGH"], start=5):
        b.set_cell(ws, i, 1, tier, kind="label", bold=True)
        b.set_cell(ws, i, 2, f'=COUNTIF(Loan_Sample!L$5:L$504, A{i})', kind="formula", num_format="#,##0")
        b.set_cell(ws, i, 3, f'=COUNTIFS(Loan_Sample!L$5:L$504, A{i}, Loan_Sample!I$5:I$504, 1)', kind="formula", num_format="#,##0")
        b.set_cell(ws, i, 4, f"=IF(B{i}>0, C{i}/B{i}, 0)", kind="formula", num_format="0.0%", bold=True)
        b.set_cell(ws, i, 5, f'=SUMIF(Loan_Sample!L$5:L$504, A{i}, Loan_Sample!K$5:K$504)', kind="formula", num_format="#,##0.00")

    b.set_cell(ws, 9, 1, "Underwriting Rule Simulation (DTI > 0.42 & Tenure < 2y Cut)", kind="label", bold=True)
    b.write_table_header(ws, 10, ["Metric", "Baseline Portfolio", "Post-Policy Book", "Delta / Impact"])
    b.set_cell(ws, 11, 1, "Portfolio NPA %", kind="label", bold=True)
    b.set_cell(ws, 11, 2, p3["baseline_npa_pct"] / 100.0, kind="input", num_format="0.00%")
    b.set_cell(ws, 11, 3, p3["post_policy_npa_pct"] / 100.0, kind="input", num_format="0.00%")
    b.set_cell(ws, 11, 4, "=C11-B11", kind="formula", num_format="0.00%", bold=True)
    b.add_bar_chart(ws, title="NPA Rate % by Predicted Risk Tier", data_min_col=4, data_max_col=4, data_min_row=4, data_max_row=7, cat_col=1, cat_min_row=5, cat_max_row=7, anchor="B14")

    ws_d = b.add_sheet("Loan_Sample", freeze_cell="B5")
    b.write_banner(ws_d, "SAMPLE LOAN BOOK (500 RECORDS OF 2,000)", "Expected Loss = PD * 60% LGD * Exposure", 12)
    b.write_table_header(ws_d, 4, ["Loan ID", "Emp Type", "Purpose", "Income (L)", "Loan Amt (L)", "Credit Score", "Emp Yrs", "DTI", "Defaulted", "Predicted PD", "Expected Loss (L)", "Risk Tier"])
    for idx, r in enumerate(p3["rows"][:500], start=5):
        b.set_cell(ws_d, idx, 1, r["loan_id"], kind="label")
        b.set_cell(ws_d, idx, 2, r["employment_type"], kind="label")
        b.set_cell(ws_d, idx, 3, r["loan_purpose"], kind="label")
        b.set_cell(ws_d, idx, 4, r["annual_income_lakh"], kind="input", num_format="0.00")
        b.set_cell(ws_d, idx, 5, r["loan_amount_lakh"], kind="input", num_format="0.00")
        b.set_cell(ws_d, idx, 6, r["credit_score"], kind="input", num_format="0")
        b.set_cell(ws_d, idx, 7, r["emp_years"], kind="input", num_format="0.0")
        b.set_cell(ws_d, idx, 8, r["dti_ratio"], kind="input", num_format="0.000")
        b.set_cell(ws_d, idx, 9, r["defaulted"], kind="input", num_format="0")
        b.set_cell(ws_d, idx, 10, r["predicted_pd"], kind="input", num_format="0.0%")
        b.set_cell(ws_d, idx, 11, f"=J{idx}*0.60*E{idx}", kind="formula", num_format="0.000")
        b.set_cell(ws_d, idx, 12, f'=IF(J{idx}>=0.25,"HIGH",IF(J{idx}>=0.10,"MEDIUM","LOW"))', kind="formula", align="center")
    return b.finalize(out_path)


def build_prj04_xlsx(out_path: Path, p4: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    ws = b.add_sheet("RFM_Segmentation", freeze_cell="A5")
    b.write_banner(ws, "PRJ-04: RFM CUSTOMER SEGMENTATION & CLV:CAC OPTIMIZER", f"5,000 Transactions | {p4['active_customers']} Active Customers | Blended CAC = INR {p4['cac_inr']}", 8)
    b.write_table_header(ws, 4, ["RFM Segment", "Customers", "Orders", "Revenue (INR)", "Revenue Share %", "Avg CLV (INR)", "CAC (INR)", "CLV:CAC Ratio"])
    segs = list(p4["segments"].items())
    end_r = 4 + len(segs)
    for idx, (seg_name, vals) in enumerate(segs, start=5):
        b.set_cell(ws, idx, 1, seg_name, kind="label", bold=True)
        b.set_cell(ws, idx, 2, vals["customers"], kind="input", num_format="#,##0")
        b.set_cell(ws, idx, 3, vals["orders"], kind="input", num_format="#,##0")
        b.set_cell(ws, idx, 4, vals["revenue_inr"], kind="input", num_format="#,##0.00")
        b.set_cell(ws, idx, 5, f"=D{idx}/SUM($D$5:$D${end_r})", kind="formula", num_format="0.0%")
        b.set_cell(ws, idx, 6, f"=(D{idx}/C{idx})*(C{idx}/B{idx})*0.44*1.8", kind="formula", num_format="#,##0.00")
        b.set_cell(ws, idx, 7, p4["cac_inr"], kind="input", num_format="#,##0.00")
        b.set_cell(ws, idx, 8, f"=F{idx}/G{idx}", kind="formula", num_format="0.00", bold=True)
    tot_r = end_r + 1
    b.set_cell(ws, tot_r, 1, "TOTAL PORTFOLIO", kind="label", bold=True, fill=b.ACCENT_FILL)
    for col_i in (2, 3, 4):
        cl = get_column_letter(col_i)
        b.set_cell(ws, tot_r, col_i, f"=SUM({cl}5:{cl}{end_r})", kind="formula", num_format="#,##0.00" if col_i == 4 else "#,##0", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, tot_r, 5, f"=SUM(E5:E{end_r})", kind="formula", num_format="0.0%", bold=True, fill=b.ACCENT_FILL)
    b.add_bar_chart(ws, title="Revenue by RFM Segment (INR)", data_min_col=4, data_max_col=4, data_min_row=4, data_max_row=end_r, cat_col=1, cat_min_row=5, cat_max_row=end_r, anchor="B14")
    return b.finalize(out_path)


def build_prj05_xlsx(out_path: Path, p5: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    ws = b.add_sheet("Attribution_Simulator", freeze_cell="A5")
    b.write_banner(ws, "PRJ-05: 5-MODEL MULTI-TOUCH ATTRIBUTION & ROAS BUDGET SIMULATOR", "3,000 Customer Journeys | Total Attributed Revenue conserved identically across all 5 models", 8)
    b.write_table_header(ws, 4, ["Channel", "Ad Spend (INR)", "Last Click", "First Click", "Linear", "Time Decay", "Position Based", "Time-Decay ROAS"])
    channels = p5["channels"]
    mods = p5["attribution_models"]
    for idx, ch in enumerate(channels, start=5):
        b.set_cell(ws, idx, 1, ch, kind="label", bold=True)
        b.set_cell(ws, idx, 2, p5["spend_inr"][ch], kind="input", num_format="#,##0")
        b.set_cell(ws, idx, 3, mods["last_click"][ch], kind="input", num_format="#,##0.00")
        b.set_cell(ws, idx, 4, mods["first_click"][ch], kind="input", num_format="#,##0.00")
        b.set_cell(ws, idx, 5, mods["linear"][ch], kind="input", num_format="#,##0.00")
        b.set_cell(ws, idx, 6, mods["time_decay"][ch], kind="input", num_format="#,##0.00")
        b.set_cell(ws, idx, 7, mods["position_based"][ch], kind="input", num_format="#,##0.00")
        b.set_cell(ws, idx, 8, f"=F{idx}/B{idx}", kind="formula", num_format="0.00", bold=True)
    b.set_cell(ws, 10, 1, "TOTAL CONSERVED", kind="label", bold=True, fill=b.ACCENT_FILL)
    for col_i in range(2, 8):
        cl = get_column_letter(col_i)
        b.set_cell(ws, 10, col_i, f"=SUM({cl}5:{cl}9)", kind="formula", num_format="#,##0.00", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 10, 8, "=F10/B10", kind="formula", num_format="0.00", bold=True, fill=b.ACCENT_FILL)
    b.add_bar_chart(ws, title="Last-Click vs Time-Decay Attribution Shift", data_min_col=3, data_max_col=7, data_min_row=4, data_max_row=9, cat_col=1, cat_min_row=5, cat_max_row=9, anchor="B13")
    return b.finalize(out_path)


def build_prj06_xlsx(out_path: Path, p6: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    ws = b.add_sheet("Brand_Sentiment_Scorecard", freeze_cell="A5")
    b.write_banner(ws, "PRJ-06: VOICE OF CUSTOMER (VoC) ASPECT SENTIMENT SCORECARD", f"1,500 Reviews Analyzed | Average Rating = {p6['avg_rating']}/5.0 | Net Sentiment = (%Pos - %Neg)", 7)
    b.write_table_header(ws, 4, ["Product Aspect", "Positive", "Neutral", "Negative", "Total Mentions", "Positive %", "Net Sentiment Score"])
    for idx, (asp, st) in enumerate(p6["aspect_stats"].items(), start=5):
        b.set_cell(ws, idx, 1, asp, kind="label", bold=True)
        b.set_cell(ws, idx, 2, st["pos"], kind="input", num_format="#,##0")
        b.set_cell(ws, idx, 3, st["neu"], kind="input", num_format="#,##0")
        b.set_cell(ws, idx, 4, st["neg"], kind="input", num_format="#,##0")
        b.set_cell(ws, idx, 5, f"=SUM(B{idx}:D{idx})", kind="formula", num_format="#,##0")
        b.set_cell(ws, idx, 6, f"=B{idx}/E{idx}", kind="formula", num_format="0.0%")
        b.set_cell(ws, idx, 7, f"=(B{idx}-D{idx})/E{idx}", kind="formula", num_format="0.0%", bold=True)
    b.add_bar_chart(ws, title="Positive vs Negative Review Volume by Aspect", data_min_col=2, data_max_col=4, data_min_row=4, data_max_row=9, cat_col=1, cat_min_row=5, cat_max_row=9, anchor="B12")
    return b.finalize(out_path)


def build_prj07_xlsx(out_path: Path, p7: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    ws = b.add_sheet("Fulfillment_Bottleneck", freeze_cell="A5")
    b.write_banner(ws, "PRJ-07: FULFILLMENT PARETO BOTTLENECK & M/M/1 QUEUEING MODEL", f"3,000 Orders | Baseline OTIF = {p7['baseline_otif_pct']}% | Live Queueing Wait-Time Calculator", 6)
    b.write_table_header(ws, 4, ["Fulfillment Stage", "Excess Delay Hours", "Delay Share %", "Cumulative Pareto %"])
    sorted_stages = sorted(p7["stage_delay_hours"].items(), key=lambda x: x[1], reverse=True)
    for idx, (stg, hrs) in enumerate(sorted_stages, start=5):
        b.set_cell(ws, idx, 1, stg, kind="label", bold=True)
        b.set_cell(ws, idx, 2, hrs, kind="input", num_format="#,##0.0")
        b.set_cell(ws, idx, 3, f"=B{idx}/SUM($B$5:$B$8)", kind="formula", num_format="0.0%")
        b.set_cell(ws, idx, 4, f"=SUM($C$5:C{idx})", kind="formula", num_format="0.0%", bold=True)

    b.write_table_header(ws, 11, ["M/M/1 Picking Queue Model", "Baseline Peak", "Staggered Shift", "Improvement"])
    b.set_cell(ws, 12, 1, "Arrival Rate lambda (orders/hr)", kind="label")
    b.set_cell(ws, 12, 2, 46.0, kind="input", num_format="0.0")
    b.set_cell(ws, 12, 3, 46.0, kind="input", num_format="0.0")
    b.set_cell(ws, 13, 1, "Pick Service Capacity mu (orders/hr)", kind="label")
    b.set_cell(ws, 13, 2, 50.0, kind="input", num_format="0.0")
    b.set_cell(ws, 13, 3, 56.0, kind="input", num_format="0.0")
    b.set_cell(ws, 14, 1, "Utilization rho = lambda / mu", kind="label", bold=True)
    b.set_cell(ws, 14, 2, "=B12/B13", kind="formula", num_format="0.0%")
    b.set_cell(ws, 14, 3, "=C12/C13", kind="formula", num_format="0.0%")
    b.set_cell(ws, 15, 1, "Avg Queue Wait Wq (Minutes)", kind="label", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 15, 2, "=(B14/(B13*(1-B14)))*60", kind="formula", num_format="0.00", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 15, 3, "=(C14/(C13*(1-C14)))*60", kind="formula", num_format="0.00", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 15, 4, "=(C15-B15)/B15", kind="formula", num_format="0.0%", bold=True, fill=b.ACCENT_FILL)
    b.add_bar_chart(ws, title="Excess Delay Hours by Fulfillment Stage", data_min_col=2, data_max_col=2, data_min_row=4, data_max_row=8, cat_col=1, cat_min_row=5, cat_max_row=8, anchor="F4")
    return b.finalize(out_path)


def build_prj08_xlsx(out_path: Path, p8: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    ws = b.add_sheet("ABC_XYZ_EOQ_Model", freeze_cell="C5")
    b.write_banner(ws, "PRJ-08: 200-SKU ABC-XYZ CLASSIFICATION, EOQ, SAFETY STOCK & SES FORECAST", f"Avg MAPE = {p8['avg_mape_pct']}% | Ordering Cost = INR 1,200 | Carrying Rate = 22%", 10)
    b.write_table_header(ws, 4, ["SKU ID", "ABC", "XYZ", "Matrix", "Unit Cost", "Ann Demand", "Monthly StdDev", "EOQ Units (Formula)", "Safety Stock (Formula)", "Reorder Point"])
    for idx, s in enumerate(p8["skus"], start=5):
        b.set_cell(ws, idx, 1, s["sku_id"], kind="label")
        b.set_cell(ws, idx, 2, s["abc_class"], kind="label", align="center")
        b.set_cell(ws, idx, 3, s["xyz_class"], kind="label", align="center")
        b.set_cell(ws, idx, 4, f"=B{idx}&C{idx}", kind="formula", align="center", bold=True)
        b.set_cell(ws, idx, 5, s["unit_cost_inr"], kind="input", num_format="#,##0.00")
        b.set_cell(ws, idx, 6, s["annual_demand"], kind="input", num_format="#,##0.0")
        b.set_cell(ws, idx, 7, s["std_monthly"], kind="input", num_format="0.00")
        b.set_cell(ws, idx, 8, f"=ROUND(SQRT((2*F{idx}*1200)/MAX(1,E{idx}*0.22)),1)", kind="formula", num_format="#,##0.0")
        b.set_cell(ws, idx, 9, f'=ROUND(IF(C{idx}="X",1.96,IF(C{idx}="Y",1.65,1.28))*G{idx}*SQRT(0.5),1)', kind="formula", num_format="#,##0.0")
        b.set_cell(ws, idx, 10, f"=ROUND((F{idx}/12)*0.5+I{idx},1)", kind="formula", num_format="#,##0.0", bold=True)
    return b.finalize(out_path)


def build_prj09_xlsx(out_path: Path, p9: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    ws = b.add_sheet("SEA_Market_Entry", freeze_cell="A5")
    b.write_banner(ws, "PRJ-09: SOUTHEAST ASIA FINTECH MARKET ENTRY MODEL (USD MILLIONS)", "Bottom-Up SOM <= SAM <= TAM + SUMPRODUCT Entry Mode Matrix + 3Y Cash Flows", 6)
    b.write_table_header(ws, 4, ["Market Layer", "Size (USD M)", "% of Parent", "Definition"])
    b.set_cell(ws, 5, 1, "TAM (Indonesia Digital Payments)", kind="label", bold=True)
    b.set_cell(ws, 5, 2, p9["tam_usd_m"], kind="input", num_format="#,##0.0")
    b.set_cell(ws, 5, 3, "=B5/B5", kind="formula", num_format="0.0%")
    b.set_cell(ws, 5, 4, "Total SMB + Retail Payment Pool", kind="label")
    b.set_cell(ws, 6, 1, "SAM (B2B Merchant Tier 1-2)", kind="label", bold=True)
    b.set_cell(ws, 6, 2, p9["sam_usd_m"], kind="input", num_format="#,##0.0")
    b.set_cell(ws, 6, 3, "=B6/B5", kind="formula", num_format="0.0%")
    b.set_cell(ws, 6, 4, "Formalized Digital MSME Segment", kind="label")
    b.set_cell(ws, 7, 1, "SOM (36M Obtainable Capture)", kind="label", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 7, 2, p9["som_usd_m"], kind="input", num_format="#,##0.0", fill=b.ACCENT_FILL)
    b.set_cell(ws, 7, 3, "=B7/B6", kind="formula", num_format="0.0%", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 7, 4, "Target 2-City Launch + Telco JV", kind="label", fill=b.ACCENT_FILL)

    b.write_table_header(ws, 10, ["Entry Mode Criterion", "Weight", "Organic Build", "Telco Joint Venture", "M&A Buyout"])
    for idx, (crit, wt, org, jv, ma) in enumerate(p9["criteria"], start=11):
        b.set_cell(ws, idx, 1, crit, kind="label")
        b.set_cell(ws, idx, 2, wt, kind="input", num_format="0%")
        b.set_cell(ws, idx, 3, org, kind="input", num_format="0.0")
        b.set_cell(ws, idx, 4, jv, kind="input", num_format="0.0")
        b.set_cell(ws, idx, 5, ma, kind="input", num_format="0.0")
    b.set_cell(ws, 15, 1, "Weighted Total Score (/10)", kind="label", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 15, 2, "=SUM(B11:B14)", kind="formula", num_format="0%", bold=True, fill=b.ACCENT_FILL)
    for col_i in (3, 4, 5):
        cl = get_column_letter(col_i)
        b.set_cell(ws, 15, col_i, f"=SUMPRODUCT($B$11:$B$14,{cl}11:{cl}14)", kind="formula", num_format="0.00", bold=True, fill=b.ACCENT_FILL)

    b.write_table_header(ws, 18, ["3-Year JV Cash Flows (USD M)", "Year 0", "Year 1", "Year 2", "Year 3", "IRR %"])
    b.set_cell(ws, 19, 1, "Net Free Cash Flow", kind="label", bold=True)
    for idx, cf in enumerate(p9["cash_flows_usd_m"]):
        b.set_cell(ws, 19, 2 + idx, cf, kind="input", num_format="#,##0.0")
    b.set_cell(ws, 19, 6, "=IRR(B19:E19)", kind="formula", num_format="0.0%", bold=True)
    return b.finalize(out_path)


def build_prj10_xlsx(out_path: Path, p10: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    ws = b.add_sheet("ERP_ROI_Vendor_Matrix", freeze_cell="A5")
    b.write_banner(ws, "PRJ-10: ERP TRANSFORMATION VENDOR MATRIX & 5-YEAR NPV/IRR BUSINESS CASE", "Mid-Market Manufacturing | Discount Rate WACC = 12.0% | Month-End Close: 14 -> 4 Days", 7)
    b.write_table_header(ws, 4, ["ERP Vendor", "Weighted Score (/10)", "5Y TCO (INR Lakh)", "Decision Rank"])
    for idx, v in enumerate(p10["vendors"], start=5):
        b.set_cell(ws, idx, 1, v["vendor"], kind="label", bold=(idx == 5))
        b.set_cell(ws, idx, 2, v["total_score"], kind="input", num_format="0.00")
        b.set_cell(ws, idx, 3, v["cost_lakh"], kind="input", num_format="#,##0.0")
        b.set_cell(ws, idx, 4, f"=RANK(B{idx},$B$5:$B$8)", kind="formula", num_format="0", bold=True)

    b.write_table_header(ws, 11, ["5-Year ROI Cash Flow (INR Lakh)", "Year 0", "Year 1", "Year 2", "Year 3", "Year 4", "Year 5"])
    b.set_cell(ws, 12, 1, "Net Project Cash Flow", kind="label", bold=True)
    for idx, cf in enumerate(p10["cash_flows_lakh"]):
        b.set_cell(ws, 12, 2 + idx, cf, kind="input", num_format="#,##0.0")
    b.set_cell(ws, 14, 1, "WACC Hurdle Rate", kind="label")
    b.set_cell(ws, 14, 2, 0.12, kind="input", num_format="0.0%")
    b.set_cell(ws, 15, 1, "5-Year Net Present Value (INR Lakh)", kind="label", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 15, 2, "=NPV(B14,C12:G12)+B12", kind="formula", num_format="#,##0.00", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 16, 1, "Internal Rate of Return (IRR %)", kind="label", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 16, 2, "=IRR(B12:G12)", kind="formula", num_format="0.0%", bold=True, fill=b.ACCENT_FILL)
    b.add_bar_chart(ws, title="ERP Cash Flow Recovery (INR Lakh)", data_min_col=2, data_max_col=7, data_min_row=11, data_max_row=12, cat_col=2, cat_min_row=11, cat_max_row=11, anchor="B19")
    return b.finalize(out_path)


def build_prj11_xlsx(out_path: Path, p11: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    ws = b.add_sheet("HR_Attrition_Summary", freeze_cell="A5")
    b.write_banner(ws, "PRJ-11: ENTERPRISE PEOPLE ANALYTICS & RETENTION ROI DASHBOARD", f"1,500 Employees | Overall Attrition = {p11['attrition_rate_pct']}% | Est Replacement Cost = INR {p11['replacement_cost_cr']} Cr", 6)
    b.write_table_header(ws, 4, ["Department", "Headcount", "Annual Exits", "Attrition Rate %"])
    for idx, (dept, st) in enumerate(p11["dept_stats"].items(), start=5):
        b.set_cell(ws, idx, 1, dept, kind="label", bold=True)
        b.set_cell(ws, idx, 2, st["total"], kind="input", num_format="#,##0")
        b.set_cell(ws, idx, 3, st["exits"], kind="input", num_format="#,##0")
        b.set_cell(ws, idx, 4, f"=C{idx}/B{idx}", kind="formula", num_format="0.0%", bold=True)
    b.set_cell(ws, 10, 1, "TOTAL ENTERPRISE", kind="label", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 10, 2, "=SUM(B5:B9)", kind="formula", num_format="#,##0", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 10, 3, "=SUM(C5:C9)", kind="formula", num_format="#,##0", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 10, 4, "=C10/B10", kind="formula", num_format="0.0%", bold=True, fill=b.ACCENT_FILL)

    b.write_table_header(ws, 13, ["Retention Intervention Economics", "INR Crores", "Notes"])
    b.set_cell(ws, 14, 1, "Baseline Annual Replacement Cost", kind="label")
    b.set_cell(ws, 14, 2, p11["replacement_cost_cr"], kind="input", num_format="0.00")
    b.set_cell(ws, 15, 1, "Targeted Retention Program Budget", kind="label")
    b.set_cell(ws, 15, 2, p11["retention_program_cost_cr"], kind="input", num_format="0.00")
    b.set_cell(ws, 16, 1, "Projected Savings (32% Regrettable Exit Cut)", kind="label")
    b.set_cell(ws, 16, 2, "=B14*0.32", kind="formula", num_format="0.00", bold=True)
    b.set_cell(ws, 17, 1, "Retention Program ROI Multiple (x)", kind="label", bold=True, fill=b.ACCENT_FILL)
    b.set_cell(ws, 17, 2, "=B16/B15", kind="formula", num_format="0.00", bold=True, fill=b.ACCENT_FILL)
    b.add_bar_chart(ws, title="Attrition Rate % by Department", data_min_col=4, data_max_col=4, data_min_row=4, data_max_row=9, cat_col=1, cat_min_row=5, cat_max_row=9, anchor="F4")
    return b.finalize(out_path)


def build_prj12_xlsx(out_path: Path, p12: Dict[str, Any]) -> Path:
    b = ExcelBookBuilder()
    ws = b.add_sheet("Startup_Unit_Economics", freeze_cell="A5")
    b.write_banner(ws, "PRJ-12: PRE-SEED B2B SAAS UNIT ECONOMICS & 36-MONTH COHORT MODEL", "Pre-Seed Raise: INR 1.50 Cr | SOM <= SAM <= TAM Discipline Enforced", 7)
    b.write_table_header(ws, 4, ["Unit Economic Metric", "Value", "Benchmark / Target"])
    ue_rows = [
        (5, "ARPU Monthly (INR)", p12["arpu_inr"], "input", "#,##0.00", "Validated by 60 SMB surveys"),
        (6, "Gross Margin %", 0.84, "input", "0.0%", "SaaS AI workflow software margin"),
        (7, "Monthly Logo Churn %", 0.025, "input", "0.0%", "2.5% monthly B2B SMB churn"),
        (8, "Customer Lifetime Value (LTV INR)", "=(B5*B6)/B7", "formula", "#,##0.00", "=(ARPU * Margin) / Churn"),
        (9, "Customer Acquisition Cost (CAC INR)", p12["cac_inr"], "input", "#,##0.00", "Founder-led outbound + audit GTM"),
        (10, "LTV : CAC Ratio (x)", "=B8/B9", "formula", "0.00", ">= 3.0x Healthy Venture Standard"),
        (11, "CAC Payback (Months)", "=B9/(B5*B6)", "formula", "0.00", "< 12 Months Payback"),
    ]
    for r_i, lbl, val, kind, fmt, note in ue_rows:
        b.set_cell(ws, r_i, 1, lbl, kind="label", bold=(r_i in (8, 10, 11)))
        b.set_cell(ws, r_i, 2, val, kind=kind, num_format=fmt, bold=(r_i in (8, 10, 11)))
        b.set_cell(ws, r_i, 3, note, kind="label")

    ws_m = b.add_sheet("36M_Cash_Forecast", freeze_cell="B5")
    b.write_banner(ws_m, "36-MONTH RECURRING REVENUE, BURN & CASH RUNWAY", "Formula-linked ARR, Gross Profit, Net Burn/Profit & Ending Cash", 7)
    b.write_table_header(ws_m, 4, ["Month", "Active Logos", "MRR (INR)", "ARR (INR)", "Total OpEx (INR)", "Net Burn / Profit", "Ending Cash (INR)"])
    for idx, row in enumerate(p12["monthly_model"], start=5):
        b.set_cell(ws_m, idx, 1, row["month"], kind="input", num_format="0", align="center")
        b.set_cell(ws_m, idx, 2, row["active_customers"], kind="input", num_format="0.0")
        b.set_cell(ws_m, idx, 3, f"=B{idx}*'Startup_Unit_Economics'!$B$5", kind="link", num_format="#,##0")
        b.set_cell(ws_m, idx, 4, f"=C{idx}*12", kind="formula", num_format="#,##0")
        b.set_cell(ws_m, idx, 5, row["opex_inr"], kind="input", num_format="#,##0")
        b.set_cell(ws_m, idx, 6, f"=C{idx}*'Startup_Unit_Economics'!$B$6-E{idx}", kind="formula", num_format="#,##0")
        if idx == 5:
            b.set_cell(ws_m, idx, 7, f"=15000000+F{idx}", kind="formula", num_format="#,##0", bold=True)
        else:
            b.set_cell(ws_m, idx, 7, f"=G{idx-1}+F{idx}", kind="formula", num_format="#,##0", bold=True)
    b.add_line_chart(ws_m, title="36-Month ARR & Ending Cash Trajectory", data_min_col=4, data_max_col=7, data_min_row=4, data_max_row=40, cat_col=1, cat_min_row=5, cat_max_row=40, anchor="I4")
    return b.finalize(out_path)


def build_all_12_workbooks(output_dir: Path, analytics: Dict[str, Any]) -> List[Path]:
    """Generate all 12 formula-driven Excel workbooks into their respective project directories."""
    out = Path(output_dir)
    builders = [
        (out / "01_financial_model_fmcg" / "01_FMCG_3Statement_DCF_Model.xlsx", build_prj01_xlsx, analytics["PRJ-01"]),
        (out / "02_bva_variance_fpa" / "02_SaaS_BvA_Variance_Model.xlsx", build_prj02_xlsx, analytics["PRJ-02"]),
        (out / "03_credit_risk_nbfc" / "03_Credit_Risk_Scorecard.xlsx", build_prj03_xlsx, analytics["PRJ-03"]),
        (out / "04_rfm_clv_ecommerce" / "04_RFM_CLV_Optimization.xlsx", build_prj04_xlsx, analytics["PRJ-04"]),
        (out / "05_marketing_attribution" / "05_Marketing_Attribution_Simulator.xlsx", build_prj05_xlsx, analytics["PRJ-05"]),
        (out / "06_brand_sentiment_voc" / "06_Brand_Health_Scorecard.xlsx", build_prj06_xlsx, analytics["PRJ-06"]),
        (out / "07_fulfillment_bottleneck_ops" / "07_Fulfillment_Bottleneck_Analysis.xlsx", build_prj07_xlsx, analytics["PRJ-07"]),
        (out / "08_inventory_eoq_forecast" / "08_ABC_XYZ_EOQ_Forecast.xlsx", build_prj08_xlsx, analytics["PRJ-08"]),
        (out / "09_market_entry_consulting" / "09_Market_Entry_Model.xlsx", build_prj09_xlsx, analytics["PRJ-09"]),
        (out / "10_erp_transformation_brd" / "10_ERP_ROI_Vendor_Matrix.xlsx", build_prj10_xlsx, analytics["PRJ-10"]),
        (out / "11_hr_attrition_analytics" / "11_HR_Attrition_Dashboard.xlsx", build_prj11_xlsx, analytics["PRJ-11"]),
        (out / "12_startup_pitch_deck" / "12_Startup_36M_Financial_Model.xlsx", build_prj12_xlsx, analytics["PRJ-12"]),
    ]
    return [fn(path, data) for path, fn, data in builders]
