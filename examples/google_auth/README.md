# Google認証デモ - Webアプリケーション

SupabaseのGoogle OAuth認証機能を学習するためのFlask Webアプリケーションです。

## 機能

- **Google OAuth認証**
  - Googleアカウントでのログイン
  - 認証後のプロフィール表示
  - ログアウト機能

## セットアップ

### 1. 依存関係のインストール

このプロジェクトは `uv` を使用して依存関係を管理します。ルートディレクトリで以下を実行してください：

```bash
uv sync
```

### 2. SupabaseでのGoogle OAuth設定

SupabaseダッシュボードでGoogle OAuthプロバイダーを有効にする必要があります：

1. Supabaseダッシュボードにアクセス
2. [Authentication > Providers](https://supabase.com/dashboard/project/_/auth/providers) に移動
3. **Google** プロバイダーを探して有効にする
4. Google Cloud ConsoleでOAuth 2.0クライアントIDとシークレットを取得
5. SupabaseダッシュボードにクライアントIDとシークレットを入力
6. リダイレクトURLを設定（例：`http://localhost:5000/auth/callback`）

#### Google Cloud Consoleでの設定手順

**重要**: Google認証を使用するには、Google Cloud Consoleでプロジェクトを作成する必要があります。

**GCPプロジェクトについて**:
- Google OAuth認証のためだけにGCPプロジェクトを作成するのは一般的な方法です
- GCPプロジェクトは認証情報（OAuth 2.0クライアントID/シークレット）を管理するためのコンテナとして機能します
- このプロジェクトは認証のみに使用され、VMやGCSなどのリソースは必要ありません
- プロジェクト名は任意ですが、識別しやすい名前を推奨します（例: `my-app-auth`, `supabase-google-auth`）
- 無料枠で利用可能で、OAuth認証情報の作成・管理に費用はかかりません

1. [Google Cloud Console](https://console.cloud.google.com/) にアクセス
2. **プロジェクトを作成または選択**
   - **新しいプロジェクトを作成する場合（推奨）**:
     - 画面上部のプロジェクト選択ドロップダウンから「新しいプロジェクト」を選択
     - プロジェクト名を入力（例: `supabase-google-auth` や `my-app-oauth`）
     - 組織を選択（個人の場合は「組織なし」）
     - 「作成」をクリック
   - **既存のプロジェクトを使用する場合**:
     - プロジェクト選択ドロップダウンから既存のプロジェクトを選択
     - 既に他のGCPサービス（VM、GCS等）を使用しているプロジェクトでも問題ありません
3. [APIs & Services > Credentials](https://console.cloud.google.com/apis/credentials) に移動
4. **+ CREATE CREDENTIALS** をクリックし、**OAuth client ID** を選択
5. 初回の場合、**OAuth同意画面**の設定が求められます：
   - ユーザータイプを選択（外部または内部）
   - アプリ名、ユーザーサポートメール、開発者の連絡先情報を入力
   - スコープを追加（必要に応じて）
   - テストユーザーを追加（外部の場合）
6. **OAuth client ID** の作成画面に戻り、以下を設定：
   - **Application type**: Webアプリケーション
   - **Name**: 任意の名前（例: "Supabase Google Auth"）
   - **Authorized redirect URIs** に以下を追加：
     - `https://<your-project-ref>.supabase.co/auth/v1/callback`
       - `<your-project-ref>` はSupabaseプロジェクトの参照ID（URLから取得可能）
     - `http://localhost:5000/auth/callback` (開発用、オプション)
7. **CREATE** をクリック
8. 表示された**クライアントID**と**クライアントシークレット**をコピー
9. SupabaseダッシュボードのGoogleプロバイダー設定画面に戻り、クライアントIDとシークレットを入力して保存

**注意**: 
- クライアントシークレットは一度しか表示されません。紛失した場合は再生成が必要です
- 本番環境では、必ずHTTPSのリダイレクトURIを使用してください

### 3. 環境変数の設定

ルートディレクトリの`.env` ファイルに、以下の環境変数を設定してください：

```bash
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key-here
BASE_URL=http://localhost:5000
FLASK_SECRET_KEY=your-secret-key-here
PORT=5000
```

- `SUPABASE_URL`: SupabaseプロジェクトのURL
- `SUPABASE_KEY`: Supabaseのanonキー（公開キー）
- `BASE_URL`: アプリケーションのベースURL（OAuthコールバック用）
- `FLASK_SECRET_KEY`: Flaskのセッション管理用の秘密鍵（本番環境では強力なランダム文字列を使用）
- `PORT`: Flaskアプリケーションのポート番号（デフォルト: 5000）

## 使用方法

### アプリケーションの実行

ルートディレクトリから実行：

```bash
uv run python -m examples.google_auth.app
```

または、直接実行：

```bash
cd examples/google_auth
uv run python app.py
```

アプリケーションが起動したら、ブラウザで `http://localhost:5000` にアクセスしてください。

### 基本的な操作

1. **ログイン**: ホームページの「Googleでログイン」ボタンをクリック
2. **Google認証**: Googleの認証画面でアカウントを選択して認証
3. **プロフィール確認**: 認証後、プロフィールページでユーザー情報を確認
4. **ログアウト**: プロフィールページの「ログアウト」ボタンをクリック

## 学習ポイント

このプロジェクトを通じて以下のSupabase機能を学習できます：

1. **OAuth認証の実装**
   - Google OAuthプロバイダーの設定
   - OAuthフローの実装
   - コールバック処理

2. **Webアプリケーションでの認証**
   - Flaskアプリケーションでのセッション管理
   - 認証状態の確認
   - ユーザー情報の取得

3. **Supabase Pythonクライアントの使用方法**
   - OAuth認証の開始
   - ユーザー情報の取得
   - セッション管理

## 技術スタック

- **Python 3.10+**
- **Flask** - Webアプリケーションフレームワーク
- **Supabase** - バックエンドサービス（認証）
- **python-dotenv** - 環境変数管理

## トラブルシューティング

### OAuth認証が動作しない場合

- SupabaseダッシュボードでGoogleプロバイダーが有効になっているか確認してください
- Google Cloud ConsoleでリダイレクトURIが正しく設定されているか確認してください
- `.env` ファイルの`BASE_URL`が正しく設定されているか確認してください
- ブラウザのコンソールでエラーメッセージを確認してください

### セッションが保持されない場合

- `FLASK_SECRET_KEY`が設定されているか確認してください
- ブラウザのCookieが有効になっているか確認してください

### コールバックエラーが発生する場合

- `BASE_URL`が正しく設定されているか確認してください
- SupabaseダッシュボードのリダイレクトURL設定を確認してください

