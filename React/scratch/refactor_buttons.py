import os
import re

src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src"

# Patterns to match and replace
# We want to add title="..." and btn-icon to className, and remove the text/expressions.

# Example 1: Search button
# <button ...> <i ...></i> Search</button>

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content
    
    # We will find all <button ...> ... </button> or <Button ...> ... </Button>
    # and use a replacer function
    pattern = re.compile(r'(<(button|Button)\b)([^>]*)(>)(.*?)(</\2>)', re.IGNORECASE | re.DOTALL)
    
    def replacer(match):
        start_tag_prefix = match.group(1) # <button
        tag_name = match.group(2)
        attributes = match.group(3)
        closing_angle = match.group(4) # >
        inner_html = match.group(5)
        end_tag = match.group(6) # </button>
        
        # Check if inner_html has our keywords
        keywords = ['Search', 'Clear', 'Export', 'New', 'Cancel', 'Edit', 'Delete', 'Print', 'Copy', 'Save', 'Update']
        
        # Detect if the button contains any of the keywords in plain text or in a simple ternary expression
        found_kw = None
        for kw in keywords:
            if re.search(r'\b' + kw + r'\b', inner_html, re.IGNORECASE):
                found_kw = kw.capitalize()
                break
                
        if not found_kw:
            return match.group(0)
            
        # Specific handling for "Save / Update" ternary
        if "Save" in inner_html and "Update" in inner_html:
            found_kw = "Save/Update"
            
        # Clean the inner_html by removing text words and simple {...} expressions 
        # But we must keep <i ...></i> or <span ...></span>
        # A simple way to keep only tags:
        # Replace any top-level text or top-level {...} with nothing.
        
        # Keep only tags
        tags_only = "".join(re.findall(r'<[^>]+>(?:.*?</[^>]+>)?|<[^/>]+/>', inner_html, re.DOTALL))
        if not tags_only.strip():
            # If there are no tags (no icon), we might not want to touch it, or we insert a default icon?
            # The prompt says "Use only icons with tooltips". If there's no icon, the button becomes invisible.
            # Let's try to extract className from the button to see what it does, or just keep the text if no icon.
            if 'Clear' in found_kw: tags_only = '<i className="mdi mdi-filter-off"></i>'
            elif 'Search' in found_kw: tags_only = '<i className="bx bx-search-alt"></i>'
            elif 'New' in found_kw: tags_only = '<i className="bx bx-plus"></i>'
            elif 'Cancel' in found_kw: tags_only = '<i className="bx bx-window-close"></i>'
            elif 'Save' in found_kw: tags_only = '<i className="bx bx-comment-check"></i>'
            elif 'Edit' in found_kw: tags_only = '<i className="bx bx-edit"></i>'
            elif 'Delete' in found_kw: tags_only = '<i className="mdi mdi-trash-can-outline"></i>'
            elif 'Print' in found_kw: tags_only = '<i className="bx bx-printer"></i>'
            elif 'Copy' in found_kw: tags_only = '<i className="bx bx-copy"></i>'
            elif 'Export' in found_kw: tags_only = '<i className="bx bx-export"></i>'
            else:
                return match.group(0) # Abort if we can't determine icon
                
        # Remove 'me-2', 'me-1', 'ms-2', etc from the icon to center it
        tags_only = re.sub(r'\b(me|ms|mr|ml|mb|mt|mx|my)-\d\b', '', tags_only)
        # Remove empty classNames or extra spaces
        tags_only = re.sub(r'className="\s+"', '', tags_only)
        tags_only = re.sub(r'\s{2,}', ' ', tags_only)

        # Now update attributes
        # Add title=found_kw
        if 'title=' not in attributes:
            attributes += f' title="{found_kw}"'
            
        # Add btn-icon to className
        if 'className=' in attributes:
            # Append btn-icon to existing className
            attributes = re.sub(r'className=(["\'])(.*?)\1', r'className=\1\2 btn-icon\1', attributes)
        else:
            attributes += ' className="btn-icon"'
            
        return f"{start_tag_prefix}{attributes}{closing_angle}{tags_only}{end_tag}"
        
    new_content = pattern.sub(replacer, content)
    
    if new_content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return True
    return False

def main():
    modified_count = 0
    for root, dirs, files in os.walk(src_dir):
        for file in files:
            if file.endswith(('.js', '.jsx')):
                filepath = os.path.join(root, file)
                if process_file(filepath):
                    modified_count += 1
                    print(f"Modified: {filepath}")
                    
    print(f"Total files modified: {modified_count}")

if __name__ == "__main__":
    main()
