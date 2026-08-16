# Clipboard Markdown to Doc bi-directional converter

**MdDocClip** is a lightweight, cross-platform CLI utility that bridges the gap between raw **Markdown** text and **Rich Text (HTML)** clipboards. 

It allows you to instantly convert Markdown text on your clipboard into styled Rich Text ready for applications like **Google Docs**, **Microsoft Word**, **Slack**, or **Apple Notes** — and vice versa.

---

## Features

- **Markdown to Rich Text (`clipboard_switch_markdown_to_doc.py`)**: Converts raw Markdown on your clipboard into native HTML clipboard format. Pasting into formatted web apps or word processors immediately renders styled headings, bold text, lists, code blocks, and tables.
- **Rich Text to Markdown (`clipboard_switch_doc_to_markdown.py`)**: Extracts formatted text or web content from your clipboard and transforms it back into clean Markdown syntax.
- **Cross-Platform Support**: Native OS clipboard injection for **macOS**, **Windows**, and **Linux**.
- **Fast & Zero-UI**: Runs instantly in the background via CLI or system-wide hotkeys.

---

## Installation

### 1. Clone the Repository

```bash
git clone [https://github.com/adisdpir/clipboard-markdown-doc-converter.git](https://github.com/adisdpir/clipboard-markdown-doc-converter.git)
cd clipboard-markdown-doc-converter
```

### 2. Install Dependencies

Install all required cross-platform dependencies using pip:
```bash
pip install -r requirements.txt
```

Note for Linux Users: You will need xclip installed on your system:
```bash
sudo apt install xclip  # Debian / Ubuntu
```
or
```bash
sudo dnf install xclip  # Fedora
```

### 3. Usage

#### Converting Markdown to Rich Text (`clipboard_switch_markdown_to_doc.py`)
1. Copy any Markdown text to your clipboard (Cmd + C / Ctrl + C).
2. Run the script: `python3 clipboard_switch_markdown_to_doc.py`
3. Paste (Cmd + V / Ctrl + V) directly into Google Docs, Word, or an email draft. The text will render with native styles applied.

#### Converting Rich Text to Markdown (`clipboard_switch_doc_to_markdown.py`)
1. Copy formatted text from a website, document, or email.
2. Run the script: `python3 clipboard_switch_doc_to_markdown.py`
3. Paste into any plain text editor to get valid Markdown output.


### 4. Requirements

The dependencies listed in requirements.txt are automatically handled per OS platform:
- markdown — Markdown parsing (mdclip.py)
- html2text — HTML-to-Markdown conversion (clip2md.py)
- pyperclip — Cross-platform clipboard reading/writing
- pyobjc-framework-Cocoa (macOS only) — Native AppKit pasteboard bindings
- pywin32 (Windows only) — Win32 clipboard API access

#### Note: Requirements are pre-wired to install the relevant dependencies based on your OS

## License

MIT
