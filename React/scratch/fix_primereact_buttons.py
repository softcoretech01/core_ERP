import os
import re

src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src"

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    original = content

    # Replace <Button ... className="btn ... btn-icon"...> with <button type="button" ...
    def replacer(match):
        attrs = match.group(1)
        inner = match.group(2)
        # remove type= if it exists so we don't duplicate
        attrs = re.sub(r'\btype=["\'][^"\']*["\']', '', attrs)
        return f'<button type="button"{attrs}>{inner}</button>'

    pat = re.compile(
        r'<Button([^>]*?className=["\'][^"\']*?\bbtn-icon\b[^"\']*?["\'][^>]*?)>(.*?)</Button>',
        re.DOTALL
    )
    content = pat.sub(replacer, content)

    # Also handle self-closing just in case (rare for buttons but possible)
    pat_self = re.compile(
        r'<Button([^>]*?className=["\'][^"\']*?\bbtn-icon\b[^"\']*?["\'][^>]*?)/>',
        re.DOTALL
    )
    def replacer_self(match):
        attrs = match.group(1)
        attrs = re.sub(r'\btype=["\'][^"\']*["\']', '', attrs)
        return f'<button type="button"{attrs}></button>'
    
    content = pat_self.sub(replacer_self, content)

    # And StrapButton
    pat_strap = re.compile(
        r'<StrapButton([^>]*?className=["\'][^"\']*?\bbtn-icon\b[^"\']*?["\'][^>]*?)>(.*?)</StrapButton>',
        re.DOTALL
    )
    content = pat_strap.sub(replacer, content)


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
