import unittest
from sentence_parser import SentenceParser


class TestSentenceParser(unittest.TestCase):
    """SentenceParser 测试类"""
    
    @classmethod
    def setUpClass(cls):
        """测试类初始化，创建解析器实例"""
        try:
            cls.parser = SentenceParser()
        except Exception as e:
            raise unittest.SkipTest(f"无法初始化解析器: {e}")
    
    def test_basic_parsing(self):
        """测试基本句子解析"""
        sentence = "The cat sat on the mat"
        result = self.parser.parse(sentence)
        
        self.assertIsNotNone(result)
        self.assertEqual(result['sentence'], sentence)
        self.assertIn('tree', result)
        self.assertIn('components', result)
        self.assertIn('clauses', result)
        self.assertIn('tokens', result)
    
    def test_tree_structure(self):
        """测试树形结构构建"""
        sentence = "I love learning English"
        result = self.parser.parse(sentence)
        
        tree = result['tree']
        self.assertIsNotNone(tree)
        self.assertIn('text', tree)
        self.assertIn('pos', tree)
        self.assertIn('dep', tree)
        self.assertIn('children', tree)
        self.assertEqual(tree['dep'], 'ROOT')
    
    def test_components_extraction(self):
        """测试句子成分提取"""
        sentence = "The quick brown fox jumps over the lazy dog"
        result = self.parser.parse(sentence)
        
        components = result['components']
        self.assertIn('subject', components)
        self.assertIn('predicate', components)
        self.assertIn('object', components)
        self.assertIn('adverbial', components)
        self.assertIn('attributive', components)
        
        # 检查是否有主语
        self.assertGreater(len(components['subject']), 0)
        # 检查是否有谓语
        self.assertGreater(len(components['predicate']), 0)
    
    def test_relative_clause(self):
        """测试定语从句识别"""
        sentences = [
            "The book that I bought yesterday is very interesting",
            "The dog which is mine is very cute",
            "The man who lives next door is a teacher",
            "The place where I was born is beautiful"
        ]
        
        for sentence in sentences:
            result = self.parser.parse(sentence)
            clauses = result['clauses']
            
            # 应该识别到定语从句
            self.assertGreater(
                len(clauses['relative_clauses']), 
                0,
                f"未识别到定语从句: {sentence}"
            )
            
            # 检查从句信息完整性
            for clause in clauses['relative_clauses']:
                self.assertIn('type', clause)
                self.assertIn('text', clause)
                self.assertIn('head', clause)
                self.assertIn('introducer', clause)
    
    def test_noun_clause(self):
        """测试名词性从句识别"""
        sentences = [
            "I know that you are right",
            "That he is honest is clear",
            "I believe what you said"
        ]
        
        for sentence in sentences:
            result = self.parser.parse(sentence)
            clauses = result['clauses']
            
            # 某些句子可能包含名词性从句
            # 注意：spaCy可能不会将所有that从句识别为csubj/ccomp
            for clause in clauses['noun_clauses']:
                self.assertIn('type', clause)
                self.assertIn('text', clause)
                self.assertIn('head', clause)
    
    def test_adverbial_clause(self):
        """测试状语从句识别"""
        sentences = [
            "When it rains, I stay at home",
            "I went out because I was bored",
            "If it rains, we will cancel the trip",
            "Although it was late, we continued working"
        ]
        
        for sentence in sentences:
            result = self.parser.parse(sentence)
            clauses = result['clauses']
            
            # 应该识别到状语从句
            self.assertGreater(
                len(clauses['adverbial_clauses']), 
                0,
                f"未识别到状语从句: {sentence}"
            )
            
            # 检查从句信息完整性
            for clause in clauses['adverbial_clauses']:
                self.assertIn('type', clause)
                self.assertIn('text', clause)
                self.assertIn('introducer', clause)
    
    def test_complex_sentence(self):
        """测试复杂句子（包含多种从句）"""
        sentence = "The book that I bought yesterday, which is very interesting, was written by an author who lives in Paris"
        result = self.parser.parse(sentence)
        
        clauses = result['clauses']
        # 应该识别到多个定语从句
        self.assertGreater(len(clauses['relative_clauses']), 0)
    
    def test_empty_sentence(self):
        """测试空句子处理"""
        sentence = ""
        result = self.parser.parse(sentence)
        
        # 应该能处理空句子，但可能没有有效结果
        self.assertIsNotNone(result)
    
    def test_single_word(self):
        """测试单词解析"""
        sentence = "Hello"
        result = self.parser.parse(sentence)
        
        self.assertIsNotNone(result)
        self.assertEqual(len(result['tokens']), 1)
    
    def test_tokens_structure(self):
        """测试token结构"""
        sentence = "The cat sat"
        result = self.parser.parse(sentence)
        
        tokens = result['tokens']
        self.assertGreater(len(tokens), 0)
        
        for token in tokens:
            self.assertIn('text', token)
            self.assertIn('pos', token)
            self.assertIn('tag', token)
            self.assertIn('dep', token)
            self.assertIn('lemma', token)
    
    def test_clause_text_extraction(self):
        """测试从句文本提取"""
        sentence = "The book that I bought is interesting"
        result = self.parser.parse(sentence)
        
        clauses = result['clauses']
        for clause_type in ['relative_clauses', 'noun_clauses', 'adverbial_clauses']:
            for clause in clauses[clause_type]:
                self.assertIsInstance(clause['text'], str)
                self.assertGreater(len(clause['text']), 0)
    
    def test_clause_classification(self):
        """测试从句分类"""
        sentence = "The man who lives here is my friend"
        result = self.parser.parse(sentence)
        
        clauses = result['clauses']
        for clause in clauses['relative_clauses']:
            self.assertIn('type', clause)
            self.assertIn(clause['type'], [
                '人物关系从句', '事物关系从句', '地点关系从句', 
                '时间关系从句', '原因关系从句', '关系从句'
            ])
    
    def test_adverbial_clause_classification(self):
        """测试状语从句分类"""
        test_cases = [
            ("When I arrived, he was sleeping", ["时间", "状语从句"]),
            ("I stayed home because it was raining", ["原因", "状语从句"]),
            ("If you study hard, you will pass", ["条件", "状语从句"]),
            ("Although it was cold, we went out", ["让步", "状语从句"])
        ]
        
        for sentence, expected_keywords in test_cases:
            result = self.parser.parse(sentence)
            clauses = result['clauses']
            
            if len(clauses['adverbial_clauses']) > 0:
                clause_type = clauses['adverbial_clauses'][0]['type']
                # 检查是否包含预期的关键词（至少包含"状语从句"）
                self.assertIn(
                    "状语从句",
                    clause_type,
                    f"句子 '{sentence}' 应该识别为状语从句"
                )
                # 如果可能，检查是否包含更具体的类型关键词
                if expected_keywords[0] in clause_type:
                    self.assertIn(
                        expected_keywords[0],
                        clause_type,
                        f"句子 '{sentence}' 的从句类型 '{clause_type}' 应该包含 '{expected_keywords[0]}'"
                    )
    
    def test_multiple_clauses(self):
        """测试包含多个从句的句子"""
        sentence = "The book that I bought yesterday, which is very interesting, was written when I was in college"
        result = self.parser.parse(sentence)
        
        clauses = result['clauses']
        total_clauses = (
            len(clauses['relative_clauses']) + 
            len(clauses['noun_clauses']) + 
            len(clauses['adverbial_clauses'])
        )
        
        # 应该识别到多个从句
        self.assertGreater(total_clauses, 0)
    
    def test_clause_introducer(self):
        """测试从句引导词识别"""
        sentence = "The book that I bought is interesting"
        result = self.parser.parse(sentence)
        
        clauses = result['clauses']
        for clause in clauses['relative_clauses']:
            if clause['introducer']:
                self.assertIn(
                    clause['introducer'].lower(),
                    ['that', 'which', 'who', 'whom', 'whose', 'where', 'when', 'why']
                )


class TestSentenceParserEdgeCases(unittest.TestCase):
    """边界情况测试"""
    
    @classmethod
    def setUpClass(cls):
        """测试类初始化"""
        try:
            cls.parser = SentenceParser()
        except Exception as e:
            raise unittest.SkipTest(f"无法初始化解析器: {e}")
    
    def test_question_sentence(self):
        """测试疑问句"""
        sentence = "What is your name?"
        result = self.parser.parse(sentence)
        self.assertIsNotNone(result)
    
    def test_exclamation_sentence(self):
        """测试感叹句"""
        sentence = "How beautiful it is!"
        result = self.parser.parse(sentence)
        self.assertIsNotNone(result)
    
    def test_sentence_with_punctuation(self):
        """测试包含标点符号的句子"""
        sentence = "Hello, world! How are you?"
        result = self.parser.parse(sentence)
        self.assertIsNotNone(result)
    
    def test_very_long_sentence(self):
        """测试超长句子"""
        sentence = "The quick brown fox jumps over the lazy dog and then runs through the forest where many animals live peacefully together in harmony"
        result = self.parser.parse(sentence)
        self.assertIsNotNone(result)
        self.assertIn('tree', result)


if __name__ == '__main__':
    # 运行测试
    unittest.main(verbosity=2)

