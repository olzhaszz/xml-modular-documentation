#!/usr/bin/env python3
"""Compute update-speed improvement from baseline vs modular authoring time logs."""
import argparse, csv, statistics

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    args = ap.parse_args()

    rows = list(csv.DictReader(open(args.data, "r", encoding="utf-8")))
    b = [float(r["baseline_minutes"]) for r in rows]
    m = [float(r["modular_minutes"]) for r in rows]

    b_avg = statistics.mean(b)
    m_avg = statistics.mean(m)
    improvement = (b_avg - m_avg) / b_avg * 100.0 if b_avg else 0.0

    print(f"Changes: {len(rows)}")
    print(f"Baseline avg (min): {b_avg:.1f}")
    print(f"Modular avg (min): {m_avg:.1f}")
    print(f"Faster updates: {improvement:.0f}%")

if __name__ == "__main__":
    main()
