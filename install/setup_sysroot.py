#!/usr/bin/env python3
"""Download Ubuntu jammy dev packages and extract into $SYSROOT.

Needed because manimpango (a manimgl dependency) has no Linux wheels and must
be compiled against pango headers, which are not installed and cannot be
installed with apt (no root, no package lists).
"""
import gzip
import os
import subprocess
import sys
import urllib.request

ARCH = "amd64"
MIRROR = "http://archive.ubuntu.com/ubuntu"
SUITES = ["jammy", "jammy-updates", "jammy-security"]
COMPS = ["main", "universe"]
CACHE = os.environ.get("CACHE_DIR", "/tmp/manim-apt") + "/Packages-{0}-{1}-{2}.gz"
SYSROOT = os.environ.get("SYSROOT", "/tmp/manim-sysroot")
DEBDIR = os.environ.get("DEBDIR", "/tmp/manim-debs")


def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return open(path, "rb").read()
    data = urllib.request.urlopen(url, timeout=120).read()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "wb").write(data)
    return data


def load_index():
    index = {}
    for suite in SUITES:
        for comp in COMPS:
            url = MIRROR + "/dists/" + suite + "/" + comp + "/binary-" + ARCH + "/Packages.gz"
            path = CACHE.format(suite, comp, ARCH)
            try:
                raw = fetch(url, path)
            except Exception as exc:
                print("skip", url, exc)
                continue
            txt = gzip.decompress(raw).decode("utf-8", "replace")
            for block in txt.split("\n\n"):
                fields = {}
                cur = None
                for line in block.split("\n"):
                    if line.startswith(" ") and cur:
                        fields[cur] += " " + line.strip()
                        continue
                    if ":" in line:
                        k, v = line.split(":", 1)
                        cur = k.strip()
                        fields[cur] = v.strip()
                name = fields.get("Package")
                if name and name not in index:
                    index[name] = fields
    return index


def deps_of(f):
    out = []
    for key in ("Depends", "Pre-Depends"):
        for d in f.get(key, "").split(","):
            d = d.strip()
            if not d:
                continue
            name = d.split("|")[0].strip().split(" ")[0].split("(")[0].strip()
            name = name.split(":")[0]
            if name:
                out.append(name)
    return out


def main():
    index = load_index()
    print("index size", len(index))
    targets = sys.argv[1:]
    seen = set()
    order = []

    def walk(name, depth=0):
        if name in seen or depth > 12:
            return
        if name not in index:
            print("MISSING", name)
            return
        seen.add(name)
        order.append(name)
        for dep in deps_of(index[name]):
            walk(dep, depth + 1)

    for t in targets:
        walk(t)
    print("total packages", len(order))
    os.makedirs(DEBDIR, exist_ok=True)
    os.makedirs(SYSROOT, exist_ok=True)
    fails = []
    for name in order:
        f = index[name]
        fn = f.get("Filename")
        if not fn:
            continue
        out = os.path.join(DEBDIR, os.path.basename(fn))
        if not os.path.exists(out):
            try:
                urllib.request.urlretrieve(MIRROR + "/" + fn, out)
            except Exception as exc:
                fails.append((name, str(exc)))
                continue
        subprocess.run(["dpkg-deb", "-x", out, SYSROOT], check=False)
    print("downloaded", len(order) - len(fails), "fails:", fails)


if __name__ == "__main__":
    main()
