import os
import re

src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src"

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content
    
    # We look for <button ...> <i ...></i> Text ... </button>
    # (.*?) will match the attributes. It stops at the closest >\s*<i
    
    # Match standard patterns with text
    def replacer(match):
        start_prefix = match.group(1) # <button
        tag_name = match.group(2)
        attributes = match.group(3)
        icon_tag = match.group(4)
        icon_classes = match.group(5)
        text = match.group(6)
        rest = match.group(7) # any trailing space or other tags
        end_tag = match.group(8) # </button>
        
        # Clean text
        text_clean = text.strip()
        
        title_val = text_clean
        
        # Clean icon classes (remove me-2, ms-1, etc)
        icon_classes_clean = re.sub(r'\b(me|ms|mr|ml|mb|mt|mx|my)-\d\b', '', icon_classes)
        icon_classes_clean = re.sub(r'\s{2,}', ' ', icon_classes_clean).strip()
        new_icon_tag = f'<i className="{icon_classes_clean}"></i>'
        
        # Add title and btn-icon to attributes
        if 'title=' not in attributes:
            attributes += f' title="{title_val}"'
            
        if 'className=' in attributes:
            # We want to insert btn-icon into className="..." or className={'...'}
            # This regex looks for className="something" and adds btn-icon
            attributes = re.sub(r'className=(["\'])(.*?)\1', r'className=\1\2 btn-icon\1', attributes)
            # If it uses expression className={"btn ..."}
            attributes = re.sub(r'className=\{\s*(["\'])(.*?)\1\s*\}', r'className={\1\2 btn-icon\1}', attributes)
            # If we didn't add it because it's a complex expression (like template literal), we'll append to attributes
            if 'btn-icon' not in attributes:
                attributes += ' className="btn-icon"'
        else:
            attributes += ' className="btn-icon"'
            
        return f"{start_prefix}{attributes}>{new_icon_tag}{rest}{end_tag}"

    # Regex:
    # 1: (<(button|Button)\b)
    # 3: (.*?) -- attributes
    # >\s*
    # 4: (<i className="([^"]+)">\s*</i>)
    # \s*
    # 6: (Search|Clear|New|Cancel|Edit|Delete|Print|Copy|Save|Update)
    # 7: (.*?) -- any other inner text before closing tag
    # 8: (</\2>)
    pattern = re.compile(
        r'(<(button|Button)\b)(.*?)>\s*(<i\s+className="([^"]+)">\s*</i>)\s*(Search|Clear|New|Cancel|Edit|Delete|Print|Copy|Save|Update)(.*?)(</\2>)',
        re.IGNORECASE | re.DOTALL
    )
    
    new_content = pattern.sub(replacer, content)
    
    # What about Save/Update with expressions?
    # {selectedRow?.UOMId && selectedRow.UOMId > 0 ? "Update" : "Save"}
    def replacer_expr(match):
        start_prefix = match.group(1) 
        tag_name = match.group(2)
        attributes = match.group(3)
        icon_tag = match.group(4)
        icon_classes = match.group(5)
        expr = match.group(6)
        rest = match.group(7)
        end_tag = match.group(8)
        
        title_val = "Save/Update"
        
        icon_classes_clean = re.sub(r'\b(me|ms|mr|ml|mb|mt|mx|my)-\d\b', '', icon_classes)
        icon_classes_clean = re.sub(r'\s{2,}', ' ', icon_classes_clean).strip()
        new_icon_tag = f'<i className="{icon_classes_clean}"></i>'
        
        if 'title=' not in attributes:
            attributes += f' title="{title_val}"'
            
        if 'className=' in attributes:
            attributes = re.sub(r'className=(["\'])(.*?)\1', r'className=\1\2 btn-icon\1', attributes)
            if 'btn-icon' not in attributes:
                attributes += ' className="btn-icon"'
        else:
            attributes += ' className="btn-icon"'
            
        return f"{start_prefix}{attributes}>{new_icon_tag}{rest}{end_tag}"
        
    pattern_expr = re.compile(
        r'(<(button|Button)\b)(.*?)>\s*(<i\s+className="([^"]+)">\s*</i>)\s*(\{[^}]+\"Update\"[^}]+\"Save\"[^}]*\})(.*?)(</\2>)',
        re.IGNORECASE | re.DOTALL
    )
    
    new_content = pattern_expr.sub(replacer_expr, new_content)
    
    if new_content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return True
    return False

def main():
    modified_count = 0
    for root, dirs, files in os.walk(src_dir):
        # exclude node_modules or build just in case, though we are in src
        if 'node_modules' in root: continue
        for file in files:
            if file.endswith(('.js', '.jsx')):
                filepath = os.path.join(root, file)
                try:
                    if process_file(filepath):
                        modified_count += 1
                        print(f"Modified: {filepath}")
                except Exception as e:
                    print(f"Error processing {filepath}: {e}")
                    
    print(f"Total files modified: {modified_count}")

if __name__ == "__main__":
    main()
