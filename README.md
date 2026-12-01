# CSVグラフ表示アプリ

CSVをアップロードして内容を確認し、選択した1列を折れ線グラフにするStreamlitアプリです。

## 使い方

1. ヘッダー行のあるCSVファイルをアップロードします。
2. データプレビューで内容を確認します。
3. 「表示するカラムを選択」で、描画したい数値の列を選びます。

## ローカルで動かす

Python 3 を用意し、リポジトリのディレクトリで仮想環境を作成します。

```sh
python -m venv .venv
```

Windows PowerShell では `.venv\Scripts\Activate.ps1`、macOS / Linux では `source .venv/bin/activate` で有効にします。

```sh
python -m pip install -r requirements.txt pandas
python -m streamlit run graph.py
```

`graph.py` はpandasも直接利用するため、起動手順で明示的にインストールします。起動後、ターミナルに表示されるローカルURLを開きます。

## データの扱い

CSVはStreamlitの実行先にアップロードされ、pandasで読み込みます。公開サーバーで使う場合は、そのサーバーにファイルが送信されます。アプリにはファイルの永続保存処理はありません。

空ファイル・CSV以外の内容・文字コードの不一致などに対する専用のエラー処理はありません。

## 構成

- `graph.py`: CSV読み込み、プレビュー、列選択、折れ線グラフ
- `requirements.txt`: Streamlitの依存定義
