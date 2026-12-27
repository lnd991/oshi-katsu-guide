# 広告の記録

このファイルは、_posts の front matter（affiliate_link）で使用している広告リンクの正本です。
`scripts/check-posts.cjs` は、ここに記録のない affiliate_link を拒否します。
リンクを追加・変更したら、先にこのファイルへ記録してください。

## 使用中のプログラム

| 広告主 | プログラム | トラッキングID | 形式 | 備考 |
| --- | --- | --- | --- | --- |
| Amazon | Amazonアソシエイト | `oshikatsu-guide-22` | 商品検索結果ページへのリンク | 特定商品の推奨はしない。2026-12-22 にサイト登録と専用トラッキングIDの発行を確認済み。キーワードは記事ごとに最適化（対応表は `scripts/optimize-ads.cjs` が正）。2026-12-28 に楽天市場・ヤフーショッピングへ置き換え、Amazon 比率を低下 |
| 楽天市場 | 楽天アフィリエイト | 計測ID 未発行（リンク生成時のサイト登録済み） | 商品検索結果ページへのテキストリンク | 2026-12-28 にサイト登録確認済み（ユーザー手動）。カテゴリ既定リンクを5種類生成（ticket/live/goods/record/budget） |
| Yahoo!ショッピング | Yahoo!ショッピングアフィリエイト | 計測ID 未発行 | 商品検索結果ページへのテキストリンク | 2026-12-28 にサイト登録済み（chi-kun-003、未承認）。リンク生成後、Amazon から順次置き換え予定 |
| サプライズボックス | A8.net `s00000022246002`（新規定期購入 税抜10%） | テキスト素材001 | テキストリンク | 提携完了（2026-12-22）。配置先: `goods-buying-checklist` |
| Cherish Palette | A8.net `s00000013963005`（購入800円） | テキスト素材001 | テキストリンク | 提携完了（2026-12-22）。配置先: `badge-acrylic-organize-checklist`。しまうまプラス承認後は差し替えを検討 |
| オリジナルファクトリー | A8.net `s00000025971001`（購入11%） | テキスト素材001 | テキストリンク | 提携完了（2026-12-22）。配置先: `goods-online-ordering-checklist` |

- リンク属性: `rel="sponsored nofollow noopener"`, `target="_blank"`, `data-affiliate="1"`、`data-ad-name`（広告主）、`data-ad-position`（`top`/`bottom`）、`data-ad-category`（`_layouts/post.html`）
- 表示ラベル: `広告 (PR)`、広告主名
- 記事冒頭に「この記事にはアフィリエイト広告を含みます。」とテキストCTAストリップ（top）、末尾にCTAカード（bottom）を表示（1記事2接点。`_layouts/post.html`、`page.affiliate` 時）
- CTA文言: カテゴリ別既定（ticket/live/goods/record/budget）。A8記事は `affiliate_cta` で個別指定
- 計測: GA4イベント `affiliate_click`（`ad_name` / `ad_position` / `ad_category` / `page_path`、`_layouts/default.html`）。クリックは成果ではない

## 記録済みリンク（A8.net・逐語記録）

`scripts/check-posts.cjs` は A8 リンクがこの節に逐語で記録されていることを必須とする。

- サプライズボックス（`goods-buying-checklist`）: https://px.a8.net/svt/ejp?a8mat=4BIWSN+84BVKQ+4RNG+BWVTE
- Cherish Palette（`badge-acrylic-organize-checklist`）: https://px.a8.net/svt/ejp?a8mat=4BIWSN+8CNY1M+2ZQM+TRVYQ
- オリジナルファクトリー（`goods-online-ordering-checklist`）: https://px.a8.net/svt/ejp?a8mat=4BIWSN+84XB6I+5KE6+5YJRM

## 記録済みリンク（楽天市場・逐語記録）

`scripts/check-posts.cjs` は楽天リンクがこの節に逐語で記録されていることを必須とする。

- ticket（チケットケース）: https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2583%2581%25E3%2582%25B1%25E3%2583%2583%25E3%2583%2588%25E3%2582%25B1%25E3%2583%25BC%25E3%2582%25B9%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9
- live（モバイルバッテリー）: https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2583%25A2%25E3%2583%2590%25E3%2582%25A4%25E3%2583%25AB%25E3%2583%2590%25E3%2583%2583%25E3%2583%2586%25E3%2583%25AA%25E3%2583%25BC%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9
- goods（缶バッジ 収納）: https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E7%25BC%25B6%25E3%2583%2590%25E3%2583%2583%25E3%2582%25B8%2520%25E5%258F%258E%25E7%25B4%258D%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9
- record（手帳）: https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E6%2589%258B%25E5%25B8%25B3%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9
- budget（家計簿）: https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E5%25AE%25B6%25E8%25A8%2588%25E7%25B0%25BF%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9

## 記録済みリンク（カテゴリ既定・旧例）

Amazon リンクは記事ごとにキーワードを最適化しているため、以下はカテゴリ既定の旧例。現行の全リンクは各記事の front matter と `scripts/optimize-ads.cjs` の対応表が正本で、検査は検索URL形式＋タグ一致で検証する。

- ticket: https://www.amazon.co.jp/s?k=%E6%8E%A8%E3%81%97%E6%B4%BB%20%E3%83%81%E3%82%B1%E3%83%83%E3%83%88%E3%82%B1%E3%83%BC%E3%82%B9&tag=oshikatsu-guide-22
- live: https://www.amazon.co.jp/s?k=%E3%83%A9%E3%82%A4%E3%83%96%20%E6%8C%81%E3%81%A1%E7%89%A9%20%E3%82%B0%E3%83%83%E3%82%BA&tag=oshikatsu-guide-22
- goods: https://www.amazon.co.jp/s?k=%E6%8E%A8%E3%81%97%E6%B4%BB%20%E3%82%B0%E3%83%83%E3%82%BA%20%E5%8F%8E%E7%B4%8D&tag=oshikatsu-guide-22
- record: https://www.amazon.co.jp/s?k=%E6%8E%A8%E3%81%97%E6%B4%BB%20%E8%A8%98%E9%8C%B2%20%E3%83%8E%E3%83%BC%E3%83%88&tag=oshikatsu-guide-22
- budget: https://www.amazon.co.jp/s?k=%E5%AE%B6%E8%A8%88%E7%B0%BF%20%E3%82%A2%E3%83%97%E3%83%AA&tag=oshikatsu-guide-22

## 記録済みリンク（記事単位）

- 缶バッジ 収納: https://www.amazon.co.jp/s?k=%E7%BC%B6%E3%83%90%E3%83%83%E3%82%B8%20%E5%8F%8E%E7%B4%8D&tag=oshikatsu-guide-22
- ぬいぐるみ 収納: https://www.amazon.co.jp/s?k=%E3%81%AC%E3%81%84%E3%81%90%E3%82%8B%E3%81%BF%20%E5%8F%8E%E7%B4%8D&tag=oshikatsu-guide-22
- タペストリー 収納: https://www.amazon.co.jp/s?k=%E3%82%BF%E3%83%9A%E3%82%B9%E3%83%88%E3%83%AA%E3%83%BC%20%E5%8F%8E%E7%B4%8D&tag=oshikatsu-guide-22
- フィギュア ディスプレイ: https://www.amazon.co.jp/s?k=%E3%83%95%E3%82%A3%E3%82%AE%E3%83%A5%E3%82%A2%20%E3%83%87%E3%82%A3%E3%82%B9%E3%83%97%E3%83%AC%E3%82%A4&tag=oshikatsu-guide-22
- 収納ボックス: https://www.amazon.co.jp/s?k=%E5%8F%8E%E7%B4%8D%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9&tag=oshikatsu-guide-22
- キャリーケース: https://www.amazon.co.jp/s?k=%E3%82%AD%E3%83%A3%E3%83%AA%E3%83%BC%E3%82%B1%E3%83%BC%E3%82%B9&tag=oshikatsu-guide-22
- 外付けHDD: https://www.amazon.co.jp/s?k=%E5%A4%96%E4%BB%98%E3%81%91HDD&tag=oshikatsu-guide-22
- 写真 整理 アルバム: https://www.amazon.co.jp/s?k=%E5%86%99%E7%9C%9F%20%E6%95%B4%E7%90%86%20%E3%82%A2%E3%83%AB%E3%83%90%E3%83%A0&tag=oshikatsu-guide-22
- ライブ 持ち物: https://www.amazon.co.jp/s?k=%E3%83%A9%E3%82%A4%E3%83%96%20%E6%8C%81%E3%81%A1%E7%89%A9&tag=oshikatsu-guide-22
- レインコート: https://www.amazon.co.jp/s?k=%E3%83%AC%E3%82%A4%E3%83%B3%E3%82%B3%E3%83%BC%E3%83%88&tag=oshikatsu-guide-22
- 冷却グッズ: https://www.amazon.co.jp/s?k=%E5%86%B7%E5%8D%B4%E3%82%B0%E3%83%83%E3%82%BA&tag=oshikatsu-guide-22
- モバイルバッテリー: https://www.amazon.co.jp/s?k=%E3%83%A2%E3%83%90%E3%82%A4%E3%83%AB%E3%83%90%E3%83%83%E3%83%86%E3%83%AA%E3%83%BC&tag=oshikatsu-guide-22
- 電子チケット: https://www.amazon.co.jp/s?k=%E9%9B%BB%E5%AD%90%E3%83%81%E3%82%B1%E3%83%83%E3%83%88&tag=oshikatsu-guide-22
- チケット 転売: https://www.amazon.co.jp/s?k=%E3%83%81%E3%82%B1%E3%83%83%E3%83%88%20%E8%BB%A2%E5%A3%B2&tag=oshikatsu-guide-22
- 貯金箱: https://www.amazon.co.jp/s?k=%E8%B2%AF%E9%87%91%E7%AE%B1&tag=oshikatsu-guide-22

## 外部ネットワークの登録状況

- Amazon アソシエイト: 2026-12-22 に https://lnd991.github.io/oshi-katsu-guide をウェブサイトリストへ追加登録済み。同日、専用トラッキングID `oshikatsu-guide-22` を発行し、全70記事のリンクを差し替えた（Loop Blog は `loopbg-22` のまま）。2026-12-23、SNS（Instagram / YouTube / TikTok の @oshikatsu_techo）もウェブサイトリストへ追加し、更新を確定した。
- A8.net: 2026-12-22 に「推し活手帳」を副サイトとして登録済み（メディアID a26120191304、カテゴリ: エンターテイメント、集客方法: SEO）。登録完了画面を確認。
- A8.net 提携状況（2026-12-25 再確認）: 提携完了（即時提携）= スペースマーケット、サプライズボックス、オリジナルファクトリー、Cherish Palette。提携申請中（審査待ち、2026-12-25 時点でも申請中のまま）= しまうまプラス、バンドルカード、JUSTY、チケットサークル、Qubii、NOL World。提携完了3プログラムのテキストリンクを適合記事3本へ配置し、掲載URL提出も完了。審査待ちプログラムは承認後に適合記事へ配置する（候補: しまうまプラス→缶バッジ・アクリル記事、JUSTY→グッズ手放し記事、バンドルカード→支払い方法記事、Qubii→記録バックアップ記事）。
- 忍者AdMax（shinobi.jp）: 2026-12-25 にサイト「推し活手帳」を登録し、広告枠ID 1248192（PC 300x250、カテゴリ: エンターテイメント）を新規作成・配信中。専用タグを記事末尾に1枠配置。「オーバーレイ広告を表示する」はOFF、「アダルト・出会い等の広告を表示しない」はONの設定を保存済み。広告タグ：`https://adm.shinobi.jp/s/0af1a2107d5f5560ed97d383c67b75b6`。成人向け広告の表示リスクは公式FAQ上排除できないため、表示確認で成人向け等を確認した場合は即撤去する。

## 情報登録（法定・審査必須ページ、2026-12-25 作成）

アフィリエイト広告掲載およびA8提携審査に必要な情報を登録・公開した。

- プライバシーポリシー：`/privacy/`（GA4・アフィリエイトCookie・第三者配信（忍者AdMax）の開示を含む）
- 特定商取引法に基づく表記：`/special-commercial-law/`（直接販売を行わない旨、アフィリエイトリンクの注意を含む）
- 運営者情報・お問い合わせ：`/contact/`（運営者、メール連絡先、広告掲載に関するご案内）
- フッター（`_layouts/default.html`）から3ページへリンク。各ページに `layout: default` を適用しサイトデザインに統一。


## 注意

- Amazon アソシエイトのトラッキングIDはサイト登録単位で管理される。登録サイト外でのリンク使用は運営規約違反になり得るため、サイト追加時は必ず管理画面へ登録する。
- A8.net などの他ネットワークを使う場合は、oshi-katsu-guide のサイト登録・提携申請・掲載URL提出が必要。完了するまでリンクを追加しない。
- 本文で特定商品・サービスを推奨する記述は追加しない。
