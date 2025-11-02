# 使用指南

## 快速开始

### 运行程序

```bash
python3 introduce_model.py
```

### 程序功能

程序启动后会：
1. 显示完整的 AI 模型介绍
2. 提供交互式菜单，让你深入了解不同方面的信息

## 使用示例

### 示例 1：查看完整介绍

```bash
python3 introduce_model.py
```

程序会自动显示包含以下内容的完整介绍：
- 基本信息（名称、开发者、版本等）
- 核心能力列表
- 主要特点
- 工作原理
- 使用场景
- 设计理念
- 交互方式

### 示例 2：在代码中使用

```python
from introduce_model import ModelIntroduction

# 创建模型介绍实例
model = ModelIntroduction()

# 获取基本信息
info = model.get_basic_info()
print(f"模型名称: {info['名称']}")
print(f"开发者: {info['开发者']}")

# 获取能力列表
capabilities = model.get_capabilities()
print("\n核心能力:")
for cap in capabilities:
    print(f"  - {cap}")

# 获取特点列表
features = model.get_features()
print("\n主要特点:")
for feat in features:
    print(f"  - {feat}")

# 获取完整介绍
full_intro = model.introduce()
print(full_intro)
```

### 示例 3：运行测试

```bash
python3 test_introduce_model.py
```

这将运行所有单元测试，确保代码功能正常。

## API 参考

### ModelIntroduction 类

#### 方法

- `__init__()`: 初始化模型介绍实例
- `get_basic_info()`: 返回包含基本信息的字典
- `get_capabilities()`: 返回核心能力列表
- `get_features()`: 返回主要特点列表
- `introduce()`: 返回格式化的完整介绍文本

#### 属性

- `name`: 模型名称
- `developer`: 开发者名称
- `version`: 版本信息

## 交互式菜单选项

运行程序后，你可以选择：

1. **基本信息** - 查看模型的名称、开发者、版本等信息
2. **核心能力** - 查看模型支持的各项能力
3. **主要特点** - 查看模型的独特特点
4. **退出** - 退出程序

## 技术细节

- **语言**: Python 3
- **编码**: UTF-8
- **依赖**: 无外部依赖，使用 Python 标准库
- **兼容性**: Python 3.6+

## 常见问题

### Q: 如何修改模型信息？

A: 编辑 `introduce_model.py` 文件中 `ModelIntroduction` 类的 `__init__` 方法和相关方法。

### Q: 可以添加更多语言支持吗？

A: 可以通过扩展 `ModelIntroduction` 类，添加不同语言版本的方法。

### Q: 如何自定义输出格式？

A: 修改 `introduce()` 方法中的字符串格式化部分。

## 贡献

欢迎提交问题和改进建议！

## 许可证

本项目遵循开源许可证。
