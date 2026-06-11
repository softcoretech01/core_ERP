import os
import re

src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src"

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    original = content

    def clean_cls(cls):
        cls = re.sub(r'\b(me|ms|mr|ml|mb|mt|mx|my)-\d\b', '', cls)
        cls = re.sub(r'\bfont-size-\d+\b', '', cls)
        cls = re.sub(r'\balign-middle\b|\blabel-icon\b', '', cls)
        cls = re.sub(r'\s{2,}', ' ', cls).strip()
        return cls

    def replacer(match):
        tag      = match.group(1)
        end_tag  = match.group(1)  # same tag name
        attrs    = match.group(2)
        icon_cls = match.group(3)
        text     = match.group(4).strip()

        if not text or text.startswith('{') or '<' in text or len(text) > 60:
            return match.group(0)

        icon_cls_clean = clean_cls(icon_cls)

        if 'title=' not in attrs:
            attrs = attrs.rstrip() + f' title="{text}"'
        if 'btn-icon' not in attrs:
            new_attrs = re.sub(
                r'className=(["\'])(.*?)(["\'])',
                lambda m: f'className={m.group(1)}{m.group(2)} btn-icon{m.group(3)}',
                attrs, count=1
            )
            if 'btn-icon' not in new_attrs:
                new_attrs = attrs + ' className="btn-icon"'
            attrs = new_attrs

        return (f'<{tag}{attrs}>\n'
                f'                    <i className="{icon_cls_clean}"></i>\n'
                f'                  </{tag}>')

    # Match buttons containing optional {" "} whitespace JSX around icon + plain text
    pat = re.compile(
        r'<(button|Button|StrapButton)((?:[^>]|\n)*?)>'
        r'(?:\s*\{["\']["\s]*["\']\})*\s*'
        r'<i\s+className="([^"]+)"\s*/?>\s*(?:</i>)?'
        r'(?:\s*\{["\']["\s]*["\']\})*\s*'
        r'([A-Za-z][A-Za-z0-9 /&\-\(\)\.]{0,59}?)\s*'
        r'</(?:button|Button|StrapButton)>',
        re.DOTALL
    )
    content = pat.sub(replacer, content)

    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def main():
    modified = 0
    for root, dirs, files in os.walk(src_dir):
        if 'node_modules' in root:
            continue
        for file in files:
            if file.endswith(('.js', '.jsx')):
                fp = os.path.join(root, file)
                try:
                    if process_file(fp):
                        modified += 1
                        print(f"Modified: {fp}")
                except Exception as e:
                    print(f"Error: {fp}: {e}")
    print(f"\nTotal files modified: {modified}")

if __name__ == "__main__":
    main()
