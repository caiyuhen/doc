task_id = 0
process_list = []

try:
    import subprocess
    result = subprocess.run(
        ['tasklist', '/FI', 'IMAGENAME eq python.exe', '/VO'],
        capture_output=True, text=True, timeout=10
    )
    lines = result.stdout.split('\n')
    for line in lines[2:]:  # Skip header
        line = line.strip()
        if line and 'translate_concepts' in line:
            process_list.append(line)
except Exception as e:
    task_id = -1
    process_list = [f"Error: {e}"]

print('\n'.join(process_list))