"""
md_to_html.py
Markdown to HTML Static Document Converter - CodeNova Task 3

Parses a Markdown file and converts it into a clean, styled HTML document.
Supports: headings (H1-H4), bold, italic, bulleted/numbered lists, and links.

Usage (command line):
    python md_to_html.py input.md output.html

If run with no arguments, it will prompt for file names interactively
(useful for environments like Acode that don't pass CLI arguments).
"""

import sys
import re
import argparse
from pathlib import Path


def convert_inline(text):
    """
    Converts inline Markdown elements within a single line:
    bold, italic, and links.
    """
    # Links: [text](url)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)

    # Bold: **text** or __text__
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'__(.+?)__', r'<strong>\1</strong>', text)

    # Italic: *text* or _text_
    text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
    text = re.sub(r'_(.+?)_', r'<em>\1</em>', text)

    return text


def convert_markdown_to_html(markdown_text):
    """
    Converts a full Markdown document (as a string) into an HTML body string.
    Handles headings, paragraphs, bulleted/numbered lists, and inline styles.
    """
    lines = markdown_text.split("\n")
    html_lines = []

    in_unordered_list = False
    in_ordered_list = False

    def close_lists():
        nonlocal in_unordered_list, in_ordered_list
        if in_unordered_list:
            html_lines.append("</ul>")
            in_unordered_list = False
        if in_ordered_list:
            html_lines.append("</ol>")
            in_ordered_list = False

    for raw_line in lines:
        line = raw_line.rstrip()

        # Blank line -> close any open list, skip
        if line.strip() == "":
            close_lists()
            continue

        # Headings: #### H4, ### H3, ## H2, # H1
        heading_match = re.match(r'^(#{1,4})\s+(.*)', line)
        if heading_match:
            close_lists()
            level = len(heading_match.group(1))
            content = convert_inline(heading_match.group(2))
            html_lines.append(f"<h{level}>{content}</h{level}>")
            continue

        # Unordered list item: - item or * item
        unordered_match = re.match(r'^[-*]\s+(.*)', line)
        if unordered_match:
            if not in_unordered_list:
                close_lists()
                html_lines.append("<ul>")
                in_unordered_list = True
            content = convert_inline(unordered_match.group(1))
            html_lines.append(f"<li>{content}</li>")
            continue

        # Ordered list item: 1. item
        ordered_match = re.match(r'^\d+\.\s+(.*)', line)
        if ordered_match:
            if not in_ordered_list:
                close_lists()
                html_lines.append("<ol>")
                in_ordered_list = True
            content = convert_inline(ordered_match.group(1))
            html_lines.append(f"<li>{content}</li>")
            continue

        # Otherwise, treat as a regular paragraph
        close_lists()
        content = convert_inline(line)
        html_lines.append(f"<p>{content}</p>")

    close_lists()
    return "\n".join(html_lines)


def wrap_in_html_document(body_html, title="Document"):
    """
    Wraps the converted body HTML in a full HTML5 document with
    embedded CSS for clean, modern typography.
    """
    css = """
        body {
            font-family: 'Segoe UI', Arial, sans-serif;
            max-width: 800px;
            margin: 40px auto;
            padding: 0 20px;
            line-height: 1.6;
            color: #222;
            background-color: #fdfdfd;
        }
        h1, h2, h3, h4 {
            color: #1a1a1a;
            margin-top: 1.4em;
        }
        h1 { border-bottom: 2px solid #ddd; padding-bottom: 8px; }
        a {
            color: #0066cc;
            text-decoration: none;
        }
        a:hover { text-decoration: underline; }
        ul, ol {
            padding-left: 24px;
        }
        li {
            margin-bottom: 6px;
        }
        p {
            margin: 12px 0;
        }
        strong { color: #111; }
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{title}</title>
<style>{css}</style>
</head>
<body>
{body_html}
</body>
</html>"""


def read_markdown_file(input_path):
    """
    Reads the input Markdown file, with error handling for
    missing files, permission issues, and empty files.

    Returns:
        str: file content if successful
        None: if reading failed (error message already printed)
    """
    path = Path(input_path)

    if not path.exists():
        print(f"Error: The file '{input_path}' does not exist.")
        return None

    if not path.is_file():
        print(f"Error: '{input_path}' is not a valid file.")
        return None

    try:
        content = path.read_text(encoding="utf-8")
    except PermissionError:
        print(f"Error: Permission denied while reading '{input_path}'.")
        return None
    except OSError as e:
        print(f"Error: Could not read '{input_path}' ({e}).")
        return None

    if content.strip() == "":
        print(f"Error: The file '{input_path}' is empty. Nothing to convert.")
        return None

    return content


def write_html_file(output_path, html_content):
    """
    Writes the final HTML content to the output file, with error
    handling for permission issues or invalid paths.

    Returns:
        bool: True if successful, False otherwise.
    """
    try:
        Path(output_path).write_text(html_content, encoding="utf-8")
        return True
    except PermissionError:
        print(f"Error: Permission denied while writing to '{output_path}'.")
        return False
    except OSError as e:
        print(f"Error: Could not write to '{output_path}' ({e}).")
        return False


def get_paths_from_args():
    """
    Tries to get input/output paths from command-line arguments.
    Returns (input_path, output_path) or (None, None) if not provided.
    """
    parser = argparse.ArgumentParser(
        description="Convert a Markdown file into a styled HTML document."
    )
    parser.add_argument("input", nargs="?", help="Path to the input Markdown file")
    parser.add_argument("output", nargs="?", help="Path to the output HTML file")
    args = parser.parse_args()

    return args.input, args.output


def get_paths_interactively():
    """
    Prompts the user for input/output file paths interactively.
    Used as a fallback when no command-line arguments are provided
    (e.g. when running inside Acode).
    """
    print("===== Markdown to HTML Converter =====")
    input_path = input("Enter path to the Markdown input file: ").strip()
    output_path = input("Enter path for the HTML output file: ").strip()
    return input_path, output_path


def main():
    input_path, output_path = get_paths_from_args()

    if not input_path or not output_path:
        input_path, output_path = get_paths_interactively()

    if not input_path or not output_path:
        print("Error: Both input and output file paths are required.")
        return

    markdown_text = read_markdown_file(input_path)
    if markdown_text is None:
        return

    body_html = convert_markdown_to_html(markdown_text)
    title = Path(input_path).stem
    full_html = wrap_in_html_document(body_html, title=title)

    success = write_html_file(output_path, full_html)
    if success:
        print(f"Success! '{input_path}' was converted to '{output_path}'.")
    else:
        print("Conversion failed due to a file write error.")


if __name__ == "__main__":
    main()
