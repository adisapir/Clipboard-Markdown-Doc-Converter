#!/usr/bin/env python3
import platform
import subprocess
import sys
import markdown
import pyperclip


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

    # 2. Convert Markdown to HTML
    html_output = markdown.markdown(md_text, extensions=["extra", "codehilite", "tables"])

    # 3. Push HTML flavor to platform-specific pasteboard
    set_html_clipboard(html_output)
    print("Successfully converted clipboard Markdown to rich text HTML!")


if __name__ == "__main__":
    main()
