# clipboard-markdown-doc-converter

A lightweight, cross-platform CLI utility that bridges the gap between raw **Markdown** text and **Rich Text (HTML)** clipboards.

It lets you instantly convert Markdown on your clipboard into styled Rich Text ready for apps like **Google Docs**, **Microsoft Word**, **Slack**, or **Apple Notes** — and convert formatted Rich Text back into clean Markdown.

---

## Features

- **Markdown → Rich Text** (`clipboard_switch_markdown_to_doc.py`): Converts raw Markdown on your clipboard into native `public.html` / HTML clipboard format. Pasting into formatted apps immediately renders styled headings, bold/italic text, lists, blockquotes, horizontal rules, **tables** (with borders and header shading), and **code** — both inline `code spans` and fenced code blocks with **syntax highlighting**.
  - All styling is applied as **inline CSS**, not `<style>` blocks, because most paste targets (Word, Google Docs, Slack, Apple Notes) strip `<style>` blocks from pasted HTML. Inline styles survive the paste.
  - Fenced code blocks get a monospaced font, background, and rounded corners, and are syntax-highlighted via Pygments (colors are inlined per-token, so highlighting shows up even without a stylesheet).
- **Rich Text → Markdown** (`clipboard_switch_doc_to_markdown.py`): Extracts formatted text or web content from your clipboard and transforms it back into clean Markdown syntax.
- **Cross-Platform Support**: Native OS clipboard injection for **macOS**, **Windows**, and **Linux**.
- **Fast & Zero-UI**: Runs instantly in the background via CLI or system-wide hotkeys.

---

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/clipboard-markdown-doc-converter.git
cd clipboard-markdown-doc-converter
```

### 2. Install Dependencies
Install all required cross-platform dependencies using pip:
```bash
pip install -r requirements.txt
```

**Note for Linux users:** You will need `xclip` installed on your system:
```bash
sudo apt install xclip   # Debian / Ubuntu
sudo dnf install xclip   # Fedora
```

---

## Usage

### Converting Markdown to Rich Text
1. Copy any Markdown text to your clipboard (`Cmd+C` / `Ctrl+C`).
2. Run the script:
   ```bash
   python3 clipboard_switch_markdown_to_doc.py
   ```
3. Paste (`Cmd+V` / `Ctrl+V`) directly into Google Docs, Word, Slack, or an email draft. The text renders with native styles, including formatted tables and highlighted code blocks.

### Converting Rich Text to Markdown
1. Copy formatted text from a website, document, or email.
2. Run the script:
   ```bash
   python3 clipboard_switch_doc_to_markdown.py
   ```
3. Paste into any plain text editor to get valid Markdown output.

### Setting Up Global Shortcuts (macOS)
To run the converter without opening a terminal every time, bind it to a native keyboard shortcut:
1. Open the macOS **Shortcuts** app.
2. Create a new shortcut and add a **Run Shell Script** action.
3. Enter the path to run the script: `/usr/bin/python3 /path/to/clipboard_switch_markdown_to_doc.py`
4. In Shortcut Details (right panel), enable **Use as Quick Action**.
5. Assign a key combination (e.g., `Cmd+Option+V`).

---

## Requirements

The dependencies listed in `requirements.txt` are automatically handled per OS platform:

- `markdown` — Markdown parsing
- `pygments` — syntax highlighting for fenced code blocks
- `beautifulsoup4` — inlines CSS onto tables/code/blockquotes so styling survives the paste
- `html2text` — HTML-to-Markdown conversion
- `pyperclip` — cross-platform clipboard reading/writing
- `pyobjc-framework-Cocoa` (macOS only) — native AppKit pasteboard bindings
- `pywin32` (Windows only) — Win32 clipboard API access

## License

MIT
