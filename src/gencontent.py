import os
import shutil
import re
from pathlib import Path
from markdown_blocks import markdown_to_html_node


def extract_title(markdown: str) -> str:
    """
    Extract the first H1 header (a line that starts with a single '#') from the given markdown.
    Returns the header text with leading/trailing whitespace stripped.
    Raises ValueError if no H1 header is found.
    """
    for line in markdown.splitlines():
        # match a line that (after optional leading space) starts with a single # not followed by another #
        m = re.match(r'^\s*#(?!#)\s*(.*)$', line)
        if m:
            return m.group(1).strip()
    raise ValueError("No h1 header found in markdown")

def generate_page(from_path, template_path, dest_path, basepath):
    # 1. Read files
    with open(from_path, "r") as f:
        markdown_content = f.read()
    with open(template_path, "r") as f:
        template = f.read()

    # 2. Extract the title and convert the content
    title = extract_title(markdown_content)
    html_content = markdown_to_html_node(markdown_content).to_html()

    # 3. Replace the placeholders (This is what you're changing!)
    final_html = template.replace("{{ Title }}", title).replace("{{ Content }}", html_content).replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')

    # 4. Write the final result to the destination
    with open(dest_path, "w") as f:
        f.write(final_html)


def markdown_to_html(markdown_text):
    """
    A simple, limited Markdown to HTML converter using only the re module.
    It handles headings (#, ##), bold (**...**), italics (*...*), and basic links.
    """
    # Convert headings
    html_text = re.sub(r'^#\s*(.*)$', r'<h1>\1</h1>', markdown_text, flags=re.MULTILINE)
    html_text = re.sub(r'^##\s*(.*)$', r'<h2>\1</h2>', html_text, flags=re.MULTILINE)
    # Convert bold
    html_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html_text)
    # Convert italics
    html_text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', html_text)
    # Convert links (basic [text](url) format)
    html_text = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', html_text)
    # Convert paragraphs (add p tags around lines that are not already a heading or list item)
    # This is a very basic implementation and might not cover all edge cases
    lines = html_text.split('\n')
    processed_lines = []
    for line in lines:
        if not line.strip().startswith(('<h1', '<h2', '<strong', '<em', '<a')): # rudimentary check
            if line.strip():
                processed_lines.append(f'<p>{line.strip()}</p>')
            else:
                processed_lines.append('')
        else:
            processed_lines.append(line)
    html_text = '\n'.join(processed_lines)
    return html_text

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    
    for item_name in os.listdir(dir_path_content):
        current_content_path = os.path.join(dir_path_content, item_name)
        current_dest_path = os.path.join(dest_dir_path, item_name)

        if os.path.isfile(current_content_path) and item_name.endswith(".md"):
            output_file_path = os.path.splitext(current_dest_path)[0] + ".html"
            
            output_dir = os.path.dirname(output_file_path)
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)

            generate_page(current_content_path, template_path, output_file_path, basepath)

        elif os.path.isdir(current_content_path):
            if not os.path.exists(current_dest_path):
                os.makedirs(current_dest_path)
                
            generate_pages_recursive(current_content_path, template_path, current_dest_path, basepath)

def main():
    content_dir = "content"
    template_file = "template.html"
    public_dir = "public"

    if os.path.exists(public_dir):
        shutil.rmtree(public_dir)
    os.makedirs(public_dir)

    print(f"Starting page generation from {content_dir} to {public_dir}...")
    generate_pages_recursive(content_dir, template_file, public_dir)
    print("Page generation complete.")

if __name__ == "__main__":
    main()
