# Check translate stats
with open(r'D:\d\sql\translate_progress.log', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    
last_line = lines[-1].strip()
print(f"Last log line: {last_line}")

# Parse rate and translated count
import re
match = re.search(r'Progress: ([0-9,]+)/([0-9,]+) \(([0-9.]+)%\) rate=(\d+\.?\d+)/s ETA=(\d+)h', last_line)
if match:
    translated = int(match.group(1).replace(',', ''))
    total = int(match.group(2).replace(',', ''))
    progress = float(match.group(3))
    rate = float(match.group(4))
    eta_hours = int(match.group(5))
    
    print(f"\n=== Translation Status ===")
    print(f"Total concepts: {total:,}")
    print(f"Translated: {translated:,}")
    print(f"Progress: {progress:.2f}%")
    print(f"Rate: {rate} terms/sec")
    print(f"ETA: {eta_hours}h ({eta_hours/24:.1f} days)")