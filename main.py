"""Write one funny line about deploying on Friday to output directory."""
import os
import sys

LINE = "I deployed Friday, now my wedding toast is a rollback script and the officiant asks for logs."

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    content = LINE + "\n"
    
    if not (1 <= len(content) <= 140 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("Content validation failed")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print("friday deploy line shipped:", len(LINE), "chars")

if __name__ == "__main__":
    main()
