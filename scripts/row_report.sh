#!/usr/bin/env bash
set -euo pipefail

DATA_DIR="/mnt/d/aws-de-journey/week02/data"
REPORT="$HOME/row_report.log"

if [ ! -d "$DATA_DIR" ]; then
    echo "$(date '+%F %T') ERROR data folder not found: $DATA_DIR" >> "$REPORT"
    exit 1
fi

echo "$(date '+%F %T') Row counts:" >> "$REPORT"
for f in "$DATA_DIR"/*.csv; do
    echo "  $(basename "$f"): $(($(wc -l < "$f") - 1)) rows" >> "$REPORT"
done