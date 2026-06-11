import os
import re

src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src"
modified = 0

pat = re.compile(r'<button\b([^>]*?)\boutlined\b([^>]*)>', re.IGNORECASE | re.DOTALL)

def replacer(match):
    before = match.group(1)
    after = match.group(2)
    
    # Also clean up `={true}` or `="true"` if they happened to be attached to `outlined`
    after = re.sub(r'^(?:=\{?[^}]*\}?|="[^"]*")\s*', '', after)
    
    return f'<button {before} {after}>'

for root, dirs, files in os.walk(src_dir):
    if 'node_modules' in root: continue
    for file in files:
        if file.endswith(('.js', '.jsx')):
            fp = os.path.join(root, file)
            with open(fp, 'r', encoding='utf-8') as f:
                content = f.read()
            
            new_content = pat.sub(replacer, content)
            
            # Clean up double spaces caused by the concatenation
            new_content = re.sub(r'<button\s+', '<button ', new_content)
            
            if new_content != content:
                with open(fp, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                modified += 1
                print(f'Modified: {fp}')

print(f'Total: {modified}')
