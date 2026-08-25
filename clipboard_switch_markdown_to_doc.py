#!/usr/bin/env python3
import platform
import subprocess
import sys
import markdown
import pyperclip

# Monospace stack used for both fenced code blocks and inline code spans.
CODE_FONT_STYLE = (
    "font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; "
    "font-size: 0.9em;"
)


def convert_markdown_to_html(md_text: str) -> str:
    """Converts Markdown to HTML, with tables/code fenced blocks enabled and
    syntax highlighting emitted as inline styles (not CSS classes)."""
    extension_configs = {
        "codehilite": {
            # Most paste targets (Word, Google Docs, Slack, Apple Notes) strip
            # <style> blocks from pasted HTML, so class-based Pygments output
            # would render as plain, unhighlighted text. noclasses=True makes
            # Pygments write the colors directly as inline style attributes.
            "noclasses": True,
            "pygments_style": "default",
            "guess_lang": False,
        },
    }
    html_output = markdown.markdown(
        md_text,
        extensions=["extra", "codehilite", "tables", "sane_lists", "fenced_code"],
        extension_configs=extension_configs,
    )
    return style_html_for_clipboard(html_output)


def style_html_for_clipboard(html_fragment: str) -> str:
    """Inlines presentational CSS onto structural elements (tables, code,
    blockquotes, rules) since most paste targets ignore or strip <style>
    blocks and only honor inline `style` attributes."""
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        print(
            "Warning: beautifulsoup4 not installed; pasting will use unstyled "
            "HTML for tables/code. Run: pip install beautifulsoup4"
        )
        return html_fragment

    soup = BeautifulSoup(html_fragment, "html.parser")

    for pre in soup.find_all("pre"):
        pre["style"] = (
            "background-color:#f6f8fa; padding:12px 16px; border-radius:6px; "
            "overflow-x:auto; white-space:pre-wrap; " + CODE_FONT_STYLE
        )
        # Avoid double background/padding on <code> nested inside <pre>.
        for code in pre.find_all("code"):
            code["style"] = CODE_FONT_STYLE + " background-color:transparent; padding:0;"

    # Inline `code` spans that are not part of a fenced code block.
    for code in soup.find_all("code"):
        if code.find_parent("pre"):
            continue
        code["style"] = (
            CODE_FONT_STYLE + " background-color:#f6f8fa; padding:2px 4px; border-radius:4px;"
        )

    for table in soup.find_all("table"):
        table["style"] = "border-collapse: collapse; width: 100%; margin: 8px 0;"

    for cell in soup.find_all(["th", "td"]):
        style = "border: 1px solid #d0d7de; padding: 6px 12px; text-align: left;"
        if cell.name == "th":
            style += " background-color:#f6f8fa; font-weight:600;"
        cell["style"] = style

    for blockquote in soup.find_all("blockquote"):
        blockquote["style"] = (
            "border-left: 4px solid #d0d7de; margin: 8px 0; padding: 0 12px; color:#57606a;"
        )

    for hr in soup.find_all("hr"):
        hr["style"] = "border: none; border-top: 1px solid #d0d7de; margin: 16px 0;"

    return str(soup)


def set_html_clipboard(html_text: str) -> None:
    """Sets raw HTML content directly to the native OS HTML clipboard flavor."""
    os_name = platform.system()

    if os_name == "Darwin":  # macOS
        try:
            import AppKit
            board = AppKit.NSPasteboard.generalPasteboard()
            board.clearContents()
            board.setString_forType_(html_text, "public.html")
        except ImportError:
            print("Error: PyObjC is required on macOS. Run: pip install pyobjc-framework-Cocoa")
            sys.exit(1)

    elif os_name == "Windows":
        try:
            import win32clipboard
            # Windows HTML clipboard structure requirement
            header = (
                "Version:0.9\r\n"
                "StartHTML:0000000105\r\n"
                "EndHTML:{:010d}\r\n"
                "StartFragment:0000000125\r\n"
                "EndFragment:{:010d}\r\n"
            )
            body = f"<html><body><!--StartFragment-->{html_text}<!--EndFragment--></body></html>"
            calc_end = len(header) + len(body)
            full_html = header.format(calc_end, calc_end - 20) + body

            win32clipboard.OpenClipboard()
            win32clipboard.EmptyClipboard()
            fmt = win32clipboard.RegisterClipboardFormat("HTML Format")
            win32clipboard.SetClipboardData(fmt, full_html.encode("utf-8"))
            win32clipboard.CloseClipboard()
        except ImportError:
            print("Error: pywin32 is required on Windows. Run: pip install pywin32")
            sys.exit(1)

    elif os_name == "Linux":
        try:
            process = subprocess.Popen(
                ["xclip", "-selection", "clipboard", "-t", "text/html"],
                stdin=subprocess.PIPE,
            )
            process.communicate(input=html_text.encode("utf-8"))
        except FileNotFoundError:
            print("Error: 'xclip' is required on Linux. Install via your package manager (e.g., sudo apt install xclip).")
            sys.exit(1)

    else:
        print(f"Unsupported Operating System: {os_name}")
        sys.exit(1)


def main():
    # 1. Grab text from clipboard
    md_text = pyperclip.paste()

    if not md_text or not md_text.strip():
        print("Clipboard is empty or contains no valid text.")
        return

    # 2. Convert Markdown to HTML (tables + syntax-highlighted code, inline-styled)
    html_output = convert_markdown_to_html(md_text)

    # 3. Push HTML flavor to platform-specific pasteboard
    set_html_clipboard(html_output)
    print("Successfully converted clipboard Markdown to rich text HTML!")


if __name__ == "__main__":
    main()
