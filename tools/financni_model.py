"""Vytvoří docs/financni-model.xlsx: předpoklady + 24měsíční plán Techta Track se vzorci.

Použití: python tools/financni_model.py
Všechny modré buňky na listu Předpoklady jsou vstupy, zbytek se dopočítá.
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT = Path(__file__).resolve().parent.parent / "docs/financni-model.xlsx"
RED, BLACK, INPUT = "CC1A1D", "0A0A0A", "DDEBF7"
KC = '#,##0 "Kč";[Red]-#,##0 "Kč"'
thin = Side(style="thin", color="BFBFBF")

# (klíč, popis, hodnota, formát)
ASSUMPTIONS = [
    ("start_cash", "Počáteční hotovost", 500_000, KC),
    ("hw_price", "Prodejní cena jednotky (bez DPH)", 3_000, KC),
    ("hw_cost", "Kusový náklad jednotky vč. montáže", 1_300, KC),
    ("sub_price", "Předplatné za jednotku a měsíc", 220, KC),
    ("sim_cost", "SIM, data a cloud za jednotku a měsíc", 45, KC),
    ("churn", "Měsíční odchod jednotek (churn)", 0.015, "0.0%"),
    ("pilot_months", "Pilot bez tržeb (měsíce od startu prodeje)", 2, "0"),
    ("sales_start", "Měsíc prvních nasazených jednotek", 4, "0"),
    ("units_start", "Nové jednotky v 1. měsíci prodeje", 10, "0"),
    ("units_growth", "Měsíční přírůstek nových jednotek", 4, "0"),
    ("fixed_base", "Fixní náklady měsíčně (účetní, software, cestovné…)", 15_000, KC),
    ("salaries_from", "Mzdy zakladatelů od měsíce", 13, "0"),
    ("salaries", "Mzdy celkem měsíčně (vč. odvodů)", 160_000, KC),
    ("cert_month", "Měsíc plné certifikace RED/EMC", 6, "0"),
    ("cert_cost", "Cena plné certifikace", 250_000, KC),
    ("proto_cost_month", "Vývoj omítačky měsíčně (od měsíce 4)", 20_000, KC),
    ("grant_month", "Měsíc příjmu dotace / investice", 10, "0"),
    ("grant", "Výše dotace / investice", 0, KC),
]


def main() -> None:
    wb = Workbook()
    a = wb.active
    a.title = "Předpoklady"
    a["A1"] = "Techta — předpoklady finančního modelu"
    a["A1"].font = Font(bold=True, size=14, color=RED)
    a["A2"] = "Modré buňky jsou vstupy. Hodnoty jsou odhady k ověření (viz docs/05 a docs/07)."
    a["A2"].font = Font(italic=True, color="666666")
    ref = {}
    for i, (key, label, val, fmt) in enumerate(ASSUMPTIONS, start=4):
        a.cell(i, 1, label)
        c = a.cell(i, 2, val)
        c.number_format = fmt
        c.fill = PatternFill("solid", fgColor=INPUT)
        c.border = Border(top=thin, bottom=thin, left=thin, right=thin)
        ref[key] = f"Předpoklady!$B${i}"
    a.column_dimensions["A"].width = 52
    a.column_dimensions["B"].width = 16

    p = wb.create_sheet("Plán 24 měsíců")
    rows = [
        ("Měsíc", None, "0"),
        ("Nové jednotky", "=IF(B1<{sales_start},0,{units_start}+{units_growth}*(B1-{sales_start}))", "0"),
        ("Odchozí jednotky", "=ROUND(prev4*{churn},0)", "0"),
        ("Aktivní jednotky", "=prev4+B2-B3", "0"),
        ("Platící jednotky", "=IF(B1<{sales_start}+{pilot_months},0,B4)", "0"),
        (None, None, None),
        ("Tržby hardware", "=IF(B1<{sales_start}+{pilot_months},0,B2*{hw_price})", KC),
        ("Tržby předplatné (MRR)", "=B5*{sub_price}", KC),
        ("Tržby celkem", "=B7+B8", KC),
        (None, None, None),
        ("Náklad hardware", "=B2*{hw_cost}", KC),
        ("SIM, data, cloud", "=B4*{sim_cost}", KC),
        ("Fixní náklady", "={fixed_base}", KC),
        ("Mzdy", "=IF(B1>={salaries_from},{salaries},0)", KC),
        ("Certifikace", "=IF(B1={cert_month},{cert_cost},0)", KC),
        ("Vývoj omítačky", "=IF(B1>=4,{proto_cost_month},0)", KC),
        ("Náklady celkem", "=SUM(B11:B16)", KC),
        (None, None, None),
        ("Dotace / investice", "=IF(B1={grant_month},{grant},0)", KC),
        ("Cash flow za měsíc", "=B9-B17+B19", KC),
        ("Hotovost na konci měsíce", "=prev21+B20", KC),
    ]
    for r, (label, formula, fmt) in enumerate(rows, start=1):
        if label is None:
            continue
        p.cell(r, 1, label).font = Font(bold=label in ("Tržby celkem", "Náklady celkem", "Hotovost na konci měsíce", "Měsíc"))
        for m in range(1, 25):
            col = get_column_letter(m + 1)
            prevcol = get_column_letter(m)
            if r == 1:
                val = m
            else:
                f = formula.format(**ref).replace("B", col) if formula else None
                # Opravit odkazy na list Předpoklady, které obsahují $B$
                f = f.replace(f"$" + col + "$", "$B$")
                if m == 1:
                    f = f.replace("prev4", "0").replace("prev21", ref["start_cash"])
                else:
                    f = f.replace("prev4", f"{prevcol}4").replace("prev21", f"{prevcol}21")
                val = f
            c = p.cell(r, m + 1, val)
            c.number_format = fmt
            if r == 1:
                c.font = Font(bold=True, color="FFFFFF")
                c.fill = PatternFill("solid", fgColor=BLACK)
                c.alignment = Alignment(horizontal="center")
    p.cell(1, 1).font = Font(bold=True, color="FFFFFF")
    p.cell(1, 1).fill = PatternFill("solid", fgColor=BLACK)
    p.column_dimensions["A"].width = 28
    for m in range(2, 26):
        p.column_dimensions[get_column_letter(m)].width = 13
    p.freeze_panes = "B2"
    p.conditional_formatting.add("B21:Y21", CellIsRule(operator="lessThan", formula=["0"],
                                 fill=PatternFill("solid", fgColor="F8CBAD")))

    s = wb.create_sheet("Souhrn")
    summary = [
        ("Aktivní jednotky na konci 12. měsíce", "='Plán 24 měsíců'!M4", "0"),
        ("Aktivní jednotky na konci 24. měsíce", "='Plán 24 měsíců'!Y4", "0"),
        ("MRR v 12. měsíci", "='Plán 24 měsíců'!M8", KC),
        ("MRR ve 24. měsíci", "='Plán 24 měsíců'!Y8", KC),
        ("Nejnižší stav hotovosti", "=MIN('Plán 24 měsíců'!B21:Y21)", KC),
        ("První měsíc se zápornou hotovostí (0 = nikdy)",
         "=IFERROR(MATCH(TRUE,INDEX('Plán 24 měsíců'!B21:Y21<0,0),0),0)", "0"),
        ("Tržby za prvních 12 měsíců", "=SUM('Plán 24 měsíců'!B9:M9)", KC),
        ("Tržby za měsíce 13–24", "=SUM('Plán 24 měsíců'!N9:Y9)", KC),
    ]
    s["A1"] = "Souhrn"
    s["A1"].font = Font(bold=True, size=14, color=RED)
    for i, (label, f, fmt) in enumerate(summary, start=3):
        s.cell(i, 1, label)
        c = s.cell(i, 2, f)
        c.number_format = fmt
        c.font = Font(bold=True)
    s.column_dimensions["A"].width = 50
    s.column_dimensions["B"].width = 18
    wb.move_sheet("Souhrn", offset=-2)
    wb.save(OUT)
    print("Uloženo:", OUT)


if __name__ == "__main__":
    main()
