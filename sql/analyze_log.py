import re
with open(r'D:\d\sql\translate_progress.log', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    last_lines = lines[-20:]
    total = 0
    for line in last_lines:
        if 'Pending:' in line and 'concepts to translate' in line:
            match = re.search(r'Pending: ([0-9,]+) concepts', line)
            if match:
                pending = int(match.group(1).replace(',', ''))
                total = 5710355  # known total from working memory
                translated = total - pending
                break
print(f'Pending: {pending:,}')
print(f'Translated: {translated:,}')
print(f'Total: {total:,}')
print(f'Progress: {translated * 100 / total:.2f}%')