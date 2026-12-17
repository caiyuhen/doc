from datetime import datetime, timezone
import os

log_path = r'D:\d\sql\translate_progress.log'
if os.path.exists(log_path):
    with open(log_path, 'r') as f:
        lines = f.readlines()
        if lines:
            last_line = lines[-1].strip()
            # Extract timestamp like [2026-09-16 04:37:40]
            if '[' in last_line and ']' in last_line:
                ts = last_line.split(']')[0].strip('[')
                try:
                    last_time = datetime.strptime(ts, '%Y-%m-%d %H:%M:%S').replace(tzinfo=timezone.utc)
                    now = datetime.now(timezone.utc)
                    diff = (now - last_time).total_seconds() / 60
                    print(f"Last log: {ts}")
                    print(f"Diff: {diff:.1f} minutes")
                except Exception as e:
                    print(f"Could not parse timestamp: {e}")