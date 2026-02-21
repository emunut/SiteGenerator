import sys
import os
import shutil
from gencontent import generate_pages_recursive
from copystatic import copy_files_recursive
from gencontent import generate_page

if len(sys.argv) > 1:
    basepath = sys.argv[1]
else:
    basepath = "/"


def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    if os.path.exists("docs"):
        shutil.rmtree("docs")
        print("Removed existing 'docs' directory.")

    copy_files_recursive("static", "docs")

    print("Generating pages recursively...")
    generate_pages_recursive(
        dir_path_content="content",
        template_path="template.html",
        dest_dir_path="docs",
        basepath=basepath
    )
    print("Generation complete.")


if __name__ == "__main__":
    main()
