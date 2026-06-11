import os
import re

src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src"

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    original = content

    # Regex to remove "outlined" attribute from standard html <button ...> tags
    def replacer(match):
        button_tag = match.group(0)
        # Remove standalone `outlined` or `outlined={true}` or `outlined="true"`
        cleaned_tag = re.sub(r'\boutlined(?:=\{?[^}]*\}?|="[^"]*")?\s*', '', button_tag)
        return cleaned_tag

    pat = re.compile(r'<button\b[^>]*>', re.IGNORECASE)
    content = pat.sub(replacer, content)

    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def main():
    modified = 0
    for root, dirs, files in os.walk(src_dir):
        if 'node_modules' in root: continue
        for file in files:
            if file.endswith(('.js', '.jsx')):
                fp = os.path.join(root, file)
                try:
                    if process_file(fp):
                        modified += 1
                        print(f"Modified: {fp}")
                except Exception as e:
                    print(f"Error: {fp}: {e}")
    print(f"\nTotal: {modified}")

if __name__ == "__main__":
    main()
