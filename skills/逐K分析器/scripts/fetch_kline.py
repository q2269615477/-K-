"""
Helper: fetch and prepare K-line data for bar-by-bar analysis.

Usage: python fetch_kline.py <code> [--period day|week] [--limit 60] [--fq qfq]

Outputs JSON to stdout with OHLCV data in chronological order.
"""
import json, subprocess, sys

def fetch_kline(code, period="day", limit=60, fq="qfq"):
    cmd = ["npx", "-y", "westock-data-clawhub@1.0.4", "kline",
           code, "--period", period, "--limit", str(limit), "--fq", fq]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    return result.stdout

def parse_markdown_table(output):
    lines = output.strip().split("\n")
    data = []
    for line in lines:
        if line.startswith("|") and "date" not in line and "---" not in line:
            parts = [p.strip() for p in line.split("|") if p.strip()]
            if len(parts) >= 7:
                data.append({
                    "date": parts[0], "open": float(parts[1]),
                    "close": float(parts[2]), "high": float(parts[3]),
                    "low": float(parts[4]), "volume": int(parts[5])
                })
    return list(reversed(data))  # chronological order

if __name__ == "__main__":
    code = sys.argv[1] if len(sys.argv) > 1 else "sh000688"
    period = "day"
    limit = 60
    fq = "qfq"
    for i, arg in enumerate(sys.argv):
        if arg == "--period" and i+1 < len(sys.argv): period = sys.argv[i+1]
        if arg == "--limit" and i+1 < len(sys.argv): limit = int(sys.argv[i+1])
        if arg == "--fq" and i+1 < len(sys.argv): fq = sys.argv[i+1]
    
    raw = fetch_kline(code, period, limit, fq)
    data = parse_markdown_table(raw)
    print(json.dumps(data, ensure_ascii=False, indent=2))
