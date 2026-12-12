# JavaPack

猫ふわサーバーの Java版リソースパック。server.properties の `resource-pack` で、参加するときに 1 回だけ読み込ませる。

前は 3 つのパックを別々に送っていて、参加のたびに読み込みが何回も起きていた（赤い画面が何回も出る）。それを 1 つにまとめたもの。

## 中身（parts/）

| part | 中身 | 使うプラグイン |
| --- | --- | --- |
| `base` | 旧 CatPortalPack（スマホのアイテム、Clank、Vegas、Lounge）。pack.mcmeta と pack.png はここのもの | CatPortal・Clank・Vegas |
| `phone-gui` | 旧 CatPortalGUI（Java版のスマホ画面） | CatPortal 3.7.1〜 `java-gui.pack.server-pack: true` |
| `game` | 旧 GameUI（対戦のアイコンと画面）。Games の `resource-pack/make_pack.py` で作ったもの | Games 2.1.0〜 `resource-pack.server-pack: true` |
※baseにオリジナルitemのテクスチャを入れています。

どの part を入れるかは `pack.json` の `parts` で決める。Games を本番に出すときに `game` を足す。

## 作る

```
python build.py          # target/NekoFuwaPack-<version>.zip と SHA-1
python build.py --check  # 同じファイルが 2 つの part にないかだけ調べる
```

## 出す

1. `pack.json` の version を上げて push
2. 注釈付きタグ（`git tag -a --cleanup=verbatim v1.2.3 -m "JavaPack 1.2.3" -m "### 変わったこと ..."`）を push すると Release ができる
3. Release の `NekoFuwaPack.zip` を web の `/var/www/html/pack/` に置き、server.properties の `resource-pack-sha1` を Release に書いてある値にする（鯖を止めているときに）

変更履歴は CHANGELOG.md。
