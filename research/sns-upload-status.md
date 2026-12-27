# SNSアップロード状況（セッション共有用）

最終更新: 2026-12-27 22:54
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

## YouTube @oshikatsu_techo

- **49/100投稿済み**（`videos/youtube_upload_results.json`、2026-12-27 22:52時点でも49件。最終記録: 48-monthly-expense-adjust-checklist）
- 別セッション／ユーザー側でアップロード進行中。`_tools/batch_upload_youtube.py` は同時実行しないこと（実行前にresults.jsonの件数を再確認し、増えていたらそれに追随する）
- `UPLOAD LIMIT EXCEEDED` / `QUOTA EXCEEDED` が出たら停止し、時間を置いてから再実行する（再実行時は投稿済み分を自動スキップ）

## TikTok @oshikatsu_techo

- 2026-12-27確認時、プロフィール動画グリッドの読み込み分に動画リンク16件を表示（総数は未計数）
- 投稿前にプロフィールで総数を再確認し、本MDを更新すること
