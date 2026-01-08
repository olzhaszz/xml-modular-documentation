#!/usr/bin/env python3
"""Simple builder: merges xml/topics into build/merged.xml (demo)."""
import glob, os

def main():
    os.makedirs("build", exist_ok=True)
    paths = sorted(glob.glob(os.path.join("xml","topics","*.xml")))
    out_path = os.path.join("build","merged.xml")

    with open(out_path, "w", encoding="utf-8") as out:
        out.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        out.write("<bundle>\n")
        for p in paths:
            txt = open(p, "r", encoding="utf-8").read()
            txt = txt.replace('<?xml version="1.0" encoding="UTF-8"?>','').strip()
            out.write(f"  <!-- {os.path.basename(p)} -->\n")
            out.write("  " + txt.replace("\n","\n  ") + "\n")
        out.write("</bundle>\n")

    print("Built:", out_path)

if __name__ == "__main__":
    main()
