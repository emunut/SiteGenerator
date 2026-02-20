import os
import shutil
from gencontent import generate_pages_recursive
from copystatic import copy_files_recursive
from gencontent import generate_page

def main():
    if os.path.exists("public"):
        shutil.rmtree("public")
        print("Removed existing 'public' directory.")

    copy_files_recursive("static", "public")

    print("Generating pages recursively...")
    generate_pages_recursive(
        dir_path_content="content",
        template_path="template.html",
        dest_dir_path="public"
    )
    print("Generation complete.")


if __name__ == "__main__":
    main()
