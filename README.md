# JavaPack

猫ふわサーバーの Java版リソースパック。server.properties の `resource-pack` で、参加するときに 1 回だけ読み込ませる。

前は 3 つのパックを別々に送っていて、参加のたびに読み込みが何回も起きていた（赤い画面が何回も出る）。それを 1 つにまとめたもの。

## 中身

リポジトリの直下がそのままリソースパックの形になっている。

| 場所 | 中身 | 使うプラグイン |
| --- | --- | --- |
| `assets/vegas` | Vegas と Lounge のモデルと画像 | Vegas |
| `assets/minecraft` | バニラのアイテムへの CustomModelData の割り当て、フォント、AdvancedEnchantments | Vegas・AdvancedEnchantments |
| `assets/space` | 文字の位置をずらすフォント | Vegas |
| `assets/custom` | 自作のテクスチャ | |
| `assets/loginbonus` | ログインボーナスのチェスト背景・受取済み・空欄アイコン | LoginBonus 2.2.2〜（四季と行事の画面は 2.7.1〜 `java-pack.seasonal: true`） |
| `assets/quest` | クエストのチェスト背景 | Quest 2.3.0〜（LoginBonus 2.7.1〜 と一緒に使う） |
| `assets/clank` | Clank | Clank |
| `assets/catportal` | スマホのアイテムと、Java版のスマホ画面 | CatPortal 3.7.1〜 `java-gui.pack.server-pack: true` |
| `assets/game` | 対戦のアイコンと画面。Games の `resource-pack/make_pack.py` で作ったもの | Games 2.1.0〜 `resource-pack.server-pack: true` |
| `assets/joblevel` | 職業の画面。JobLevel の `pack-src/build.py` で作ったもの | JobLevel 1.11.0〜 `gui-pack.mode: merged` |

## ログインボーナス

JavaPack 1.4.1 以降を共通パックに設定します。LoginBonus 2.2.2 以降を導入し、`plugins/LoginBonus/config.yml` の `java-pack.mode` を `merged` にします。再接続後、共通パックの読み込みに成功すると `/lb` に専用背景が表示されます。ログボ用の追加パックを個別に送る必要はありません。

## オリジナルのテクスチャを追加する場合
`assets/custom`に追加をお願いします。なお、cmdの定義はminecraft内部で行っていますので、そこから参照先を`custom`にしてもらう形で、custom内にjsonとpngを実装してください。`custom`以外は外部プラグインのテクスチャになっているため、基本変更しないようにお願いします。
なお、pushの際はやる前に必ず検証を行ってください。
ターミナルで`py build.py`（pythonPCに入れてね）でテスト用のリソパができます。
それをテスト鯖の`server.propertys`に反映させて、正常に動くか確認してください。
正常に動いた場合のみ、pushをお願いします。
（※catportalは`server.property`でのテクスチャ反映のみ検知しているため、ここに反映していないとどう頑張ってもスマホ画面は出ないです。なので`py build.py`してサバプロパティの反映が必要）

## 作る

```
python build.py         # target/NekoFuwaPack-<version>.zip と SHA-1
python build.py --test  # テスト用。testbuild/NekoFuwaPack-test.zip
```

## 出す

1. `pack.mcmeta` の description にある `v1.2.3` を上げて、main に push する。まだリリースしていないバージョンなら、タグと Release が自動でできる（説明は前のリリースからのコミットの一覧）
2. Release の `NekoFuwaPack.zip` を web の `/var/www/html/pack/` に置き、server.properties の `resource-pack-sha1` を Release に書いてある値にする（鯖を止めているときに）

変更履歴は CHANGELOG.md。
