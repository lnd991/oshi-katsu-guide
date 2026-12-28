# 広告の記録

このファイルは、_posts の front matter（affiliate_link）で使用している広告リンクの正本です。
`scripts/check-posts.cjs` は、ここに記録のない affiliate_link を拒否します。
リンクを追加・変更したら、先にこのファイルへ記録してください。

## 使用中のプログラム

| 広告主 | プログラム | トラッキングID | 形式 | 備考 |
| --- | --- | --- | --- | --- |
| 楽天市場 | 楽天アフィリエイト | 計測ID 未発行（リンク生成時のサイト登録済み） | 商品検索結果ページへのテキストリンク | 2026-12-28 にサイト登録確認済み（ユーザー手動）。カテゴリ既定リンクを5種類生成（ticket/live/goods/record/budget）。Amazon から順次置き換え完了（Amazon 比率 0%） |
| Yahoo!ショッピング | Yahoo!ショッピングアフィリエイト | 計測ID 未発行 | 商品検索結果ページへのテキストリンク | 2026-12-28 にサイト登録済み（chi-kun-003、未承認）。リンク生成未実施。承認後にAmazon/楽天から順次置き換え予定 |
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

## 記録済みリンク（Yahoo!ショッピング・逐語記録）

`scripts/check-posts.cjs` は Yahoo!ショッピングリンクがこの節に逐語で記録されていることを必須とする。

- goods（ハシビロコウ）: https://store.shopping.yahoo.co.jp/goodz-store/hashibirokou.html?sc_e=af_ys_aflink

## 記録済みリンク（カテゴリ既定・旧例）

楽天市場リンクはカテゴリ既定の5種類のみを使用。Amazonアソシエイトは2026-12-28 に全記事から楽天市場へ置き換え完了し、Amazonリンクは0本。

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
