# ART & ARCHITECTURE DAILY — 記事データ連携パッケージ

## このパッケージで実装すること
- 記事データを `articles.json` に分離し、画面はJSONを読み込む
- 記事を開くと自動既読（既存のlocalStorage方式を維持）
- GitHub Actionsの手動実行で記事JSONを検証し、アーカイブに追記
- 記事ID重複を防止。同一トピックの続報は `update_of` と `new_development: true` が必要
- `articles.json` はPWAでネットワーク優先に取得し、古いキャッシュに固定されにくくする

## GitHubへの導入
このZIP内のファイルをリポジトリの同じパスにアップロード／置換してください。
- `index.html`
- `sw.js`
- `articles.json`
- `.github/workflows/publish-articles.yml`
- `scripts/publish_articles.py`

GitHub Actionsのworkflowに `permissions: contents: write` を明示しています。これはこのworkflowの実行時だけ使われるGitHub提供の短期トークンで、個人アクセストークンをコードやブラウザに保存しません。リポジトリのSettings > Actions > GeneralでWorkflow permissionsがRead and writeになっている必要がある場合があります。

## 記事の公開手順（現段階）
1. ChatGPTの日次ニュースから、記事JSONを作成する。
2. GitHubリポジトリのActionsタブを開く。
3. `Publish articles` → `Run workflow` を選ぶ。
4. `article_json` 欄にJSONを貼り付けて実行する。
5. 成功後、GitHub Pagesが更新される。

## 大事な制約
ChatGPTの定期タスクが自動的にGitHub Actionsへ記事を送る機能は、現状この環境からは確認できません。そのため、このパッケージは安全な「手動トリガー式の投稿経路」です。毎朝のChatGPT配信自体は維持され、アプリへの反映には上記の公開操作が必要です。完全自動化には、別途、記事生成側から呼び出せる外部の投稿サービス/APIと、その認証・運用が必要です。

## JSON形式
必須項目: `id`, `topic_id`, `date`, `region`, `category`, `title`, `summary`, `body`, `context`, `meaning`, `sources`
`sources` は `publisher`, `title`, `published`, `url` を持つ配列です。
同一トピックの続報では、`update_of` に既存記事ID、`new_development: true` を指定します。
