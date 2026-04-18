# 電車時間スケジューリングツール
予定の時間を入力するだけで，乗るべき電車を自動で提案するツールです．

## Overview
時刻表データ（JSON）をもとに，予定時刻に間に合う最適な電車を計算して表示します．
予定がある時間をにゅ力してください．

## Features
- 予定時刻を入力するだけで乗るべき電車を提案
- 出発時刻・到着時刻・余裕時間を表示
- ブラウザから操作できるWebUI

## Setup
```bash
# 依存関係のインストール
pip install -r requirements.txt

# 時刻表JSONファイルを配置
# JSON_FILE_PATH に時刻表JSONのパスを設定してください
# また自身の最寄駅と目的地の位置をJSONファイルで作成してください
```

## JSONファイルの形式
```json
{
  "trains": [
    { "departure": "08:00", "arrival": "08:30" },
    { "departure": "08:30", "arrival": "09:00" }
  ]
}
```

## Usage
```bash
uvicorn main:app --reload
```

ブラウザで `http://localhost:8000` にアクセスし，予定の時刻を入力してください．

## API
```
GET /moyori_time?time=HH:MM
```

**レスポンス例**
```json
{
  "result": "オススメの電車は10分前の08:30に着く，08:00の電車です．"
}
```
