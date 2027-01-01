# 変更履歴

## 1.6.0

- ログインボーナスとクエストの新しい画面（四季と10種類の行事、管理画面）の絵を追加しました。LoginBonus 2.7.1・Quest 2.3.0 以降で使います。LoginBonus の `java-pack.seasonal` を `true` にすると表示されます。前の版の画面の絵も残しています。

## 1.5.1

- 職業の画面（`/job` と管理画面）の絵を `assets/joblevel` に追加しました。JobLevel 1.11.0 以降の `gui-pack.mode` を `merged` にすると、共通パックだけで表示できます。

## 1.5.0

- ログインボーナスの画面を新しい絵に変え、今日の分が緑になる背景（`day_1`〜`day_7`）を追加しました。月間のマスの位置が変わるので、LoginBonus 2.4.0 以降と組み合わせてください。

## 1.4.1

- ログインボーナスの全素材を専用の `assets/loginbonus` に移しました。LoginBonus 2.2.2 以降と組み合わせてください。

## 1.4.0

- ログインボーナスのチェスト背景、受取済みと空欄のアイコンを共通パックに追加しました。LoginBonus の `java-pack.mode` を `merged` にすると共通パックだけで表示できます。

## 1.0.0

- CatPortalPack（base）と CatPortalGUI（phone-gui）を 1 つのパックにまとめた。参加時の読み込みが 1 回になる
- 対戦の GameUI（game）も parts に入れたが、Games が本番に出るまでは `pack.json` の parts に入れない
