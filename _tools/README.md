# ショート動画 生成ツール

`make_short_videos.py` … `_posts/*.md` から縦型ショート動画（9:16）を生成する。

## 必要なもの

- ffmpeg / ffprobe（PATH上。フィルタスクリプト読み込みに `-/filter_complex` を使うため ffmpeg 7+ 推奨）
- edge-tts（`C:\Users\chi\.local\bin\edge-tts.exe`）
- Python（numpy / scipy が入った仮想環境。現在は OpenMontage の venv を使用）

## 実行

```powershell
& "C:\Users\chi\Downloads\OpenMontage\.venv\Scripts\python.exe" "_tools\make_short_videos.py" --limit 2   # お試し
& "C:\Users\chi\Downloads\OpenMontage\.venv\Scripts\python.exe" "_tools\make_short_videos.py" --all       # 全記事
```

- 出力先: `C:\Users\chi\Downloads\oshi-katsu-guide\videos\`（`manifest.csv` に動画と記事の対応を記録）
- 作業用: `C:\Users\chi\Downloads\oshi-katsu-guide\cache\oshi_batch\`（一時。消えても再生成可能）
- 既存の mp3 / BGM wav は再利用される（再実行は速い）

## バリエーション

- 背景テーマ 6種: techo / night / mint / lavender / paper / sakura（記事順にローテーション）
- BGM 6種: コード進行・テンポ・オクターブ・エコーを変えたピアノ風アルペジオ（自動作曲）
- ナレーション 6種: edge-tts の日本語音声（Nanami を中心に、rate / pitch を変える。Keita も1パターン）
- 動画ごとに `i % 6` と `(i*5+2) % 6` を組み合わせるので、30本で背景とBGMの組み合わせが重複しない

## 構成

- 6シーン: タイトル → 記事の見出し（最大3つ）→ エンディング
- 縦型 720x1280 / 30fps / H.264 + AAC
- ナレーションは edge-tts でシーンごとに生成し、シーン開始 +0.3秒に配置
- フォント: Yu Gothic（`C:\Windows\Fonts\YuGothM.ttc` / `YuGothB.ttc`）
- 推し活の動画はすべてショート動画（縦型9:16）とする方針

## CTA（プラットフォーム別の呼びかけ）

- **YouTube向け: 「チャンネル登録」を募集する**（yt_description など）
- **TikTok向け: 「フォロー」を募集する**（tiktok_caption など）
- **Instagram向け: 「フォロー」を募集する**（instagram_caption など）
- 全プラットフォーム共通で「チャンネル登録」を募る形にしない。動画のナレーション・エンドカード・キャプションでこの使い分けを守る。（2026-12-31 ユーザー指示）

## 注意

- フィルタスクリプトは UTF-8（BOMなし）で書く。BOM があると ffmpeg が解析エラーになる。
- フィルタ内のテキストは `'` `\` `%` `[` `]` `:` `,` `;` を全角に置換してから埋め込む（`sanitize()`）。半角の `:` はフィルタ解析エラーの原因になる。
- OpenCode API の画像・動画生成は残高不足で使用不可（2026-12-22 確認）。ローカル ffmpeg で生成している。

## 記事フォーマット

- 記事は6タイプをローテーションする: checklist / guide / compare / essay / glossary / template（`format:` frontmatter）。ルールは `C:\Users\chi\Downloads\loop-platform\ops\prompts\02-draft.md` に記載。
- 動画テンプレは現在 checklist 前提（`## 見出し` + 箇条書き → 1シーン）。他タイプの記事が増えたら `make_short_videos.py` に format 別レイアウトを追加する（例: essay は1シーン1文、compare は左右の比較カード）。


## サムネイル

`make_thumbnails.py` … 既存の動画（`videos\*.mp4`）に対応するサムネイル（1080x1920 PNG）を `thumbs\` に生成する。

```powershell
& "C:\Users\chi\Downloads\OpenMontage\.venv\Scripts\python.exe" "_tools\make_thumbnails.py"
```

- 背景テーマ6種 × レイアウト6種（中央テープ / 大きなNo. / 上部バンド / サイドバー / 下部ブロック / テープ重ね）を組み合わせ、動画ごとに見た目が変わる
- ファイル名は動画と同じ（例: `01-after-show-departure-checklist.png`）
- `make_short_videos.py` を import して記事パース・テーマ・drawtext を共通利用する

