#!/usr/bin/env python3
"""Render a simple bar chart PNG for embedding in xlsx (exceljs has no native charts)."""
from __future__ import annotations

import argparse
import json
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--ylabel", default="")
    ap.add_argument("--data", required=True, help='JSON {"labels":[...],"values":[...]}')
    args = ap.parse_args()
    payload = json.loads(args.data)
    labels = payload["labels"]
    values = [float(v) for v in payload["values"]]
    fig, ax = plt.subplots(figsize=(7.2, 3.6), dpi=120)
    ax.bar(range(len(values)), values, color="#2F5496")
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=30, ha="right", fontsize=8)
    ax.set_title(args.title, fontsize=11)
    if args.ylabel:
        ax.set_ylabel(args.ylabel)
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(args.out)
    plt.close(fig)
    print(args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
