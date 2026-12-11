"""parts/ の中から pack.json の parts に書いたものを 1 つの zip にまとめる。

  python build.py            → target/<name>-<version>.zip と SHA-1
  python build.py --check    → 作らずに、同じファイルが 2 つの part にないかだけ調べる

- pack.mcmeta と pack.png は parts/base のものを使い、説明は pack.json の description にする
- 同じパスのファイルが 2 つの part にあったら止まる
- 中身が同じなら毎回同じ zip になる（日付を固定、名前順）
"""
import hashlib
import json
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))


def collect(parts):
    owner = {}
    for part in parts:
        base = os.path.join(ROOT, "parts", part)
        if not os.path.isdir(base):
            sys.exit(f"parts/{part} がありません")
        for dirpath, _, files in os.walk(base):
            for f in files:
                full = os.path.join(dirpath, f)
                rel = os.path.relpath(full, base).replace(os.sep, "/")
                if part != "base" and rel in ("pack.mcmeta", "pack.png"):
                    continue
                if rel in owner:
                    sys.exit(f"同じファイルがあります: {rel}（parts/{owner[rel][0]} と parts/{part}）")
                owner[rel] = (part, full)
    if "pack.mcmeta" not in owner:
        sys.exit("parts/base/pack.mcmeta がありません")
    return owner


def main():
    conf = json.load(open(os.path.join(ROOT, "pack.json"), encoding="utf-8"))
    files = collect(conf["parts"])
    if "--check" in sys.argv:
        print(f"OK: {len(files)} ファイル（{', '.join(conf['parts'])}）")
        return
    os.makedirs(os.path.join(ROOT, "target"), exist_ok=True)
    out = os.path.join(ROOT, "target", f"{conf['name']}-{conf['version']}.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel in sorted(files, key=lambda r: (r != "pack.mcmeta", r)):
            data = open(files[rel][1], "rb").read()
            if rel == "pack.mcmeta":
                meta = json.loads(data.decode("utf-8-sig"))
                meta["pack"]["description"] = conf["description"]
                data = json.dumps(meta, ensure_ascii=False, indent=2).encode("utf-8")
            info = zipfile.ZipInfo(rel, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, data)
    sha1 = hashlib.sha1(open(out, "rb").read()).hexdigest()
    print(f"{os.path.relpath(out, ROOT)}: {len(files)} ファイル（{', '.join(conf['parts'])}）")
    print(f"SHA-1: {sha1}")
    gh = os.environ.get("GITHUB_OUTPUT")
    if gh:
        with open(gh, "a", encoding="utf-8") as g:
            g.write(f"file={os.path.relpath(out, ROOT)}\nsha1={sha1}\nversion={conf['version']}\nname={conf['name']}\n")


if __name__ == "__main__":
    main()
