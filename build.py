"""assets/ と pack.mcmeta などを 1 つの zip にまとめる。

  python build.py            → target/<name>-<version>.zip と SHA-1

- pack.mcmeta の説明は pack.json の description にする
- 中身が同じなら毎回同じ zip になる（日付を固定、名前順）
"""
import hashlib
import json
import os
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
ROOT_FILES = ("pack.mcmeta", "pack.png", "LICENSE-DotGothic16.txt")


def collect():
    files = {name: os.path.join(ROOT, name) for name in ROOT_FILES}
    for dirpath, _, names in os.walk(os.path.join(ROOT, "assets")):
        for name in names:
            if name == ".gitkeep":
                continue
            full = os.path.join(dirpath, name)
            files[os.path.relpath(full, ROOT).replace(os.sep, "/")] = full
    return files


def main():
    conf = json.load(open(os.path.join(ROOT, "pack.json"), encoding="utf-8"))
    files = collect()
    os.makedirs(os.path.join(ROOT, "target"), exist_ok=True)
    out = os.path.join(ROOT, "target", f"{conf['name']}-{conf['version']}.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel in sorted(files, key=lambda r: (r != "pack.mcmeta", r)):
            data = open(files[rel], "rb").read()
            if rel == "pack.mcmeta":
                meta = json.loads(data.decode("utf-8-sig"))
                meta["pack"]["description"] = conf["description"]
                data = json.dumps(meta, ensure_ascii=False, indent=2).encode("utf-8")
            info = zipfile.ZipInfo(rel, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, data)
    sha1 = hashlib.sha1(open(out, "rb").read()).hexdigest()
    print(f"{os.path.relpath(out, ROOT)}: {len(files)} ファイル")
    print(f"SHA-1: {sha1}")
    gh = os.environ.get("GITHUB_OUTPUT")
    if gh:
        with open(gh, "a", encoding="utf-8") as g:
            g.write(f"file={os.path.relpath(out, ROOT)}\nsha1={sha1}\nversion={conf['version']}\nname={conf['name']}\n")


if __name__ == "__main__":
    main()
