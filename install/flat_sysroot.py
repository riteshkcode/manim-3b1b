#!/usr/bin/env python3
"""Download a flat list of Ubuntu jammy dev packages into $SYSROOT.

No dependency recursion: only the packages that carry the headers and
pkg-config files needed to compile manimpango.
"""
import gzip
import os
import subprocess
import sys
import urllib.request

ARCH = "amd64"
MIRROR = "http://azure.archive.ubuntu.com/ubuntu"
SUITES = ["jammy", "jammy-updates"]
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


def main():
    index = load_index()
    print("index size", len(index))
    os.makedirs(DEBDIR, exist_ok=True)
    os.makedirs(SYSROOT, exist_ok=True)
    missing = []
    done = 0
    for name in sys.argv[1:]:
        f = index.get(name)
        if not f:
            missing.append(name)
            continue
        fn = f.get("Filename")
        out = os.path.join(DEBDIR, os.path.basename(fn))
        if not os.path.exists(out):
            try:
                urllib.request.urlretrieve(MIRROR + "/" + fn, out)
            except Exception as exc:
                print("FAILED", name, exc)
                continue
        subprocess.run(["dpkg-deb", "-x", out, SYSROOT], check=False,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        done += 1
        print("ok", name)
    print("extracted", done, "missing:", missing)


if __name__ == "__main__":
    main()
