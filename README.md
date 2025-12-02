# Supabase Tutorial - Python Examples

Supabaseを学習するためのPythonサンプルアプリケーション集です。複数のアプリケーション例を通じて、Supabaseの様々な機能を学習できます。

## プロジェクト構成

```
supabase_tutorial/
├── examples/              # サンプルアプリケーション
│   ├── todo_cli/         # ToDo CLIアプリケーション
│   └── google_auth/      # Google認証Webアプリケーション
├── shared/               # 共通コード
│   └── supabase_client.py
├── pyproject.toml        # プロジェクト設定と依存関係
├── README.md            # このファイル
└── .env                  # 環境変数（.gitignoreに追加してください）
```

## サンプルアプリケーション

### 1. ToDo CLI Application

メール/パスワード認証を使ったCLI ToDoアプリケーションです。Supabaseの基本的な認証とデータベース操作を学習できます。

**主な機能:**
- メール/パスワードでの認証
- ToDoのCRUD操作
- Row Level Security (RLS) の実装

詳細は [examples/todo_cli/README.md](examples/todo_cli/README.md) を参照してください。

### 2. Google認証デモ

Google OAuth認証を使ったFlask Webアプリケーションです。SupabaseのOAuth認証機能を学習できます。

**主な機能:**
- Google OAuth認証
- ユーザープロフィール表示
- セッション管理

詳細は [examples/google_auth/README.md](examples/google_auth/README.md) を参照してください。

## セットアップ

### 1. 依存関係のインストール

このプロジェクトは `uv` を使用して依存関係を管理します。

```bash
uv sync
```

### 2. 環境変数の設定

ルートディレクトリに`.env` ファイルを作成し、以下の環境変数を設定してください：

```bash
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key-here
```

SupabaseプロジェクトのURLとAPIキーは、Supabaseダッシュボードの [API Settings](https://supabase.com/dashboard/project/_/settings/api) から取得できます。

各アプリケーションで追加の環境変数が必要な場合は、それぞれのREADMEを参照してください。

### 3. Supabaseプロジェクトの設定

各アプリケーションで使用するSupabaseの機能を有効にする必要があります：

- **ToDo CLI**: メール/パスワード認証プロバイダーを有効にする
- **Google認証デモ**: Google OAuthプロバイダーを有効にする（詳細は各READMEを参照）

## 使用方法

### ToDo CLIアプリケーションの実行

```bash
uv run todo
```

または

```bash
uv run python -m examples.todo_cli.src.main
```

### Google認証デモの実行

```bash
uv run python -m examples.google_auth.app
```

ブラウザで `http://localhost:5000` にアクセスしてください。

## 共通コード

`shared/` ディレクトリには、全アプリケーションで共通して使用するコードが含まれています：

- `supabase_client.py`: Supabaseクライアントの初期化

各アプリケーションは、この共通コードを使用してSupabaseクライアントにアクセスします。

## 学習ポイント

このプロジェクトを通じて以下のSupabase機能を学習できます：

1. **認証**
   - メール/パスワード認証
   - OAuth認証（Google）
   - セッション管理

2. **データベース操作**
   - CRUD操作
   - Row Level Security (RLS)
   - クエリの実行

3. **Pythonクライアントの使用方法**
   - クライアントの初期化
   - 認証フローの実装
   - データベース操作

## 技術スタック

- **Python 3.10+**
- **Supabase** - バックエンドサービス（認証、データベース）
- **python-dotenv** - 環境変数管理
- **rich** - 美しいCLI出力（ToDo CLI用）
- **flask** - Webアプリケーションフレームワーク（Google認証デモ用）

## セキュリティ

- APIキーは環境変数で管理し、リポジトリにコミットしないでください
- `.env` ファイルは `.gitignore` に追加してください
- 本番環境では、適切なセキュリティ設定を行ってください

## トラブルシューティング

各アプリケーションのトラブルシューティング情報は、それぞれのREADMEを参照してください。

### 共通の問題

- **環境変数が読み込まれない**: `.env` ファイルがルートディレクトリに存在し、正しく設定されているか確認してください
- **Supabase接続エラー**: `SUPABASE_URL` と `SUPABASE_KEY` が正しく設定されているか確認してください

## ライセンス

このプロジェクトは学習目的で作成されています。
