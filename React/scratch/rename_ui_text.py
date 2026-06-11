"""
Safe UI Text Replacement for CoreERP
Replaces user-facing labels in JSX string literals only.
Does NOT touch: variable names, API strings, routes, imports, comments, JS logic.
"""
import os
import re

src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src\pages"

# ---------------------------------------------------------------------------
# REPLACEMENT MAP — ordered longest-first to avoid partial replacements
# Each tuple: (pattern_to_find, replacement, whole_word)
# ---------------------------------------------------------------------------
REPLACEMENTS = [
    # Buttons / actions
    ("Add New",         "Create New",   True),
    ("Add new",         "Create New",   True),
    ("Login",           "Sign In",      True),
    ("Logout",          "Sign Out",     True),
    ("Log Out",         "Sign Out",     True),

    # Common field labels
    ("Customer Name",   "Client Name",  True),
    ("Customer Code",   "Client Code",  True),
    ("Customer",        "Client",       True),  # last, after compound forms
    ("Employee",        "Staff Member", True),
    ("Description",     "Details",      True),
    ("Remarks",         "Notes",        True),
    ("Total Amount",    "Total Value",  True),
    ("Amount",          "Value",        True),
    ("Product",         "Item",         True),
    ("Category",        "Group",        True),
    ("Dashboard",       "Overview",     True),

    # Table & nav headers
    ("Reports",         "Analytics",    True),
    ("Settings",        "Preferences",  True),
]

# ---------------------------------------------------------------------------
# Patterns that identify safe JSX string contexts
# ---------------------------------------------------------------------------
# Matches >  Some Text  < (JSX text node)
JSX_TEXT_RE = re.compile(r'(>)(\s*)([^<>{}\n]+?)(\s*)(<)', re.MULTILINE)

# Matches placeholder="..." or label="..." or title="..." or header="..."
ATTR_STR_RE = re.compile(
    r'((?:placeholder|label|title|header|breadcrumbItem|emptyMessage)\s*=\s*")(.*?)(")',
    re.IGNORECASE
)

# Matches content inside <label ...>...</label>  (single-line)
LABEL_RE = re.compile(r'(<label[^>]*>)([^<]+)(</label>)', re.IGNORECASE)

# Matches Breadcrumbs title= and breadcrumbItem=
BREADCRUMB_RE = re.compile(
    r'((?:title|breadcrumbItem)\s*=\s*")(.*?)(")',
    re.IGNORECASE
)

def apply_map(text, replacements):
    for old, new, whole_word in replacements:
        if whole_word:
            pattern = r'\b' + re.escape(old) + r'\b'
            text = re.sub(pattern, new, text)
        else:
            text = text.replace(old, new)
    return text

def replace_in_jsx_text(content):
    def sub(m):
        before = m.group(1)
        leading = m.group(2)
        text = m.group(3)
        trailing = m.group(4)
        after = m.group(5)
        # Skip if looks like JS expression or has curlies
        if '{' in text or '}' in text:
            return m.group(0)
        new_text = apply_map(text, REPLACEMENTS)
        return f"{before}{leading}{new_text}{trailing}{after}"
    return JSX_TEXT_RE.sub(sub, content)

def replace_in_attrs(content):
    def sub(m):
        prefix = m.group(1)
        value = m.group(2)
        suffix = m.group(3)
        new_value = apply_map(value, REPLACEMENTS)
        return f"{prefix}{new_value}{suffix}"
    content = ATTR_STR_RE.sub(sub, content)
    content = BREADCRUMB_RE.sub(sub, content)
    return content

def replace_in_labels(content):
    def sub(m):
        open_tag = m.group(1)
        text = m.group(2)
        close_tag = m.group(3)
        new_text = apply_map(text, REPLACEMENTS)
        return f"{open_tag}{new_text}{close_tag}"
    return LABEL_RE.sub(sub, content)

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    original = content

    content = replace_in_jsx_text(content)
    content = replace_in_attrs(content)
    content = replace_in_labels(content)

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
