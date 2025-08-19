#!/bin/bash

# このスクリプトが配置されているディレクトリに移動
cd "$(dirname "$0")/.."

# Pythonのテストフレームワーク pytest を使って全テストを実行
echo "Running all tests..."
python3 -m pytest