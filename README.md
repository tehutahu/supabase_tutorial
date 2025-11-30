# Supabase ToDo Application

PythonでSupabaseを使ったToDoアプリケーションです。CLIアプリケーションとして実装されており、Supabaseの主要機能（認証、データベース操作、Row Level Security）を学習できるサンプルアプリです。

## 機能

- **ユーザー認証**
  - メール/パスワードでのサインアップ
  - メール/パスワードでのログイン
  - ログアウト

- **ToDo管理**
  - ToDoの作成
  - ToDoの一覧表示
  - ToDoの更新（タイトル、説明の編集）
  - ToDoの完了状態の切り替え
  - ToDoの削除

## セットアップ

### 1. 依存関係のインストール

このプロジェクトは `uv` を使用して依存関係を管理します。

```bash
uv sync
```

### 2. 環境変数の設定

`.env` ファイルを作成し、以下の環境変数を設定してください：

```bash
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key-here
```

SupabaseプロジェクトのURLとAPIキーは、Supabaseダッシュボードの [API Settings](https://supabase.com/dashboard/project/_/settings/api) から取得できます。

### 3. データベーススキーマ

データベーススキーマは既に作成済みです。`todos` テーブルとRow Level Security (RLS) ポリシーが設定されています。

### 4. メール検証の設定（開発環境用）

開発環境でメール検証を無効にする場合：

1. Supabaseダッシュボードにアクセス
2. [Authentication > Providers](https://supabase.com/dashboard/project/_/auth/providers) に移動
3. **Email** プロバイダーを開く
4. **"Confirm email"** のチェックを外す（無効にする）

これにより、メール確認なしでサインアップできるようになります。本番環境ではメール検証を有効にすることを推奨します。

## 使用方法

### アプリケーションの実行

```bash
uv run python -m src.main
```

または、プロジェクトスクリプトとして：

```bash
uv run todo
```

### 基本的な操作

1. **サインアップ/サインイン**: アプリを起動すると、まず認証が必要です。
   - **メールアドレスについて**: 実在するメールアドレスである必要はありませんが、有効なドメイン形式である必要があります。例：`test@example.com`、`user@test.com` など。`test@email.com` のような無効なドメインは使用できません。
   - **メール検証について**: メール検証が有効になっている場合、Supabaseがメールアドレスの検証を行います。開発環境では、Supabaseダッシュボードでメール検証を無効にすることを推奨します（上記の「メール検証の設定」を参照）。
2. **ToDoの作成**: メインメニューから「Create Todo」を選択し、タイトルと説明を入力します。
3. **ToDoの一覧表示**: 「List Todos」で全てのToDoを確認できます。
4. **ToDoの更新**: 「Update Todo」で既存のToDoを編集できます。
5. **完了状態の切り替え**: 「Toggle Todo Status」でToDoの完了/未完了を切り替えられます。
6. **ToDoの削除**: 「Delete Todo」でToDoを削除できます。

## プロジェクト構造

```
supabase_tutorial/
├── pyproject.toml          # プロジェクト設定と依存関係
├── .env                    # 環境変数（.gitignoreに追加してください）
├── README.md               # このファイル
└── src/
    ├── __init__.py
    ├── supabase_client.py  # Supabaseクライアントの初期化
    ├── auth.py             # 認証機能
    ├── todos.py            # ToDoのCRUD操作
    └── main.py             # CLIインターフェース
```

## 学習ポイント

このプロジェクトを通じて以下のSupabase機能を学習できます：

1. **Supabase Pythonクライアントの使用方法**
   - クライアントの初期化
   - 環境変数の管理

2. **認証フローの実装**
   - ユーザーサインアップ
   - ユーザーログイン
   - セッション管理

3. **Row Level Security (RLS) の理解と実装**
   - RLSポリシーの設定
   - ユーザーごとのデータ分離

4. **データベース操作（CRUD）**
   - データの作成（Create）
   - データの読み取り（Read）
   - データの更新（Update）
   - データの削除（Delete）

5. **CLIアプリケーションの構築**
   - Richライブラリを使った美しいCLI
   - インタラクティブなメニュー

## 技術スタック

- **Python 3.10+**
- **Supabase** - バックエンドサービス（認証、データベース）
- **python-dotenv** - 環境変数管理
- **rich** - 美しいCLI出力

## セキュリティ

- Row Level Security (RLS) が有効になっており、ユーザーは自分のToDoのみアクセスできます
- 認証が必要な操作は全て認証チェックが行われます
- APIキーは環境変数で管理し、リポジトリにコミットしないでください

## トラブルシューティング

### 認証エラーが発生する場合

- `.env` ファイルが正しく設定されているか確認してください
- Supabaseプロジェクトがアクティブか確認してください
- **"Email address is invalid" エラーが出る場合**:
  - Supabaseダッシュボードでメール検証が有効になっている可能性があります
  - [Authentication > Providers](https://supabase.com/dashboard/project/_/auth/providers) で **Email** プロバイダーの **"Confirm email"** を無効にしてください
  - または、実在するメールアドレスを使用してください

### データベースエラーが発生する場合

- データベーススキーマが正しく作成されているか確認してください
- RLSポリシーが正しく設定されているか確認してください

## ライセンス

このプロジェクトは学習目的で作成されています。

