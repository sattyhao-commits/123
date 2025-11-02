#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试模块介绍功能
"""

import unittest
from introduce_model import ModelIntroduction


class TestModelIntroduction(unittest.TestCase):
    """测试 ModelIntroduction 类"""
    
    def setUp(self):
        """初始化测试"""
        self.model = ModelIntroduction()
    
    def test_basic_info(self):
        """测试基本信息"""
        info = self.model.get_basic_info()
        self.assertIsInstance(info, dict)
        self.assertIn("名称", info)
        self.assertIn("开发者", info)
        self.assertIn("版本", info)
        self.assertIn("类型", info)
        self.assertEqual(info["名称"], "Claude")
        self.assertEqual(info["开发者"], "Anthropic")
    
    def test_capabilities(self):
        """测试能力列表"""
        capabilities = self.model.get_capabilities()
        self.assertIsInstance(capabilities, list)
        self.assertGreater(len(capabilities), 0)
        self.assertTrue(any("自然语言" in cap for cap in capabilities))
        self.assertTrue(any("代码" in cap for cap in capabilities))
    
    def test_features(self):
        """测试特点列表"""
        features = self.model.get_features()
        self.assertIsInstance(features, list)
        self.assertGreater(len(features), 0)
        self.assertTrue(any("安全" in feat for feat in features))
    
    def test_introduce(self):
        """测试完整介绍"""
        intro = self.model.introduce()
        self.assertIsInstance(intro, str)
        self.assertIn("Claude", intro)
        self.assertIn("Anthropic", intro)
        self.assertIn("能力", intro)
        self.assertIn("特点", intro)
    
    def test_name_attribute(self):
        """测试名称属性"""
        self.assertEqual(self.model.name, "Claude")
    
    def test_developer_attribute(self):
        """测试开发者属性"""
        self.assertEqual(self.model.developer, "Anthropic")
    
    def test_version_attribute(self):
        """测试版本属性"""
        self.assertIsInstance(self.model.version, str)
        self.assertIn("Claude", self.model.version)


if __name__ == "__main__":
    unittest.main()
