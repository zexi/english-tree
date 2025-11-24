from flask import Flask, request, jsonify
from flask_cors import CORS
from sentence_parser import SentenceParser

app = Flask(__name__)
CORS(app)

parser = SentenceParser()

@app.route('/api/parse', methods=['POST'])
def parse_sentence():
    """解析英语句子并返回树形结构"""
    data = request.get_json()
    sentence = data.get('sentence', '')
    
    if not sentence:
        return jsonify({'error': '请提供要解析的句子'}), 400
    
    try:
        result = parser.parse(sentence)
        
        # 如果有语法错误，返回400状态码（但包含解析结果）
        if not result.get('is_grammatically_correct', True) and result.get('grammar_errors'):
            return jsonify(result), 400
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/')
def index():
    """返回主页面"""
    with open('index.html', 'r', encoding='utf-8') as f:
        return f.read()

if __name__ == '__main__':
    print("=" * 50)
    print("英语句子成分解析服务已启动")
    print("访问地址: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000, host='0.0.0.0')

