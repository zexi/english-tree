#!/bin/bash

# 英语句子解析服务启动脚本

echo "正在检查Python环境..."
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3，请先安装Python"
    exit 1
fi

echo "正在检查依赖..."
if ! python3 -c "import flask" 2>/dev/null; then
    echo "正在安装Python依赖..."
    pip3 install -r requirements.txt
fi

echo "正在检查spaCy模型..."
if ! python3 -c "import spacy; spacy.load('en_core_web_sm')" 2>/dev/null; then
    echo "正在下载spaCy英文模型..."
    python3 -m spacy download en_core_web_sm
fi

echo ""
echo "启动服务..."
echo "请在浏览器中访问: http://localhost:5000"
echo "按 Ctrl+C 停止服务"
echo ""

python3 app.py

