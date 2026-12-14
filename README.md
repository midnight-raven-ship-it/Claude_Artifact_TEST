# 周回コースメーカー

地図にピンを立てた地点をスタート／ゴールにして、指定した距離の周回ランニングコースを自動生成する Web アプリです。

## 2つの版

| ファイル | 地図・経路 | 準備 |
|---|---|---|
| `index.html` | 地理院タイル／OpenStreetMap ＋ FOSSGIS OSRM（徒歩） | 不要 |
| `google.html` | Google マップ（Maps JavaScript API ＋ Routes API） | 自分の Google Maps API キー |

## 主な機能

- 地図タップ／現在地でスタート地点を設定（ピンはドラッグで移動可）
- 目標距離・進む方向・回り方・コース形状を指定して最大5本の候補を生成
- 目標距離とのずれ・往復区間の少なさで候補を並べ替え
- 1kmごとの目印、ペースからの予想タイム
- GPX 書き出し、Google マップアプリでの道案内

## 注意

生成コースは自動計算です。実際の通行可否・安全は現地で確認してください。

## セキュリティ

- **CSP（Content-Security-Policy）**：読み込めるスクリプト・画像・通信先を必要なものだけに制限しています。インラインスクリプトはハッシュで許可しているため、**HTML内のスクリプトを編集したら必ず `python3 tools/update_csp.py` を実行**してください（実行しないとアプリが動かなくなります）。
- **SRI**：地図ライブラリ Leaflet は配信元（jsDelivr）での改ざんを検知できるよう、ハッシュ値を指定して読み込んでいます。
- **XSS 対策**：サーバーからの文字列は `textContent` で表示し、GPX に書き込む文字はエスケープしています。
- **保存データ**：スタート地点・設定・（Google 版は）APIキーはこのブラウザの localStorage にだけ保存されます。画面下の「保存した地点と設定を消去」「APIキーを削除」で消せます。
- **Google Maps APIキー**：`*.github.io` は同じアカウントの全 Pages サイトで保存領域を共有するため、キーには必ず次の制限をかけてください。
  - アプリケーションの制限：HTTPリファラー `https://midnight-raven-ship-it.github.io/Claude_Artifact_TEST/*`
  - APIの制限：Maps JavaScript API と Routes API のみ
  - Google Cloud で予算アラート・1日の上限（割り当て）を設定
