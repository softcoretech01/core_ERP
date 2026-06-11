import os
import re

src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src"

def clean_icon_classes(icon_classes):
    cleaned = re.sub(r'\b(me|ms|mr|ml|mb|mt|mx|my)-\d\b', '', icon_classes)
    cleaned = re.sub(r'\bfont-size-\d+\b', '', cleaned)
    cleaned = re.sub(r'\balign-middle\b', '', cleaned)
    cleaned = re.sub(r'\blabel-icon\b', '', cleaned)
    cleaned = re.sub(r'\s{2,}', ' ', cleaned).strip()
    return cleaned

def build_replacement(tag_name, attributes, icon_classes, text):
    text = text.strip()
    if not text:
        return None

    icon_classes_clean = clean_icon_classes(icon_classes)
    new_icon = f'<i className="{icon_classes_clean}"></i>'

    # Add title
    if 'title=' not in attributes:
        attributes = attributes.rstrip() + f' title="{text}"'

    # Add btn-icon class
    if 'btn-icon' not in attributes:
        # Try to inject into existing className="..."
        new_attrs = re.sub(
            r'(className=")([^"]*?)(")',
            r'\1\2 btn-icon\3',
            attributes,
            count=1
        )
        if 'btn-icon' not in new_attrs:
            new_attrs = attributes + ' className="btn-icon"'
        attributes = new_attrs

    return f'<{tag_name}{attributes}>\n                                        {new_icon}\n                                    </{tag_name}>'

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content

    # ----------------------------------------------------------------
    # Pattern: <Button|StrapButton|button attrs>
    #              <i className="..."></i>  or  <i className="..." />
    #              Some text
    #          </Button|StrapButton|button>
    # Uses re.DOTALL to match across lines
    # ----------------------------------------------------------------
    def replacer(match):
        tag_name    = match.group(1)
        attributes  = match.group(2)
        icon_classes = match.group(3)
        text        = match.group(4)

        text_clean = text.strip()
        # Skip empty, JSX expressions, or already-processed buttons
        if not text_clean or text_clean.startswith('{'):
            return match.group(0)
        # Skip if it looks like JSX children (contains < tags)
        if '<' in text_clean:
            return match.group(0)
        # Only act if text is plain words (no newlines with substantial content)
        if len(text_clean) > 60:
            return match.group(0)

        result = build_replacement(tag_name, attributes, icon_classes, text_clean)
        if result is None:
            return match.group(0)
        return result

    # Icon before text (multi-line)
    pattern = re.compile(
        r'<(Button|StrapButton|button)((?:[^>]|\n)*?)>\s*'
        r'<i\s+className="([^"]+)"\s*/?>\s*'
        r'([A-Za-z][A-Za-z0-9 /&\-\(\)\.]*?)\s*'
        r'</(?:Button|StrapButton|button)>',
        re.DOTALL
    )
    content = pattern.sub(replacer, content)

    # Text before icon (multi-line)
    def replacer_reverse(match):
        tag_name    = match.group(1)
        attributes  = match.group(2)
        text        = match.group(3)
        icon_classes = match.group(4)

        text_clean = text.strip()
        if not text_clean or text_clean.startswith('{') or '<' in text_clean:
            return match.group(0)
        if len(text_clean) > 60:
            return match.group(0)

        result = build_replacement(tag_name, attributes, icon_classes, text_clean)
        if result is None:
            return match.group(0)
        return result

    pattern_reverse = re.compile(
        r'<(Button|StrapButton|button)((?:[^>]|\n)*?)>\s*'
        r'([A-Za-z][A-Za-z0-9 /&\-\(\)\.]*?)\s*'
        r'<i\s+className="([^"]+)"\s*/?>\s*'
        r'</(?:Button|StrapButton|button)>',
        re.DOTALL
    )
    content = pattern_reverse.sub(replacer_reverse, content)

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
