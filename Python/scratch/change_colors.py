import os
import re

def main():
    react_src_dir = r"d:\core_ERP\BTG-GASIGY-COMBINED\React\src"
    
    # Cohesive combination-based replacements (case-insensitive search)
    replacements = {
        r"#3e90e2": "#8c583c",  # Primary brand terracotta-brown
        r"#556ee6": "#a1745e",  # Secondary brand warm-bronze
        r"#0069aa": "#5d4337",  # Deep cocoa/espresso brown for table headers
        r"#50a5f1": "#c59b27",  # Antique gold for pending/info badges
        r"#795548": "#8c583c",  # Ensure previous simple browns match the new terracotta-brown
        r"#8d6e63": "#a1745e"   # Ensure previous simple accent browns match the new bronze
    }
    
    print(f"Starting premium theme migration in: {react_src_dir}")
    modified_files = 0
    total_replaced_instances = 0
    
    # Walk through the React src directory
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
