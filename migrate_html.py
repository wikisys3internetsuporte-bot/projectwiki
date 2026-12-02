#!/usr/bin/env python3
"""Convert HTML files exported from Google Sites into Markdown files under docs/imported_html.

This script:
- Searches the folders 'WIKI - SYS3 INTERNET/PUBLISHED' and 'WIKI - SYS3 INTERNET/DRAFT' for .html files
- Extracts the <body> content, strips script/style tags, and converts HTML to Markdown using markdownify
- Writes each file as docs/imported_html/<basename>.md with a top-level H1 containing the original filename
"""
import os
from bs4 import BeautifulSoup
from markdownify import markdownify as md

SRC_DIRS = ['WIKI - SYS3 INTERNET/PUBLISHED', 'WIKI - SYS3 INTERNET/DRAFT']
OUT_DIR = 'docs/imported_html'


def ensure_out():
    os.makedirs(OUT_DIR, exist_ok=True)


def convert_file(path, out_dir=OUT_DIR):
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            html = f.read()
    except Exception:
        return False, 'read-failed'

    soup = BeautifulSoup(html, 'html5lib')

    # Remove script and style tags
    for tag in soup(['script', 'style']):
        tag.decompose()

    # Prefer body if present
    body = soup.body
    content_html = body.decode_contents() if body else soup.decode()

    # Convert to markdown
    try:
        md_text = md(content_html, heading_style='ATX')
    except Exception:
        return False, 'convert-failed'

    # Prepare output file
    base = os.path.splitext(os.path.basename(path))[0]
    safe_base = base.replace('/', '-').replace('\\', '-')
    out_path = os.path.join(out_dir, safe_base + '.md')

    # Write with a top H1
    try:
        with open(out_path, 'w', encoding='utf-8') as out:
            out.write(f'# {base}\n\n')
            out.write(md_text)
    except Exception:
        return False, 'write-failed'

    return True, out_path


def main():
    ensure_out()
    total = 0
    converted = 0
    for d in SRC_DIRS:
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.lower().endswith('.html'):
                continue
            total += 1
            path = os.path.join(d, fn)
            ok, info = convert_file(path)
            if ok:
                converted += 1
                print('OK', path, '->', info)
            else:
                print('ERR', path, info)

    print(f'Converted {converted}/{total} files to {OUT_DIR}')


if __name__ == '__main__':
    main()
