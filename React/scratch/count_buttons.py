import os
import re

src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src"

patterns = {
    'Search': re.compile(r'<button[^>]*>.*?bx-search-alt.*?Search.*?</button>', re.IGNORECASE | re.DOTALL),
    'Clear': re.compile(r'<Button[^>]*>.*?mdi-filter-off.*?Clear.*?</Button>', re.IGNORECASE | re.DOTALL),
    'New': re.compile(r'<button[^>]*>.*?bx-plus.*?New.*?</button>', re.IGNORECASE | re.DOTALL),
    'Cancel': re.compile(r'<button[^>]*>.*?bx-window-close.*?Cancel.*?</button>', re.IGNORECASE | re.DOTALL),
    'Save': re.compile(r'<button[^>]*>.*?bx-comment-check.*?Save.*?</button>', re.IGNORECASE | re.DOTALL)
}

# Just a general search for any button text to get a feel
general_pattern = re.compile(r'<(button|Button)[^>]*>(.*?)</\1>', re.IGNORECASE | re.DOTALL)

def main():
    count = 0
    files_to_modify = set()
    for root, dirs, files in os.walk(src_dir):
        for file in files:
            if file.endswith(('.js', '.jsx')):
                path = os.path.join(root, file)
                with open(path, 'r', encoding='utf-8') as f:
                    try:
                        content = f.read()
                        matches = general_pattern.findall(content)
                        for match in matches:
                            tag, inner = match
                            inner_clean = re.sub(r'<[^>]+>', '', inner).strip()
                            if inner_clean in ['Search', 'Clear', 'Export', 'New', 'Edit', 'Delete', 'Print', 'Copy', 'Cancel', 'Save', 'Update']:
                                count += 1
                                files_to_modify.add(path)
                    except Exception as e:
                        pass
    print(f"Found {count} exact button matches across {len(files_to_modify)} files.")

if __name__ == "__main__":
    main()
