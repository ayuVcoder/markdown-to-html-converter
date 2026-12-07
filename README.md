# Markdown to HTML Static Document Converter

A Python script that parses Markdown files and converts them into clean, styled HTML documents.

Built for the **CodeNova Python Programming Internship — Batch 02 (Task 3)**.

## Features

- Converts Markdown headings (H1 through H4) into proper HTML headings
- Converts bold (**text** or __text__) and italic (*text* or _text_) into HTML
- Converts bulleted lists (- or *) and numbered lists (1. 2. 3.) into proper HTML lists
- Converts Markdown links ([text](url)) into clickable HTML links
- Embeds a clean, modern CSS stylesheet directly into the generated HTML for professional typography
- Supports command-line arguments for input and output file paths
- Falls back to interactive prompts when no command-line arguments are given (useful for mobile code editors like Acode)
- Graceful error handling for missing files, empty files, and permission issues

## Tech Stack

- Python 3.x
- re (regular expressions) — for parsing Markdown syntax
- argparse — for command-line argument support
- pathlib — for file handling

No external/third-party libraries required — runs with a standard Python 3 installation.

## Supported Markdown Syntax

| Markdown | Converts To |
|----------|-------------|
| # Heading | H1 |
| ## Heading | H2 |
| ### Heading | H3 |
| #### Heading | H4 |
| **bold** or __bold__ | Bold text |
| *italic* or _italic_ | Italic text |
| - item or * item | Bulleted list item |
| 1. item | Numbered list item |
| [text](url) | Clickable link |

## Setup & Usage

### Requirements

- Python 3.x installed

### Running the program

**Option 1 — Command-line arguments**

    python md_to_html.py input.md output.html

**Option 2 — Interactive mode**

If you run the script with no arguments, it will prompt you for the file paths instead:

    python md_to_html.py

    ===== Markdown to HTML Converter =====
    Enter path to the Markdown input file: input.md
    Enter path for the HTML output file: output.html

### Example

Given a file `test.md` containing:

    # My Document
    This is **bold** and this is *italic*.

    - Item one
    - Item two

    1. Step one
    2. Step two

    Check out [CodeNova](https://codenova.com) for more info.

Running the converter produces a fully styled `test.html` file that can be opened directly in any web browser.

## Error Handling

The program handles the following gracefully, without crashing:

- Input file does not exist
- Input path is not a valid file
- Input file is empty
- Permission denied while reading or writing files
- Missing input or output path

## Project Structure

    markdown-to-html-converter/
    ├── md_to_html.py     # Main script — parsing, conversion, and CLI/interactive logic
    ├── test.md           # Sample Markdown input file
    ├── test.html         # Sample generated HTML output
    └── README.md

## Screenshots

Place the screenshot image files inside a folder named `screenshots` in the root of this repository, using the exact file names below. Once uploaded, these images will display automatically here.

### Program Run (Terminal Output)

![Program Run](screenshots/program-run.png)

### Generated HTML Output (Rendered in Browser)

![Rendered HTML Output](screenshots/rendered-output.png)

## Author

Ayushman Verma
CodeNova Python Programming Internship — Batch 02
