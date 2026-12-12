#!/usr/bin/env python3
"""Write the page as the Claude artifact preview wants it (no doctype, html, head or body tags).

Usage: python3 tools/artifact-page.py > /tmp/artifact.html
Then publish that file to the preview artifact with hd/ and frames/ as supporting files.
"""
import pathlib, re, sys

s = (pathlib.Path(__file__).resolve().parent.parent / 'index.html').read_text()
head = s[s.index('<head>') + 6:s.index('</head>')]
body = s[s.index('<body>') + 6:s.rindex('</body>')]
head = re.sub(r'<meta charset[^>]*>\s*|<meta name="viewport"[^>]*>\s*', '', head)
head = re.sub(r'<style>\s*/\* Base reset.*?</style>\s*', '', head, flags=re.S)
title = re.search(r'<title>.*?</title>\s*', head).group(0)
head = head.replace(title, '')
sys.stdout.write(title + '<meta name="claude:viewport-fit-sides" content="cover">\n' + head.strip() + '\n\n' + body.strip() + '\n')
