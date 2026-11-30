#!/usr/bin/env bash
# Safe read-only L3 triage check (does not modify services or logs)

LOG_FILE="${1:-logs/tx_batch_sample.log}"

echo "=== Disk Usage (Top Mounts) ==="
df -h / /home 2>/dev/null || df -h

echo ""
echo "=== Log Error & Warning Summary ($LOG_FILE) ==="
if [ -f "$LOG_FILE" ]; then
  grep -E "WARN|ERROR" "$LOG_FILE" || echo "No WARN/ERROR lines found."
  echo -n "Total ERROR count: "
  grep -c "ERROR" "$LOG_FILE" || true
else
  echo "Log file not found: $LOG_FILE"
fi
