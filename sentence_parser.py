import spacy
from typing import Dict, List, Any

class SentenceParser:
    """英语句子成分解析器"""
    
    def __init__(self):
        """初始化spaCy模型"""
        try:
            # 尝试加载英文模型
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            raise Exception(
                "请先安装spaCy英文模型：\n"
                "python -m spacy download en_core_web_sm"
            )
    
    def parse(self, sentence: str) -> Dict[str, Any]:
        """
        解析句子并返回树形结构
        
        Args:
            sentence: 要解析的英语句子
            
        Returns:
            包含树形结构的字典
        """
        doc = self.nlp(sentence)
        
        # 构建树形结构
        tree = self._build_tree(doc)
        
        # 获取句子成分信息
        components = self._extract_components(doc)
        
        # 识别从句
        clauses = self._identify_clauses(doc)
        
        return {
            'sentence': sentence,
            'tree': tree,
            'components': components,
            'clauses': clauses,
            'tokens': [
                {
                    'text': token.text,
                    'pos': token.pos_,
                    'tag': token.tag_,
                    'dep': token.dep_,
                    'lemma': token.lemma_
                }
                for token in doc
            ]
        }
    
    def _build_tree(self, doc) -> Dict[str, Any]:
        """构建句法树结构"""
        # 找到根节点
        root = None
        for token in doc:
            if token.dep_ == 'ROOT':
                root = token
                break
        
        if root is None:
            return None
        
        def build_node(token):
            """递归构建节点"""
            node = {
                'id': token.i,
                'text': token.text,
                'pos': token.pos_,
                'tag': token.tag_,
                'dep': token.dep_,
                'lemma': token.lemma_,
                'children': []
            }
            
            # 添加子节点
            for child in token.children:
                child_node = build_node(child)
                node['children'].append(child_node)
            
            return node
        
        return build_node(root)
    
    def _extract_components(self, doc) -> Dict[str, List[str]]:
        """提取句子主要成分"""
        components = {
            'subject': [],
            'predicate': [],
            'object': [],
            'adverbial': [],
            'attributive': []
        }
        
        for token in doc:
            # 主语
            if token.dep_ in ['nsubj', 'nsubjpass', 'csubj']:
                components['subject'].append({
                    'text': token.text,
                    'pos': token.pos_,
                    'dep': token.dep_
                })
            
            # 谓语（动词）
            elif token.pos_ == 'VERB' or token.dep_ == 'ROOT':
                components['predicate'].append({
                    'text': token.text,
                    'pos': token.pos_,
                    'dep': token.dep_
                })
            
            # 宾语
            elif token.dep_ in ['dobj', 'pobj', 'obj']:
                components['object'].append({
                    'text': token.text,
                    'pos': token.pos_,
                    'dep': token.dep_
                })
            
            # 状语
            elif token.dep_ in ['advmod', 'advcl', 'prep']:
                components['adverbial'].append({
                    'text': token.text,
                    'pos': token.pos_,
                    'dep': token.dep_
                })
            
            # 定语
            elif token.dep_ in ['amod', 'nmod', 'det']:
                components['attributive'].append({
                    'text': token.text,
                    'pos': token.pos_,
                    'dep': token.dep_
                })
        
        return components
    
    def _identify_clauses(self, doc) -> Dict[str, List[Dict[str, Any]]]:
        """
        识别句子中的从句
        
        Args:
            doc: spaCy文档对象
            
        Returns:
            包含各种从句的字典
        """
        clauses = {
            'noun_clauses': [],      # 名词性从句（主语从句、宾语从句、表语从句、同位语从句）
            'relative_clauses': [],   # 定语从句（关系从句）
            'adverbial_clauses': []  # 状语从句
        }
        
        # 从句引导词
        relative_pronouns = ['that', 'which', 'who', 'whom', 'whose', 'where', 'when', 'why']
        subordinating_conjunctions = [
            'when', 'while', 'as', 'since', 'until', 'before', 'after', 'because', 
            'if', 'unless', 'although', 'though', 'even though', 'whereas', 'wherever',
            'where', 'so that', 'in order that', 'as if', 'as though'
        ]
        
        for token in doc:
            clause_info = None
            
            # 1. 定语从句（关系从句）- relcl, acl
            if token.dep_ in ['relcl', 'acl']:
                clause_text = self._extract_clause_text(token, doc)
                clause_type = self._classify_relative_clause(token, doc)
                clause_info = {
                    'type': clause_type,
                    'text': clause_text,
                    'head': token.head.text if token.head else '',
                    'head_pos': token.head.pos_ if token.head else '',
                    'introducer': token.text if token.text.lower() in relative_pronouns else '',
                    'dep': token.dep_,
                    'start_idx': token.i,
                    'end_idx': self._get_clause_end_idx(token, doc)
                }
                clauses['relative_clauses'].append(clause_info)
            
            # 2. 名词性从句 - csubj, ccomp, acl:relcl
            elif token.dep_ in ['csubj', 'ccomp', 'xcomp']:
                clause_text = self._extract_clause_text(token, doc)
                clause_type = self._classify_noun_clause(token, doc)
                clause_info = {
                    'type': clause_type,
                    'text': clause_text,
                    'head': token.head.text if token.head else '',
                    'head_pos': token.head.pos_ if token.head else '',
                    'introducer': self._find_clause_introducer(token, doc),
                    'dep': token.dep_,
                    'start_idx': token.i,
                    'end_idx': self._get_clause_end_idx(token, doc)
                }
                clauses['noun_clauses'].append(clause_info)
            
            # 3. 状语从句 - advcl
            elif token.dep_ == 'advcl':
                clause_text = self._extract_clause_text(token, doc)
                clause_type = self._classify_adverbial_clause(token, doc)
                clause_info = {
                    'type': clause_type,
                    'text': clause_text,
                    'head': token.head.text if token.head else '',
                    'head_pos': token.head.pos_ if token.head else '',
                    'introducer': self._find_clause_introducer(token, doc),
                    'dep': token.dep_,
                    'start_idx': token.i,
                    'end_idx': self._get_clause_end_idx(token, doc)
                }
                clauses['adverbial_clauses'].append(clause_info)
        
        return clauses
    
    def _extract_clause_text(self, token, doc) -> str:
        """提取从句的完整文本"""
        # 找到从句的起始和结束位置
        start_idx = token.i
        end_idx = self._get_clause_end_idx(token, doc)
        
        # 提取文本
        clause_tokens = [t.text for t in doc[start_idx:end_idx + 1]]
        return ' '.join(clause_tokens)
    
    def _get_clause_end_idx(self, token, doc) -> int:
        """找到从句的结束位置"""
        # 找到从句中最右边的子节点
        end_idx = token.i
        
        def find_rightmost_descendant(t):
            nonlocal end_idx
            if t.i > end_idx:
                end_idx = t.i
            for child in t.children:
                find_rightmost_descendant(child)
        
        find_rightmost_descendant(token)
        return end_idx
    
    def _classify_relative_clause(self, token, doc) -> str:
        """分类定语从句"""
        introducer = token.text.lower()
        
        if introducer in ['who', 'whom', 'whose']:
            return '人物关系从句'
        elif introducer in ['which', 'that']:
            return '事物关系从句'
        elif introducer in ['where']:
            return '地点关系从句'
        elif introducer in ['when']:
            return '时间关系从句'
        elif introducer in ['why']:
            return '原因关系从句'
        else:
            return '关系从句'
    
    def _classify_noun_clause(self, token, doc) -> str:
        """分类名词性从句"""
        dep = token.dep_
        
        if dep == 'csubj':
            return '主语从句'
        elif dep == 'ccomp':
            return '宾语从句'
        elif dep == 'xcomp':
            return '补语从句'
        else:
            return '名词性从句'
    
    def _classify_adverbial_clause(self, token, doc) -> str:
        """分类状语从句"""
        introducer = token.text.lower()
        
        # 时间状语从句
        if introducer in ['when', 'while', 'as', 'since', 'until', 'before', 'after', 'whenever']:
            return '时间状语从句'
        # 原因状语从句
        elif introducer in ['because', 'since', 'as', 'for']:
            return '原因状语从句'
        # 条件状语从句
        elif introducer in ['if', 'unless', 'provided', 'supposing']:
            return '条件状语从句'
        # 让步状语从句
        elif introducer in ['although', 'though', 'even though', 'whereas', 'while']:
            return '让步状语从句'
        # 地点状语从句
        elif introducer in ['where', 'wherever']:
            return '地点状语从句'
        # 目的状语从句
        elif introducer in ['so that', 'in order that', 'lest']:
            return '目的状语从句'
        # 结果状语从句
        elif introducer in ['so that', 'such that']:
            return '结果状语从句'
        # 方式状语从句
        elif introducer in ['as', 'as if', 'as though']:
            return '方式状语从句'
        else:
            return '状语从句'
    
    def _find_clause_introducer(self, token, doc) -> str:
        """找到从句的引导词"""
        # 从句引导词通常是从句的根节点或第一个词
        if token.text.lower() in ['that', 'which', 'who', 'whom', 'whose', 'where', 'when', 'why', 'if', 'because', 'although', 'though']:
            return token.text
        
        # 检查是否有子句引导词
        for child in token.children:
            if child.text.lower() in ['that', 'which', 'who', 'whom', 'whose', 'where', 'when', 'why', 'if', 'because', 'although', 'though', 'while', 'as', 'since', 'until', 'before', 'after']:
                return child.text
        
        return ''

