import os
import re

def main():
    react_src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src"
    
    replacements = {
        r"#cee3f8": "#f5ebe6",
        r"cee3f8": "f5ebe6"
    }
    
    print(f"Starting legacy light-blue background migration in: {react_src_dir}")
    modified_files = 0
    total_replaced_instances = 0
    
    for root, dirs, files in os.walk(react_src_dir):
        if any(ignored in root for ignored in ["node_modules", ".git", "build"]):
            continue
            
        for file in files:
            if not file.lower().endswith(('.js', '.jsx', '.ts', '.tsx', '.css', '.scss', '.html')):
                continue
                
            file_path = os.path.join(root, file)
            
            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                    
                new_content = content
                file_replaced_count = 0
                
                for pattern, replacement in replacements.items():
                    matches = re.findall(pattern, new_content, re.IGNORECASE)
                    if matches:
                        file_replaced_count += len(matches)
                        new_content = re.sub(pattern, replacement, new_content, flags=re.IGNORECASE)
                        
                if file_replaced_count > 0:
                    with open(file_path, "w", encoding="utf-8") as f:
                        f.write(new_content)
                    print(f"Updated {file_path}: Replaced {file_replaced_count} instances.")
                    modified_files += 1
                    total_replaced_instances += file_replaced_count
                    
            except Exception as e:
                print(f"Error processing {file_path}: {e}")
                
    print("\n--- Migration Complete ---")
    print(f"Total files updated: {modified_files}")
    print(f"Total instances replaced: {total_replaced_instances}")

if __name__ == "__main__":
    main()
