"""assets/ と pack.mcmeta などを 1 つの zip にまとめる。

  python build.py            → 検証して target/<name>-<version>.zip と SHA-1
  python build.py --test     → 検証して testbuild/<name>-test.zip

- 検証で問題が見つかったら、一覧を出して zip を作らずに止まる
- pack.mcmeta の説明は pack.json の description にする
- 中身が同じなら毎回同じ zip になる（日付を固定、名前順）
"""
import hashlib
import json
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
ROOT_FILES = ("pack.mcmeta", "pack.png", "LICENSE-DotGothic16.txt")
VALID_PATH = re.compile(r"[a-z0-9_./-]+")


def collect():
    files = {name: os.path.join(ROOT, name) for name in ROOT_FILES}
    for dirpath, _, names in os.walk(os.path.join(ROOT, "assets")):
        for name in names:
            if name == ".gitkeep":
                continue
            full = os.path.join(dirpath, name)
            files[os.path.relpath(full, ROOT).replace(os.sep, "/")] = full
    return files


def load_conf():
    return json.load(open(os.path.join(ROOT, "pack.json"), encoding="utf-8"))


def references(node):
    if isinstance(node, list):
        for item in node:
            yield from references(item)
    elif isinstance(node, dict):
        for key, value in node.items():
            if key in ("model", "parent") and isinstance(value, str):
                yield "models", value, ".json"
            elif key == "file" and isinstance(value, str) and node.get("type") == "bitmap":
                yield "textures", value, ""
            elif key == "textures" and isinstance(value, dict):
                for texture in value.values():
                    if isinstance(texture, dict):
                        texture = texture.get("sprite", "#")
                    if not texture.startswith("#"):
                        yield "textures", texture, ".png"
            else:
                yield from references(value)


def duplicate_thresholds(node):
    if isinstance(node, list):
        for item in node:
            yield from duplicate_thresholds(item)
    elif isinstance(node, dict):
        entries = node.get("entries")
        if isinstance(entries, list):
            seen = set()
            for entry in entries:
                threshold = entry.get("threshold") if isinstance(entry, dict) else None
                if threshold is not None and threshold in seen:
                    yield threshold
                seen.add(threshold)
        for value in node.values():
            yield from duplicate_thresholds(value)


def validate(files):
    errors = []
    for rel, full in sorted(files.items()):
        if rel.startswith("assets/") and not VALID_PATH.fullmatch(rel):
            errors.append(f"{rel}: 名前に使えない文字があります（半角の小文字・数字・_ - . だけ）")
        if not rel.endswith((".json", ".mcmeta")):
            continue
        try:
            with open(full, encoding="utf-8-sig") as f:
                data = json.load(f)
        except ValueError as e:
            errors.append(f"{rel}: JSON の書き方が正しくありません（{e}）")
            continue
        parts = rel.split("/")
        if len(parts) < 4 or parts[2] not in ("items", "models", "font"):
            continue
        for folder, ref, ext in references(data):
            namespace, _, path = ref.rpartition(":")
            if namespace in ("", "minecraft"):
                continue
            target = f"assets/{namespace}/{folder}/{path}{ext}"
            if target not in files:
                errors.append(f"{rel}: {ref} がありません（{target}）")
        if parts[2] == "items":
            for threshold in duplicate_thresholds(data):
                errors.append(f"{rel}: threshold {threshold} が重複しています")
    return errors


def make_zip(conf, files, out):
    os.makedirs(os.path.dirname(out), exist_ok=True)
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
    return sha1


def main():
    test = sys.argv[1:] == ["--test"]
    if sys.argv[1:] and not test:
        sys.exit("使い方: python build.py [--test]")
    conf = load_conf()
    files = collect()
    errors = validate(files)
    if errors:
        print("\n".join(errors))
        sys.exit(f"検証: {len(errors)} 件の問題があるため、zip を作りませんでした")
    print("検証: 問題なし")
    if test:
        make_zip(conf, files, os.path.join(ROOT, "testbuild", f"{conf['name']}-test.zip"))
        return
    out = os.path.join(ROOT, "target", f"{conf['name']}-{conf['version']}.zip")
    sha1 = make_zip(conf, files, out)
    gh = os.environ.get("GITHUB_OUTPUT")
    if gh:
        with open(gh, "a", encoding="utf-8") as g:
            g.write(f"file={os.path.relpath(out, ROOT)}\nsha1={sha1}\nversion={conf['version']}\nname={conf['name']}\n")


if __name__ == "__main__":
    main()
