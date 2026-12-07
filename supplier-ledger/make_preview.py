"""Copy the built site into a preview folder with relative links, for hosts that serve under a path prefix.

Usage: python make_preview.py site preview
"""
import os, re, shutil, sys

src, dst = sys.argv[1], sys.argv[2]
if os.path.exists(dst):
    shutil.rmtree(dst)
shutil.copytree(src, dst)
for root, _, files in os.walk(dst):
    for f in files:
        if not f.endswith(".html"):
            continue
        fn = os.path.join(root, f)
        depth = os.path.relpath(root, dst).count(os.sep) + (0 if os.path.relpath(root, dst) == "." else 1)
        up = "../" * depth or "./"

        def fix(m):
            attr, path = m.group(1), m.group(2)
            if path.startswith("//"):
                return m.group(0)
            rel = up + path.lstrip("/")
            if rel.endswith("/"):
                rel += "index.html"
            return f'{attr}="{rel}"'
        h = open(fn).read()
        h = re.sub(r'(href|src)="(/[^"]*)"', fix, h)
        open(fn, "w").write(h)
print("preview ready", dst)
