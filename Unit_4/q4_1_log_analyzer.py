"""
Name: Krishna Bohare
Roll Number: RU-25-10699
Unit: Unit 4 - File Handling & Introduction to NumPy
Question Number: 4.1 - Multi-File Log Analyzer & Report Generator
"""

import os
import re
from collections import Counter
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "server.log")
REPORT_FILE = os.path.join(BASE_DIR, "report.txt")
AUDIT_FILE = os.path.join(BASE_DIR, "audit.txt")

SAMPLE_LOGS = [
    "2026-12-19 08:00:12 INFO Server initialized on port 8080",
    "2026-12-19 08:02:45 INFO Database connection pool ready",
    "2026-12-19 08:05:10 INFO User login succeeded for user admin",
    "2026-12-19 08:07:33 WARNING High memory usage detected on server node",
    "2026-12-19 08:09:01 INFO Backup job started for database cluster",
    "2026-12-19 08:11:20 ERROR Database query timeout on orders table",
    "2026-12-19 08:12:04 WARNING Retry attempt 1 for database query",
    "2026-12-19 08:12:19 INFO Database query succeeded on retry",
    "2026-12-19 08:15:40 INFO Cache refresh completed for product catalog",
    "2026-12-19 08:18:55 WARNING Disk usage crossed 80 percent on server",
    "2026-12-19 08:21:14 ERROR Failed authentication attempt for user guest",
    "2026-12-19 08:23:02 INFO User login succeeded for user krishna",
    "2026-12-19 08:26:49 INFO Scheduled health check passed on server",
    "2026-12-19 08:29:11 WARNING Slow API response detected on checkout",
    "2026-12-19 08:31:37 ERROR Connection reset by peer during payment request",
    "2026-12-19 08:34:05 INFO Payment gateway reconnected successfully",
    "2026-12-19 08:37:22 INFO Session cleanup removed expired tokens",
    "2026-12-19 08:40:18 WARNING Elevated CPU load observed on server node",
    "2026-12-19 08:43:50 ERROR Unhandled exception in report export worker",
    "2026-12-19 08:45:00 INFO Worker restarted automatically by supervisor",
    "2026-12-19 08:48:12 INFO Backup job completed without warnings",
    "2026-12-19 08:51:30 WARNING SSL certificate renewal due in 14 days",
    "2026-12-19 08:55:44 INFO Server metrics exported to monitoring dashboard",
]


def create_sample_log() -> None:
    """Create server.log with 23 structured log entries using write mode ('w')."""
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        for line in SAMPLE_LOGS:
            f.write(line + "\n")


def analyze_log_and_generate_reports() -> None:
    """Parse server.log ('r'), write report.txt ('w'), and append audit.txt ('a')."""
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        content = f.read()
        lines = content.splitlines()

    total_lines = len(lines)
    total_chars = len(content)
    all_words = re.findall(r"[A-Za-z]+", content.lower())
    total_words = len(content.split())

    severity_counts = Counter({"INFO": 0, "WARNING": 0, "ERROR": 0})
    message_words = []
    for line in lines:
        parts = line.split(maxsplit=3)
        if len(parts) >= 4:
            level = parts[2].upper()
            if level in severity_counts:
                severity_counts[level] += 1
            msg_tokens = re.findall(r"[a-z]{3,}", parts[3].lower())
            message_words.extend(msg_tokens)

    stop_words = {"for", "the", "and", "with", "from"}
    filtered_words = [w for w in message_words if w not in stop_words]
    top_5_words = Counter(filtered_words).most_common(5)

    report_lines = [
        "=" * 58,
        "              SERVER LOG ANALYSIS REPORT",
        "=" * 58,
        f"Source File     : {os.path.basename(LOG_FILE)}",
        f"Generated At    : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "-" * 58,
        f"Total Lines     : {total_lines}",
        f"Total Words     : {total_words} (alphabetic tokens: {len(all_words)})",
        f"Total Characters: {total_chars}",
        "-" * 58,
        "Severity Breakdown:",
        f"  INFO    : {severity_counts['INFO']}",
        f"  WARNING : {severity_counts['WARNING']}",
        f"  ERROR   : {severity_counts['ERROR']}",
        "-" * 58,
        "Top 5 Most Frequent Message Words:",
    ]
    for rank, (word, count) in enumerate(top_5_words, start=1):
        report_lines.append(f"  {rank}. {word:<15} -> {count} occurrence(s)")
    report_lines.append("=" * 58)

    report_text = "\n".join(report_lines) + "\n"
    with open(REPORT_FILE, "w", encoding="utf-8") as rf:
        rf.write(report_text)

    with open(AUDIT_FILE, "a", encoding="utf-8") as af:
        af.write(
            f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "
            f"Analyzed {os.path.basename(LOG_FILE)} ({total_lines} lines) -> wrote {os.path.basename(REPORT_FILE)}\n"
        )

    print(report_text)
    print(f"Files written: {LOG_FILE}, {REPORT_FILE}, {AUDIT_FILE}")


def main() -> None:
    create_sample_log()
    analyze_log_and_generate_reports()


if __name__ == "__main__":
    main()
