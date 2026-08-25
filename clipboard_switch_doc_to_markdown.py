#!/usr/bin/env python3
import platform
import re
import subprocess
import sys
import pyperclip
import html2text

# Matches fenced/indented/inline code so we don't touch their contents below.
_FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
_INDENTED_CODE_RE = re.compile(r"(?:^(?:[ ]{4}|\t)[^\n]*\n?)+", re.MULTILINE)
_INLINE_CODE_RE = re.compile(r"`[^`\n]+`")

# A bare '<...>' that looks like an HTML tag/comment (e.g. a literal "<style>"
# that appeared as plain visible text on a copied page, not a real element).
_TAG_LIKE_RE = re.compile(r"<[!/a-zA-Z][^<>\n]{0,200}>")

# Genuine CommonMark autolinks -- leave these alone so they stay clickable.
_AUTOLINK_RE = re.compile(r"^<(?:[a-zA-Z][a-zA-Z0-9+.-]*://\S+|[^\s<>@]+@[^\s<>@]+\.[^\s<>@]+)>$")


def escape_stray_html_like_text(markdown_text: str) -> str:
    """Wraps stray '<...>' sequences in backticks so a later Markdown render
    doesn't reinterpret them as real HTML.

    html2text unescapes HTML entities (e.g. "&lt;style&gt;") back into plain
    literal text ("<style>") without protecting it. If that text is ever fed
    back into a Markdown renderer, an unmatched tag like a bare "<style>" can
    open a real element and swallow all following content until a closing
    tag turns up. Wrapping it in backticks keeps it visible, literal text.

    Skips anything already inside a fenced/indented code block or inline
    code span, and leaves genuine autolinks (<https://...>, <user@host>)
    untouched.
    """
    placeholders: list = []

    def stash(match: "re.Match[str]") -> str:
        placeholders.append(match.group(0))
        return f"\x00{len(placeholders) - 1}\x00"

    # Mask existing code so its contents are never touched below.
    masked = _FENCED_CODE_RE.sub(stash, markdown_text)
    masked = _INDENTED_CODE_RE.sub(stash, masked)
    masked = _INLINE_CODE_RE.sub(stash, masked)

    def wrap_tag_like(match: "re.Match[str]") -> str:
        token = match.group(0)
        return token if _AUTOLINK_RE.match(token) else f"`{token}`"

    masked = _TAG_LIKE_RE.sub(wrap_tag_like, masked)

    # Restore the stashed code verbatim.
    return re.sub(r"\x00(\d+)\x00", lambda m: placeholders[int(m.group(1))], masked)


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
    h.pad_tables = True  # Emit clean, aligned GFM pipe tables instead of minimal ones

    # 3. Convert HTML to Markdown
    markdown_output = h.handle(html_text).strip()

    # 3b. Defensively escape stray HTML-tag-like text so it can't be
    # reinterpreted as real markup by a later Markdown render.
    markdown_output = escape_stray_html_like_text(markdown_output)

    # 4. Write resulting plain text Markdown back to clipboard
    pyperclip.copy(markdown_output)
    print("Successfully converted Rich Text clipboard to Markdown!")


if __name__ == "__main__":
    main()
