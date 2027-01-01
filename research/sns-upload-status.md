# SNSアップロード状況（セッション共有用）

最終更新: 2026-12-30 03:26
※ アップロード作業を始める前に、必ず実アカウントの表示と `videos/youtube_upload_results.json` を再確認すること。数値が古い場合は本MDを更新してから作業すること。

## Instagram @oshikatsu_techo

- プロフィール表示: **投稿100件**（2026-12-27確認、グリッド実測でも100ユニークを確認。重複投稿なし）
- 在庫: `videos/` のmp4 100本（`videos/metadata.json` / `manifest.csv` と突合済み）→ **100/100投稿済み**
- 照合方法:
  1. プロフィールグリッドを全件スクロールし、リールURLを抽出（照合時点92件 → 追加投稿後に100件）
  2. グリッド画像のaltテキスト（キャプション）から記事URLのslugを特定（最終83件）
  3. altが空の17件は、リール詳細で先頭フレーム（タイトル画面）をスクリーンショットして特定
  - 照合スクリーンショット10枚（`oshi-check-<リールコード>.png`）は `cache/instagram-check-screenshots/` に保存済み（R:\Tempの作業コピーから退避。R:\Temp\opencode\oshi-ig のmp4コピーはC正本と同一ハッシュの使い捨てコピーのため退避不要）
- アップロード順序はマニフェスト番号の昇順で、グリッドはその逆順（新しい順）に並ぶ

### altなし17件の対応（リールコード → マニフェスト番号 / slug）

新しい順（A群）:
- DhaXWiVhDEH → 100 ticket-waiting-period（スクリーンショットで確認）
- DhaXPi0Bpzk → 99 ticket-resale-trade（連続順序からの特定）
- DhaXIGKMwQO → 98 ticket-electronic-vs-paper（連続順序からの特定）

B群（80〜69の範囲）:
- DhaRZ6ktrMA → 80 venue-types-and-seating-explained（スクリーンショット）
- DhaRMx-gVk1 → 79 trip-cost-breakdown-explained（スクリーンショット）
- DhaQrrHhMmy → 78 ticket-reception-types-explained（スクリーンショット）
- DhaQanoRdIk → 77 ticket-faq（スクリーンショット）
- DhaP8gRhLGV → 76 seasonal-rhythm-of-fan-activity（スクリーンショット）
- DhaPVjlOX_J → 73 first-venue-day-flow（スクリーンショット）
- DhaPOLqNdVm → 72 enjoy-goods-long-term（スクリーンショット）
- DhaO6NDBsKZ → 69 winner-email-safety-checklist（スクリーンショット）

C群（30〜25）:
- DhQiBowMSVc → 30 year-end-review-checklist（連続順序からの特定）
- DhQh8NGA4rl → 29 venue-rules-checklist（連続順序からの特定）
- DhQh2xbhMlZ → 28 venue-access-checklist（連続順序からの特定）
- DhQhxtHt1nf → 27 trip-planning-checklist（連続順序からの特定）
- DhQhsoih5Ur → 26 ticket-resale-scam-checklist（連続順序からの特定）
- DhQhmonBqfH → 25 ticket-ordering-checklist（スクリーンショットで確認）

### 追加投稿8件（2026-12-27実施、重複なしを確認）

照合時点で未投稿だった8件を、キャプション（`metadata.json` の `instagram_caption`）付きで投稿した:

| no | video | タイトル | リールURL |
|---|---|---|---|
| 58 | 58-streaming-viewing-checklist.mp4 | 配信視聴の準備チェックリスト | https://www.instagram.com/reel/DhdEFWAhqZJ/ |
| 61 | 61-ticket-cancellation-checklist.mp4 | チケットのキャンセルと変更の確認チェックリスト | https://www.instagram.com/reel/DhdENewOfk3/ |
| 63 | 63-transport-hotel-compare-checklist.mp4 | 交通手段と宿の比較手順チェックリスト | https://www.instagram.com/reel/DhdEUZxht_s/ |
| 67 | 67-venue-meal-break-checklist.mp4 | 会場周辺の食事・休憩の段取りチェックリスト | https://www.instagram.com/reel/DhdEbjFtHP1/ |
| 70 | 70-yearly-ticket-schedule-checklist.mp4 | 年間の受付スケジュール管理チェックリスト | https://www.instagram.com/reel/DhdEjT6py5O/ |
| 71 | 71-before-starting-oshikatsu.mp4 | 推し活を始める前に考えておきたいこと | https://www.instagram.com/reel/DhdErINN7Fx/ |
| 74 | 74-goods-storage-types-compared.mp4 | グッズ収納アイテムのタイプ別の使い分け | https://www.instagram.com/reel/DhdEy6-hDd3/ |
| 75 | 75-oshi-katsu-glossary.mp4 | 推し活用語ミニ辞典 | https://www.instagram.com/reel/DhdE6jLMg8s/ |

### 重複を防ぐための手順（Instagram投稿セッション向け）

1. 全件投稿済みのため、再投稿・再アップロードは原則しない。必要な場合は投稿前にプロフィール表示件数とグリッド全件を再抽出し、本MDの対応表と照合してから行う
2. 投稿した場合は本MDにリールURLと日時を追記する
3. キャプションは `videos/metadata.json` の `instagram_caption` をそのまま使う
4. ブラウザのファイル選択で必要なmp4は `R:\Temp\opencode\oshi-ig\` へ一時コピーしてから使う（C: の正本は残す）。投稿時はタブをミュートにする

### 進捗ログ（Instagram）

- 2026-12-27: 照合完了（92/100投稿済み、未投稿8件を特定）
- 2026-12-27 22:52: 未投稿8件を追加投稿し100/100に。グリッド全件再抽出で100ユニーク・重複0を確認
- 2026-12-30: 新規20本（101〜120）の投稿完了をユーザー確認（120/120）

## YouTube @oshikatsu_techo

- **120/120投稿済み**（`videos/youtube_upload_results.json` 120件、2026-12-30確認。上級者向け機能の有効化でチャンネルの1日アップロード上限が引き上げられ、残り51本を一括アップロード完了）
- カスタムサムネイルはAPI権限エラー（403）のため未設定の動画がある。必要な場合はYouTube Studioから個別設定する
## TikTok @oshikatsu_techo

- **120/120投稿済み**（2026-12-30確認。旧100本=2026-12-22〜24投稿、新規20本=101〜120を2026-12-30にTikTok Studioから投稿し、Studio一覧で新規20タイトルの存在を確認）
- Studioヘッダーの件数表示は実数より遅れて追随する（2026-12-30朝は98→117→119件と増加し、ハードリロードでも119件のままだったが、プロフィール実測・Studio一覧は120件で全件公開を確認）。確認時はヘッダーではなく一覧の実測で行うこと
- 2026-12-25 17:52〜18:06にLoop Blogの動画20本が誤って当アカウントに投稿されていたがユーザー削除済み（2026-12-30に動画URL不可・プロフィールから消滅を確認）。再投稿しないこと
- TikTok APIトークン（`~/.config/social-upload/tiktok_token.json`）は @loopblog.telework 用であり、当アカウントへのAPI投稿には使えない（当アカウントはブラウザ手動投稿のみ）
## 動画インベントリ（2026-12-28）

- mp4 **120本**（1〜100は既存、101〜120は2026-12-22投稿の新規20記事分を2026-12-28生成）。`videos/manifest.csv` と `videos/metadata.json` は120件に更新済み
- 新規20本の番号対応: 101 acrylic-stand-case-compared / 102 blind-goods-trading-safety / 103 expedition-cost-average-pack-guide / 104 fan-gift-guide / 105 fanclub-fee-guide / 106 gacha-goods-budget-guide / 107 goods-distribution-changes / 108 graduation-announcement-coping / 109 itabag-types-compared / 110 male-fans-oshikatsu / 111 nuikatsu-introduction / 112 official-resale-growth / 113 oshi-activity-average-spending / 114 photo-goods-storage-types / 115 revival-lottery-production-seats / 116 ticket-face-authentication-qa / 117 ticket-price-rise-seat-choice / 118 ticket-scam-on-x-qa / 119 uchiwa-letter-guide / 120 working-adult-oshikatsu-balance-qa
- 新規20本のサムネイルは番号（No.表記）なしで生成（`_tools/make_thumbnails.py` のNo.描画を除去）。既存100枚のサムネイルは従来通り変更なし。動画本体には従来から番号描画なし
- アップロード状況の注意: Instagramは120/120投稿済み（2026-12-30ユーザー確認完了。新規20本=101〜120を含む）。YouTubeは `metadata.json` に新規20件が含まれており、一括スクリプト再実行時にresults.jsonでスキップ制御される

## 元旦挨拶動画（2027年1月1日用・作成済み／未投稿）

- `121-happy-new-year-2027.mp4`（36.9秒、720x1280）＋サムネイル `videos/thumbs/121-happy-new-year-2027.png`（1080x1920）を2026-12-31に作成。`_tools/make_newyear_video.py` で再生成可能。
- YouTube: **アップロード完了（2027-01-01、API）** https://youtu.be/ksrsyI1asCg （サムネイルもAPIで設定済み。`videos/youtube_upload_results.json` は121件）
- TikTok: **投稿完了（2027-01-01、手動）**。投稿後Studio一覧で「121件の投稿」、先頭に本動画（審査中・自分のみ表示）を確認。カバー画像も設定済み。当初Braveのログインが @loopblog.telework だったため投稿を止め、ユーザーが @oshikatsu_techo へログインし直してから投稿（アカウント取り違えなし）
- Instagram: **投稿完了（2027-01-01、手動リール）** https://www.instagram.com/oshikatsu_techo/reel/DhoEHNChFLy/ （プロフィールグリッド先頭で確認、カバー画像設定済み。シェア処理に約10分かかった）
- CTAは動画内に入れずキャプション側のみ: YouTube説明文=チャンネル登録、TikTok/Instagramキャプション=フォロー（`videos/metadata.json` 121件目に反映済み）。


## 新規記事分122〜131のアップロード（2027-01-01 完了）

- **YouTube: 131件すべてアップロード済み**（`videos/youtube_upload_results.json`）
- **TikTok: 122〜131 全10本投稿済み**（Studioコンテンツ一覧で131件を確認）
- **Instagram: 121〜131 全11本投稿済み・プロフィールグリッドで確認**（131=DhoU59-hleZ / 130=DhoUn_yBRGp / 129=DhoUeh9haHL / 128=DhoURWdpNN3 / 127=DhoUFUDBAxQ / 126=DhoTzMQOAjS / 125=DhoTi3PMN00 / 124=DhoSvYlh83b / 123=DhoSiCzB2Y_ / 122=DhoST_HOsHz / 121=DhoEHNChFLy）
- CTA: YouTube=チャンネル登録、TikTok/Instagram=「よければフォローお願いします。」で統一

## 動画内テキストの途切れ調査とYouTube説明文の修正（2027-01-01）

- **原因**: `_tools/make_short_videos.py` 362行目の `wrap_chars(item, 19)[:2]` で項目テキストが19文字×2行＝38文字で打ち切り、39文字目以降は描画されずに捨てられていた（音声ナレーションは全文を読むため、映像の字幕だけ途切れる）
- **影響範囲**: 全131本中 **54本** に38文字超の項目あり（途切れ項目の合計188、1本平均3.5項目）。新規122〜131は全10本が対象。最長は123の197文字（159文字が画面に出ない）
- **対応（動画の再制作なし）**: ユーザー選定によりYouTubeのみ対応。`_tools/update_youtube_descriptions.py` で54本の説明文に「▼動画内で表示しきれなかった本文（全文）」を追記し、API（`videos().update`・推し活手帳チャンネルをverify済み）で一括更新。**54/54成功**（記録: `videos/youtube_description_updates.json`、全文入り説明文: `videos/metadata.json` の `yt_description_full`）。129はAPI読み戻しで追記を確認済み
- Instagram/TikTok は手動キャプション編集が残るが、未実施（音声で全文読まれているため情報自体は欠けていない）
- 調査用スクリプト: `_tools/check_truncated_items.py`（記事単位）, `_tools/count_affected_videos.py`（動画単位）
- 今後の再発防止: 修正コードは未適用（`[:2]` のまま）。次回の動画生成時に折り返し行数の見直しが必要

## GitHub Pagesデプロイ失敗の修正（2027-01-01）

- **症状**: 2026-12-30〜01-01の5コミット連続で「pages build and deployment」が failure。サイトは最後の成功ビルド（`a04c33b` Fix Ninja AdMax tag format）のまま止まり、新規記事122〜131が404だった
- **原因**: `4eb50ae`（SEO: サイトマップ追加）の `sitemap.xml` 22行目 `{% assign static_pages = site.pages | where_exp: "p", "p.url == '/privacy/' or ..." %}`。**GitHub Pages の Jekyll 3.10 の `where_exp` は `or`/`and` 未対応**で `Expected end_of_string but found id` の構文エラー（Jekyll 4.x の `parse_binary_comparison` が追加されたのは後から）。エラー行「line 18」は frontmatter 4行を除いた本文行＝ファイル22行目
- **修正**: `for site.pages` + `if ... or ...`（コアLiquidの`if`は`or`対応済み）に置換して `0420978` でプッシュ → run 53079357121 が **success**（build ✓ deploy ✓）
- **確認**: 本番で新記事 `live/2026/12/31/seichi-junrei-guide.html`・`goods/2026/12/31/valentine-oshikatsu-gift-2027.html` とも HTTP 200、index.html に新記事リンク表示、sitemap.xml 200（139 URL）
- **注意**: `_config.yml` は `timezone: UTC` のため、`date: 2027-01-01 +0900` の記事のURL日付は **2026/12/31** になる（UTC換算）。以後の記事URL生成はこの規則に従う

## 新規10本の記事URL誤り修正（2027-01-01）

- `make_sns_metadata.py` のフォールバックが日付ハードコード（`2026/12/21`）のため、未デプロイ時に生成された新規10本（122〜131）の `article_url`・`yt_description`・`yt_description_full`・`instagram_caption` が404 URLになっていた（旧121本は全件正常・不一致0件を監査で確認）
- `_tools/fix_article_urls.py` で metadata.json 40箇所を修正し、YouTube のライブ説明文10本をAPIで差し替え（**10/10成功**、記録: `videos/youtube_url_fixes.json`）
- 検証: 監査スクリプトで不一致0件、129の説明文をAPI読み戻して `2026/12/31` を確認、記載URLがHTTP 200
- Instagram/TikTok の実投稿キャプションにURLは無い（手動入力の短文キャプション）ため影響なし
