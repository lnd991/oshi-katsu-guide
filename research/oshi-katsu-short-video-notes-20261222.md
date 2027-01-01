# 推し活ショート動画メモ（2026-12-22）

## 方針

- **推し活の動画はすべてショート動画（縦型 9:16）として制作する。**（2026-12-22 ユーザー指示）
- 配信先: YouTube / TikTok / Instagram。TikTok・Instagram は実ブラウザで手動投稿（AGENTS.md の運用に従う）。
- **CTA はプラットフォーム別に変える**: YouTube は「チャンネル登録」、TikTok・Instagram は「フォロー」を募集する内容にする。全プラットフォーム共通の「チャンネル登録」CTA は使わない（ナレーション・エンドカード・キャプションとも）。（2026-12-31 ユーザー指示）
- **サムネイルも必ず作る**: `videos\thumbs\` に 1080x1920 PNG（`_tools\make_thumbnails.py`）。（2026-12-31 ユーザー指示）
- 成果物は C: に保存する（R: は一時作業用）。例: `C:\Users\chi\Downloads\blog-videos\`

## サンプル: 初ライブの持ち物チェックリスト

- 元記事: `C:\Users\chi\Downloads\oshi-katsu-guide\_posts\2026-12-22-first-live-packing-checklist.md`
- 動画（32秒、720x1280、H.264 + AAC）:
  - 標準ナレーション: `C:\Users\chi\Downloads\blog-videos\oshi-katsu-first-live-sample.mp4`
  - 可愛い声版: `C:\Users\chi\Downloads\blog-videos\oshi-katsu-first-live-sample-cute.mp4`
  - ノイズ軽減版: `C:\Users\chi\Downloads\blog-videos\oshi-katsu-first-live-sample-cute-clean.mp4`
- 再生成用ファイル（同じフォルダ）:
  - `oshi-katsu-first-live-sample.filter.txt` … 映像の ffmpeg フィルタ定義
  - `oshi-katsu-first-live-sample-bgm.py` … BGM 生成スクリプト（Python + numpy）

## 動画の構成（6シーン）

1. タイトル（初ライブの持ち物 / チェックリスト）
2. 必ず必要なもの（チケット・身分証・スマホ・現金）
3. あると便利（モバイルバッテリー・小さめのバッグ・飲み物）
4. 当日朝のチェック（チケット再確認・開演時間・経路・服装）
5. 注意（公式案内の確認・転売チケット・撮影ルール）
6. エンディング（推し活手帳）

## 素材・設定

- 映像: ffmpeg の `drawtext` / `drawgrid` で生成（ffmpeg 9.1 full build）。
- フォント: Yu Gothic（`C:\Windows\Fonts\YuGothM.ttc` / `YuGothB.ttc`）。
- 配色（推し活手帳のデザイン）: paper `#fdf6e9` / ink `#4a3f33` / pink `#f2b8c6` / mint `#bfe3d0` / lavender `#d8cdf0` / yellow `#f5e3a8` / red `#d95d67`
- BGM: 自作のピアノ風アルペジオ（C→G→Am→F 進行、フェードイン/アウト付き、著作権フリー）。
- ナレーション: edge-tts `ja-JP-NanamiNeural`（rate +12%、pitch +30Hz が可愛い声版）。
- ナレーション配置（秒）: 0.3 / 4.2 / 10.2 / 15.6 / 21.2 / 26.0

## 再生成の手順（要点）

- 映像: `ffmpeg -f lavfi -i "color=#fdf6e9:s=720x1280:d=32:r=30" -/filter_complex filter.txt ...`
  - ffmpeg 9.1 では `-filter_complex_script` は廃止。`-/filter_complex <ファイル>` を使う。
- 音声ミックス: ナレーション mp3 6本 + BGM wav を `adelay` → `amix` → `alimiter` → `apad` で結合。
- 注意: フィルタスクリプトは UTF-8（BOMなし）。BOM があると ffmpeg が解析エラーになる。

## 使えないもの・注意点

- OpenCode API の画像・動画生成は**残高不足で使用不可**（2026-12-22 確認）。現在はローカルの ffmpeg で制作。
- VoxCPM2: ローカルの Python API / CLI のみ提供（クラウド API ではない）。モデル未導入。使う場合は `pip install voxcpm` + Hugging Face からモデル取得が必要。
- 縦型ショートの推奨: 9:16（720x1280 または 1080x1920）、YouTube Shorts は3分以内。
- BGM はナレーションより十分小さく（今回 music volume 0.22〜0.25）。
