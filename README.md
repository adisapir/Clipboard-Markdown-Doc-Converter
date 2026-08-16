2. Install Dependencies
Install all required cross-platform dependencies using pip:
pip install -r requirements.txt

Note for Linux Users: You will need xclip installed on your system:
sudo apt install xclip  # Debian / Ubuntu
# or
sudo dnf install xclip  # Fedora

Usage
Converting Markdown to Rich Text (mdclip.py)
1. Copy any Markdown text to your clipboard (Cmd + C / Ctrl + C).
2. Run the script: python3 mdclip.py
3. Paste (Cmd + V / Ctrl + V) directly into Google Docs, Word, or an email draft. The text will render with native styles applied.
Converting Rich Text to Markdown (clip2md.py)
1. Copy formatted text from a website, document, or email.
2. Run the script: python3 clip2md.py
3. Paste into any plain text editor to get valid Markdown output.
Setting Up Global Shortcuts (macOS)
To run mdclip without opening a terminal every time, bind it to a native keyboard shortcut:
1. Open the macOS Shortcuts app.
2. Create a new shortcut and add a Run Shell Script action.
3. Enter the path to run the script: /usr/bin/python3 /path/to/mdclip.py
4. In Shortcut Details (right panel), enable Use as Quick Action.
5. Assign a key combination (e.g., Cmd + Option + V).
Requirements
The dependencies listed in requirements.txt are automatically handled per OS platform:
⚬ markdown — Markdown parsing (mdclip.py)
⚬ html2text — HTML-to-Markdown conversion (clip2md.py)
⚬ pyperclip — Cross-platform clipboard reading/writing
⚬ pyobjc-framework-Cocoa (macOS only) — Native AppKit pasteboard bindings
⚬ pywin32 (Windows only) — Win32 clipboard API access
License
MIT
"""
with open("README.md", "w", encoding="utf-8") as f:
f.write(readme_content.strip() + "\n")
print("Created README.md file.")

```text?code_stdout&code_event_index=1
Created README.md file.


Your updated README.md file is ready:
# mdclip

**mdclip** is a lightweight, cross-platform CLI utility that bridges the gap between raw **Markdown** text and **Rich Text (HTML)** clipboards. 

It allows you to instantly convert Markdown text on your clipboard into styled Rich Text ready for applications like **Google Docs**, **Microsoft Word**, **Slack**, or **Apple Notes** — and vice versa.

---

## Features

- **Markdown to Rich Text (`mdclip.py`)**: Converts raw Markdown on your clipboard into native `public.html` / HTML clipboard format. Pasting into formatted web apps or word processors immediately renders styled headings, bold text, lists, code blocks, and tables.
- **Rich Text to Markdown (`clip2md.py`)**: Extracts formatted text or web content from your clipboard and transforms it back into clean Markdown syntax.
- **Cross-Platform Support**: Native OS clipboard injection for **macOS**, **Windows**, and **Linux**.
- **Fast & Zero-UI**: Runs instantly in the background via CLI or system-wide hotkeys.

---

## Installation

### 1. Clone the Repository
```bash
git clone [https://github.com/your-username/mdclip.git](https://github.com/your-username/mdclip.git)
cd mdclip

2. Install Dependencies
Install all required cross-platform dependencies using pip:
pip install -r requirements.txt

Note for Linux Users: You will need xclip installed on your system:
sudo apt install xclip  # Debian / Ubuntu
# or
sudo dnf install xclip  # Fedora

Usage
Converting Markdown to Rich Text (mdclip.py)
1. Copy any Markdown text to your clipboard (Cmd + C / Ctrl + C).
2. Run the script: python3 mdclip.py
3. Paste (Cmd + V / Ctrl + V) directly into Google Docs, Word, or an email draft. The text will render with native styles applied.
Converting Rich Text to Markdown (clip2md.py)
1. Copy formatted text from a website, document, or email.
2. Run the script: python3 clip2md.py
3. Paste into any plain text editor to get valid Markdown output.
Setting Up Global Shortcuts (macOS)
To run mdclip without opening a terminal every time, bind it to a native keyboard shortcut:
1. Open the macOS Shortcuts app.
2. Create a new shortcut and add a Run Shell Script action.
3. Enter the path to run the script: /usr/bin/python3 /path/to/mdclip.py
4. In Shortcut Details (right panel), enable Use as Quick Action.
5. Assign a key combination (e.g., Cmd + Option + V).
Requirements
The dependencies listed in requirements.txt are automatically handled per OS platform:
⚬ markdown — Markdown parsing (mdclip.py)
⚬ html2text — HTML-to-Markdown conversion (clip2md.py)
⚬ pyperclip — Cross-platform clipboard reading/writing
⚬ pyobjc-framework-Cocoa (macOS only) — Native AppKit pasteboard bindings
⚬ pywin32 (Windows only) — Win32 clipboard API access
License
MIT