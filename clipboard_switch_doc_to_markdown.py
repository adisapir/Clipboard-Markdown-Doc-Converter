#!/usr/bin/env python3
import platform
import subprocess
import sys
import pyperclip
import html2text


def get_html_from_clipboard() -> str:
    """Extracts raw HTML string from the native OS clipboard if available."""
    os_name = platform.system()

    if os_name == "Darwin":  # macOS
        try:
            import AppKit
            board = AppKit.NSPasteboard.generalPasteboard()
            html_data = board.stringForType_("public.html")
            return html_data if html_data else ""
        except ImportError:
            print("Error: PyObjC is required on macOS. Run: pip install pyobjc-framework-Cocoa")
            sys.exit(1)

    elif os_name == "Windows":
        try:
            import win32clipboard
            win32clipboard.OpenClipboard()
            fmt = win32clipboard.RegisterClipboardFormat("HTML Format")
            if win32clipboard.IsClipboardFormatAvailable(fmt):
                data = win32clipboard.GetClipboardData(fmt)
                win32clipboard.CloseClipboard()
                
                # Extract actual HTML content between StartFragment and EndFragment markers
                html_str = data.decode("utf-8", errors="ignore")
                start_marker = "<!--StartFragment-->"
                end_marker = "<!--EndFragment-->"
                
                if start_marker in html_str and end_marker in html_str:
                    return html_str.split(start_marker)[1].split(end_marker)[0]
                return html_str
            win32clipboard.CloseClipboard()
            return ""
        except ImportError:
            print("Error: pywin32 is required on Windows. Run: pip install pywin32")
            sys.exit(1)

    elif os_name == "Linux":
        try:
            process = subprocess.Popen(
                ["xclip", "-selection", "clipboard", "-o", "-t", "text/html"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            stdout, _ = process.communicate()
            return stdout.decode("utf-8") if stdout else ""
        except FileNotFoundError:
            print("Error: 'xclip' is required on Linux. Install via your package manager (e.g., sudo apt install xclip).")
            sys.exit(1)

    else:
        print(f"Unsupported Operating System: {os_name}")
        sys.exit(1)


def main():
    # 1. Grab rich HTML from platform clipboard
    html_text = get_html_from_clipboard()

    if not html_text:
        print("No formatted/HTML rich text found on clipboard.")
        return

    # 2. Configure html2text parser
    h = html2text.HTML2Text()
    h.ignore_links = False
    h.ignore_images = False
    h.body_width = 0  # Prevents unnecessary line wrapping

    # 3. Convert HTML to Markdown
    markdown_output = h.handle(html_text).strip()

    # 4. Write resulting plain text Markdown back to clipboard
    pyperclip.copy(markdown_output)
    print("Successfully converted Rich Text clipboard to Markdown!")


if __name__ == "__main__":
    main()
