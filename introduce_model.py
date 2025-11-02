#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
AI 模型自我介绍模块
用于提供 Claude AI 助手的详细介绍信息
"""


class ModelIntroduction:
    """AI 模型介绍类"""
    
    def __init__(self):
        self.name = "Claude"
        self.developer = "Anthropic"
        self.version = "Claude 3.5 Sonnet"
        
    def get_basic_info(self):
        """获取基本信息"""
        return {
            "名称": self.name,
            "开发者": self.developer,
            "版本": self.version,
            "类型": "大型语言模型 (LLM)"
        }
    
    def get_capabilities(self):
        """获取能力介绍"""
        return [
            "自然语言理解与生成",
            "代码编写与调试",
            "文本分析与总结",
            "问题解答与推理",
            "多语言支持（包括中文）",
            "创意写作与内容创作",
            "数据分析与可视化建议",
            "技术文档编写"
        ]
    
    def get_features(self):
        """获取特点介绍"""
        return [
            "安全可靠：经过严格的安全训练，遵循 Constitutional AI 原则",
            "准确高效：提供准确、有帮助的回答",
            "上下文理解：能够理解复杂的上下文信息",
            "长文本处理：支持处理长文档和复杂任务",
            "实时交互：支持流畅的对话体验"
        ]
    
    def introduce(self):
        """完整的自我介绍"""
        intro = f"""
╔════════════════════════════════════════════════════════════╗
║                    AI 模型自我介绍                         ║
╚════════════════════════════════════════════════════════════╝

你好！我是 {self.name}，一个由 {self.developer} 开发的先进 AI 助手。

【基本信息】
"""
        basic_info = self.get_basic_info()
        for key, value in basic_info.items():
            intro += f"  • {key}: {value}\n"
        
        intro += "\n【核心能力】\n"
        for capability in self.get_capabilities():
            intro += f"  ✓ {capability}\n"
        
        intro += "\n【主要特点】\n"
        for feature in self.get_features():
            intro += f"  ★ {feature}\n"
        
        intro += """
【工作原理】
我是一个基于深度学习的大型语言模型，通过海量文本数据训练而成。
我能够理解自然语言，进行推理分析，并生成有帮助的回答。我的设计
注重安全性和有用性，致力于为用户提供准确、可靠的协助。

【使用场景】
  • 软件开发与代码审查
  • 内容创作与编辑
  • 学习辅导与知识问答
  • 数据分析与决策支持
  • 文档编写与翻译
  • 创意构思与头脑风暴

【设计理念】
我遵循 Anthropic 的 Constitutional AI 理念，这意味着我在设计时
就考虑了安全性、有用性和诚实性。我会尽力提供准确的信息，承认
自己的局限性，并拒绝有害的请求。

【交互方式】
你可以用自然语言与我交流，无论是中文还是英文。我会尽力理解你的
需求，提供清晰、有用的回答。如果遇到不确定的问题，我会诚实地
告诉你，而不是编造答案。

感谢你使用我的服务！如有任何问题，欢迎随时提问。

╔════════════════════════════════════════════════════════════╗
║            希望我能为你提供有价值的帮助！                  ║
╚════════════════════════════════════════════════════════════╝
"""
        return intro


def main():
    """主函数"""
    model = ModelIntroduction()
    print(model.introduce())
    
    print("\n" + "="*60)
    print("互动问答环节")
    print("="*60)
    print("\n你想了解关于我的哪些方面？")
    print("1. 基本信息")
    print("2. 核心能力")
    print("3. 主要特点")
    print("4. 退出")
    
    while True:
        try:
            choice = input("\n请输入选项 (1-4): ").strip()
            
            if choice == "1":
                print("\n【基本信息】")
                for key, value in model.get_basic_info().items():
                    print(f"  {key}: {value}")
                    
            elif choice == "2":
                print("\n【核心能力】")
                for capability in model.get_capabilities():
                    print(f"  • {capability}")
                    
            elif choice == "3":
                print("\n【主要特点】")
                for feature in model.get_features():
                    print(f"  • {feature}")
                    
            elif choice == "4":
                print("\n感谢使用！再见！")
                break
                
            else:
                print("无效的选项，请输入 1-4")
                
        except KeyboardInterrupt:
            print("\n\n程序已退出。再见！")
            break
        except EOFError:
            break


if __name__ == "__main__":
    main()
