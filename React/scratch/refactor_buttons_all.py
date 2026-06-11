import os
import re

src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src"

def clean_icon_classes(icon_classes):
    cleaned = re.sub(r'\b(me|ms|mr|ml|mb|mt|mx|my)-\d\b', '', icon_classes)
    cleaned = re.sub(r'\s{2,}', ' ', cleaned).strip()
    return cleaned

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content

    # ----------------------------------------------------------------
    # Pattern 1: <button ...> <i className="..."></i> Some Text </button>
    # Icon BEFORE text — any plain text (not JSX expression)
    # ----------------------------------------------------------------
    def replacer_icon_then_text(match):
        start       = match.group(1)
        attributes  = match.group(2)
        icon_classes = match.group(3)
        text        = match.group(4).strip()
        rest        = match.group(5)
        end_tag     = match.group(6)

        # Skip if text is empty or is a JSX expression (starts with {)
        if not text or text.startswith('{'):
            return match.group(0)

        title_val = text
        icon_classes_clean = clean_icon_classes(icon_classes)
        new_icon = f'<i className="{icon_classes_clean}"></i>'

        if 'title=' not in attributes:
            attributes += f' title="{title_val}"'

        if 'btn-icon' not in attributes:
            if 'className=' in attributes:
                attributes = re.sub(r'className=(["\'])(.*?)\1', r'className=\1\2 btn-icon\1', attributes, count=1)
                if 'btn-icon' not in attributes:
                    attributes += ' className="btn-icon"'
            else:
                attributes += ' className="btn-icon"'

        return f'{start}{attributes}>{new_icon}{rest}{end_tag}'

    # Match single-line: <button attrs> <i className="..."></i> TEXT </button>
    # TEXT = any word characters / spaces that are NOT a JSX expression
    pattern1 = re.compile(
        r'(<button\b)((?:[^>]|\n)*?)>\s*'
        r'<i\s+className="([^"]+)"\s*></i>\s*'
        r'([A-Za-z][A-Za-z0-9 /&\-\(\)\.]*?)\s*'
        r'()\s*(</button>)',
        re.IGNORECASE
    )
    content = pattern1.sub(replacer_icon_then_text, content)

    # ----------------------------------------------------------------
    # Pattern 2: <button ...> TEXT <i className="..."></i> </button>
    # Text BEFORE icon
    # ----------------------------------------------------------------
    def replacer_text_then_icon(match):
        start        = match.group(1)
        attributes   = match.group(2)
        text         = match.group(3).strip()
        icon_classes = match.group(4)
        rest         = match.group(5)
        end_tag      = match.group(6)

        if not text or text.startswith('{'):
            return match.group(0)

        title_val = text
        icon_classes_clean = clean_icon_classes(icon_classes)
        new_icon = f'<i className="{icon_classes_clean}"></i>'

        if 'title=' not in attributes:
            attributes += f' title="{title_val}"'

        if 'btn-icon' not in attributes:
            if 'className=' in attributes:
                attributes = re.sub(r'className=(["\'])(.*?)\1', r'className=\1\2 btn-icon\1', attributes, count=1)
                if 'btn-icon' not in attributes:
                    attributes += ' className="btn-icon"'
            else:
                attributes += ' className="btn-icon"'

        return f'{start}{attributes}>{new_icon}{rest}{end_tag}'

    pattern2 = re.compile(
        r'(<button\b)((?:[^>]|\n)*?)>\s*'
        r'([A-Za-z][A-Za-z0-9 /&\-\(\)\.]*?)\s*'
        r'<i\s+className="([^"]+)"\s*></i>\s*'
        r'()\s*(</button>)',
        re.IGNORECASE
    )
    content = pattern2.sub(replacer_text_then_icon, content)

    # ----------------------------------------------------------------
    # Pattern 3: Buttons that already have btn-icon but somehow still
    # have a stray text node after the icon — clean those up too.
    # ----------------------------------------------------------------
    def replacer_cleanup_stray(match):
        start        = match.group(1)
        attributes   = match.group(2)
        icon_classes = match.group(3)
        text         = match.group(4).strip()
        end_tag      = match.group(5)

        if not text or text.startswith('{'):
            return match.group(0)

        icon_classes_clean = clean_icon_classes(icon_classes)
        new_icon = f'<i className="{icon_classes_clean}"></i>'

        if 'title=' not in attributes:
            attributes = attributes.rstrip() + f' title="{text}"'

        return f'{start}{attributes}>{new_icon}{end_tag}'

    pattern3 = re.compile(
        r'(<button\b)((?:[^>]|\n)*?btn-icon(?:[^>]|\n)*?)>\s*'
        r'<i\s+className="([^"]+)"\s*></i>\s*'
        r'([A-Za-z][A-Za-z0-9 /&\-\(\)\.]*?)\s*'
        r'(</button>)',
        re.IGNORECASE
    )
    content = pattern3.sub(replacer_cleanup_stray, content)

    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def main():
    modified_count = 0
    for root, dirs, files in os.walk(src_dir):
        if 'node_modules' in root:
            continue
        for file in files:
            if file.endswith(('.js', '.jsx')):
                filepath = os.path.join(root, file)
                try:
                    if process_file(filepath):
                        modified_count += 1
                        print(f"Modified: {filepath}")
                except Exception as e:
                    print(f"Error: {filepath}: {e}")

    print(f"\nTotal files modified: {modified_count}")

if __name__ == "__main__":
    main()
