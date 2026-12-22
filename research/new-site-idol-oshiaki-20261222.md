# 新サイト企画メモ: 推し活総合サイト（2026-12-22）

- 状態: 企画相談中（未決定）。LoopBlog（在宅ワーク）に続く複数サイト構想の1つ。
- 決まっていること: ルート（LoopBlog）から複数サイトを案内する方針。サイトデザインはLoopBlogと別物にする。

## コンセプト

「初心者が推し活を無理なく続けるための段取りガイド」型の総合サイト。ニュース速報の競合とは戦わない。

- 現場: 初ライブの持ち物、チケット申込手順の読み解き、遠征の移動と宿
- グッズ: 購入前確認、保管とディスプレイ、交換時の注意
- 記録: 参戦記録、写真・グッズの整理、投稿マナー
- 予算と安全: 予算管理を前面に出す（差別化ポイント）、転売・詐欺対策、公式と非公式の見分け

## 5基準評価（①広告 ②一次資料 ③持続 ④保守の軽さ ⑤経験不要）

①○（遠征の宿・交通、グッズ収納EC） ②○（公式発表・会場規定） ③◎ ④△ ⑤△（視聴・参戦で補える）

- 注意: 肖像・ロゴの無断使用は不可。未成年読者が多いため浪費を煽らない。

## デザイン3案（画像を design-candidates/ に保存済み）

- A. ペンライト・ナイト: 深紺ダーク×ネオン差し色。世界観重視。→ `oshi-A-penlight-night.jpg`
- B. 推し活手帳: クリーム紙×パステル。実用記事と相性が良い（一押し）。→ `oshi-B-techo-scrapbook.jpg`
- C. 推し活タイムズ: 新聞風。信頼感重視。→ `oshi-C-newspaper-board.jpg`

- 生成方法: Bing Image Creator（LoopSite実ブラウザで無料生成）。OpenCodeの画像APIは残高不足のため使用不可（2026-12-22確認）。

## SNSアカウント（2026-12-22登録）

| プラットフォーム | ハンドル | URL | 状態 |
|---|---|---|---|
| YouTube | @oshikatsu_techo | https://www.youtube.com/@oshikatsu_techo | チャンネル作成済み・アイコン/バナー/説明設定済み |
| Instagram | @oshikatsu_techo | https://www.instagram.com/oshikatsu_techo/ | アカウント・アイコン・自己紹介設定済み |
| TikTok | @oshikatsu_techo | https://www.tiktok.com/@oshikatsu_techo | アカウント・名前・自己紹介設定済み |

- 生成済み素材: `C:\Users\chi\Downloads\loop\design-candidates\`（techo-avatar-*.jpg、techo-banner-*.jpg、oshi-*-design 3案）
- 生成方法: Bing Image Creator（LoopSite実ブラウザ）。OpenCodeの画像APIは残高不足で使用不可。
- TikTokのユーザー名変更は新規アカウント直後はエラーになったが、時間を置いてユーザー自身が @oshikatsu_techo へ変更成功。

## 次の一手

1. ユーザーの推し・参戦経験の確認（特定グループ寄りに寄せるか）
2. 競合と検索需要の検証（申込手順・持ち物系クエリ）
3. A8等の広告案件棚卸し（宿・交通・収納）
4. 初回10記事の仮リスト作成

## 実装状況（2026-12-22）

- リポジトリ: https://github.com/lnd991/oshi-katsu-guide （公開・main）
- サイト: https://lnd991.github.io/oshi-katsu-guide/ （GitHub Pages + Jekyll、公開確認済み）
- デザイン: B案「推し活手帳」で実装。公式確認バッジはC案から流用。
- カテゴリ: ticket / live / goods / record / budget（_config.yml の `topics`。`categories` はJekyll内蔵と衝突するため使わない）
- ローカル: `C:\Users\chi\Downloads\oshi-katsu-guide`
- 初回記事2本（持ち物・チケット申込）をテンプレートとして公開済み。
- 記事数: 70本（ticket15 / live15 / goods15 / record12 / budget13）。重複なし・フロントマター検査PASS（`scripts/check-posts.cjs`）。
- 未実施: LoopBlog側からの案内リンク、サムネSVG生成、広告案件の棚卸し、SNSへの初回投稿。

