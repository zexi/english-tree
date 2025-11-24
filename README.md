# 英语句子成分解析 - 树形图可视化

这是一个基于 Python 和 Web 技术的英语句子成分解析工具，可以帮助你理解英语句子中单词对应的语法成分，并通过树形图直观地展示句法结构。

## 功能特点

- 🌳 **句法树可视化**：使用 D3.js 生成交互式树形图，展示句子的语法结构
- 📝 **成分分析**：自动识别主语、谓语、宾语、状语、定语等句子成分
- 🔗 **从句分析**：识别定语从句、名词性从句、状语从句等复杂结构
- ⚠️ **语法检查**：自动检测语法错误（如语序错误、缺少主语等）并提供修正建议
- 🎨 **美观界面**：现代化的 Web 界面设计，使用体验流畅
- 🔍 **详细标注**：显示每个单词的词性（POS）和依存关系（Dependency）

## 技术栈

- **后端**：Python + Flask + spaCy
- **前端**：HTML + CSS + JavaScript + D3.js
- **NLP 模型**：spaCy en_core_web_sm（英文模型）

## 安装步骤

### 1. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 2. 安装 spaCy 英文模型

```bash
python -m spacy download en_core_web_sm
```

### 3. 运行应用

**方式一：使用启动脚本（推荐）**

```bash
./start.sh
```

**方式二：手动启动**

```bash
python app.py
```

### 4. 打开浏览器

访问 `http://localhost:5000` 即可使用。

**⚠️ 重要提示**：请务必通过 `http://localhost:5000` 访问页面，不要直接双击打开 `index.html` 文件，否则会出现跨域错误。

## 使用方法

1. 在输入框中输入一个英语句子
2. 点击"解析"按钮或按 Enter 键
3. 查看左侧的句法树形图和右侧的句子成分分析

## 示例句子

- `The cat sat on the mat`
- `I love learning English grammar`
- `The quick brown fox jumps over the lazy dog`
- `She is reading a book in the library`

## 项目结构

```
english-tree/
├── app.py                 # Flask 应用主文件
├── sentence_parser.py     # 句子解析器
├── test_sentence_parser.py # 单元测试文件
├── index.html            # 前端页面
├── requirements.txt      # Python 依赖
├── pytest.ini            # pytest 配置文件
└── README.md            # 项目说明
```

## 实现原理

### 句法分析

使用 spaCy 的依存句法分析（Dependency Parsing）功能：
- 识别每个单词的词性（Part-of-Speech）
- 分析单词之间的依存关系
- 构建句法树结构

### 成分提取

根据依存关系标签识别句子成分：
- **主语**：nsubj, nsubjpass, csubj
- **谓语**：ROOT（通常是动词）
- **宾语**：dobj, pobj, obj
- **状语**：advmod, advcl, prep
- **定语**：amod, nmod, det

### 树形图生成

使用 D3.js 的树布局算法：
- 将句法树转换为层次结构
- 使用 D3 的 `tree()` 布局计算节点位置
- 使用 SVG 绘制树形图和连线

## 故障排除

### 问题：解析失败，显示 "Failed to fetch"

**原因**：前端无法连接到后端服务

**解决方法**：
1. 确保后端服务已启动（运行 `python app.py` 或 `./start.sh`）
2. 确保通过 `http://localhost:5000` 访问页面，而不是直接打开 HTML 文件
3. 检查端口 5000 是否被占用：`lsof -ti:5000`
4. 如果端口被占用，可以修改 `app.py` 中的端口号

### 问题：提示需要安装 spaCy 模型

**解决方法**：
```bash
python -m spacy download en_core_web_sm
```

### 问题：导入错误或依赖缺失

**解决方法**：
```bash
pip install -r requirements.txt
```

## 测试

项目包含完整的单元测试，使用 Python 的 `unittest` 框架。

### 运行测试

```bash
# 使用 unittest
python3 -m unittest test_sentence_parser -v

# 或使用 pytest（如果已安装）
pytest test_sentence_parser.py -v
```

### 测试覆盖

测试用例覆盖以下功能：
- ✅ 基本句子解析
- ✅ 树形结构构建
- ✅ 句子成分提取（主语、谓语、宾语等）
- ✅ 定语从句识别
- ✅ 名词性从句识别
- ✅ 状语从句识别
- ✅ 语法错误检测（语序错误、缺少主语等）
- ✅ 复杂句子解析
- ✅ 边界情况处理（空句子、单字、标点符号等）

## 语法检查功能

系统可以自动检测以下类型的语法错误：

1. **语序错误**：检测动词在主语之前的错误语序（如 "love I" → "I love"）
2. **缺少主语**：检测缺少主语的句子（非祈使句）
3. **不完整句子**：检测只有动词的句子
4. **多个根节点**：检测包含多个主谓结构的句子

当检测到语法错误时，系统会：
- 在解析结果中标记 `is_grammatically_correct: false`
- 返回详细的错误信息和修正建议
- 仍然显示句法树和成分分析，帮助理解错误结构

## 参考资源

- [spaCy 官方文档](https://spacy.io/)
- [D3.js 树布局](https://d3js.org/)
- [依存句法分析](https://en.wikipedia.org/wiki/Dependency_grammar)

## 许可证

MIT License

