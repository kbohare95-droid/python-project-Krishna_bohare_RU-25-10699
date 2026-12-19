"""
Name: Krishna Bohare
Roll Number: RU-25-10699
Unit: Unit 4 - File Handling & Introduction to NumPy
Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)
"""

import csv
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "records.csv")
JSON_FILE = os.path.join(BASE_DIR, "cleaned_records.json")
XML_FILE = os.path.join(BASE_DIR, "cleaned_records.xml")
HTML_FILE = os.path.join(BASE_DIR, "report_table.html")

SCORE_THRESHOLD = 75.0

SAMPLE_ROWS = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["S01", "Krishna Bohare", "Cybersecurity", "92.5", "Pass"],
    ["S02", "Aarav Sharma", "CSE", "84.0", "Pass"],
    ["S03", "Meenakshi Das", "CSE", "89.5", "Pass"],
    ["S04", "Anushka Saraf", "Data Science", "78.0", "Pass"],
    ["S05", "Rohan Verma", "Cybersecurity", "68.5", "Pass"],
    ["S06", "Princy Kurrey", "AI & ML", "91.0", "Pass"],
    ["S07", "V Miloni", "Data Science", "86.0", "Pass"],
    ["S08", "Kabir Nair", "CSE", "71.5", "Pass"],
    ["S09", "Diya Gupta", "AI & ML", "79.5", "Pass"],
    ["S10", "Aditya Rao", "Cybersecurity", "88.0", "Pass"],
    ["S11", "Tanvi Mehta", "Data Science", "62.0", "Pass"],
    ["S12", "Siddharth Jain", "AI & ML", "94.0", "Pass"],
]


def create_sample_csv() -> None:
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(SAMPLE_ROWS)


def run_etl_pipeline() -> None:
    records = []
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append({
                "ID": row["ID"].strip(),
                "Name": row["Name"].strip(),
                "Branch": row["Branch"].strip(),
                "Score": float(row["Score"]),
                "Status": row["Status"].strip(),
            })

    scores = [r["Score"] for r in records]
    branch_groups = defaultdict(list)
    for r in records:
        branch_groups[r["Branch"]].append(r["Score"])

    group_summary = {
        branch: {
            "count": len(vals),
            "mean": round(sum(vals) / len(vals), 2),
            "min": min(vals),
            "max": max(vals),
        }
        for branch, vals in sorted(branch_groups.items())
    }

    filtered_records = [r for r in records if r["Score"] >= SCORE_THRESHOLD]

    summary = {
        "total_records": len(records),
        "threshold": SCORE_THRESHOLD,
        "qualifying_records": len(filtered_records),
        "overall_mean": round(sum(scores) / len(scores), 2),
        "overall_min": min(scores),
        "overall_max": max(scores),
        "by_branch": group_summary,
    }

    # 1. Export JSON
    json_payload = {"summary": summary, "filtered_records": filtered_records}
    with open(JSON_FILE, "w", encoding="utf-8") as jf:
        json.dump(json_payload, jf, indent=4)

    # 2. Export XML
    root = ET.Element("StudentReport", threshold=str(SCORE_THRESHOLD))
    summary_el = ET.SubElement(root, "Summary")
    ET.SubElement(summary_el, "TotalRecords").text = str(summary["total_records"])
    ET.SubElement(summary_el, "QualifyingRecords").text = str(summary["qualifying_records"])
    ET.SubElement(summary_el, "OverallMean").text = str(summary["overall_mean"])
    ET.SubElement(summary_el, "OverallMin").text = str(summary["overall_min"])
    ET.SubElement(summary_el, "OverallMax").text = str(summary["overall_max"])

    records_el = ET.SubElement(root, "FilteredRecords")
    for rec in filtered_records:
        rec_el = ET.SubElement(records_el, "Student", id=rec["ID"])
        ET.SubElement(rec_el, "Name").text = rec["Name"]
        ET.SubElement(rec_el, "Branch").text = rec["Branch"]
        ET.SubElement(rec_el, "Score").text = str(rec["Score"])
        ET.SubElement(rec_el, "Status").text = rec["Status"]

    ET.indent(root, space="  ")
    ET.ElementTree(root).write(XML_FILE, encoding="utf-8", xml_declaration=True)

    # 3. Export Styled HTML Table Report
    rows_html = "\n".join(
        f"      <tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
        f"<td class='num'>{r['Score']:.1f}</td><td><span class='badge'>{r['Status']}</span></td></tr>"
        for r in filtered_records
    )
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Structured Data ETL Report (Score >= {SCORE_THRESHOLD})</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 32px; background: #f7f9fc; color: #1f2937; }}
    h1 {{ color: #1d4ed8; margin-bottom: 6px; }}
    p.meta {{ color: #4b5563; margin-top: 0; }}
    table {{ border-collapse: collapse; width: 100%; max-width: 820px; background: #fff; box-shadow: 0 2px 8px rgba(0,0,0,0.06); }}
    th, td {{ padding: 10px 14px; border-bottom: 1px solid #e5e7eb; text-align: left; }}
    th {{ background: #1d4ed8; color: #fff; }}
    tr:nth-child(even) {{ background: #f3f6fb; }}
    td.num {{ text-align: right; font-weight: bold; }}
    .badge {{ background: #dcfce7; color: #166534; padding: 3px 8px; border-radius: 12px; font-size: 12px; }}
  </style>
</head>
<body>
  <h1>Filtered Student Performance Report</h1>
  <p class="meta">Threshold: Score &ge; {SCORE_THRESHOLD} | Qualifying: {len(filtered_records)} / {len(records)} | Overall Mean: {summary['overall_mean']}</p>
  <table>
    <thead>
      <tr><th>ID</th><th>Name</th><th>Branch</th><th style="text-align:right">Score</th><th>Status</th></tr>
    </thead>
    <tbody>
{rows_html}
    </tbody>
  </table>
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as hf:
        hf.write(html_content)

    print("=" * 60)
    print("        UNIT 4.2: STRUCTURED DATA ETL PIPELINE")
    print("=" * 60)
    print(f"Total Records Loaded     : {summary['total_records']}")
    print(f"Overall Mean / Min / Max : {summary['overall_mean']} / {summary['overall_min']} / {summary['overall_max']}")
    print(f"Filtered (Score >= {SCORE_THRESHOLD}) : {summary['qualifying_records']} records")
    print("\nBranch-Wise Summary:")
    for branch, stats in group_summary.items():
        print(f"  {branch:<15} | Count: {stats['count']} | Mean: {stats['mean']} | Min: {stats['min']} | Max: {stats['max']}")
    print("\nExported files:")
    print(f"  - {CSV_FILE}")
    print(f"  - {JSON_FILE}")
    print(f"  - {XML_FILE}")
    print(f"  - {HTML_FILE}")


def main() -> None:
    create_sample_csv()
    run_etl_pipeline()


if __name__ == "__main__":
    main()
