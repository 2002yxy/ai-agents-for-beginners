# 🚀 快速开始指南

## 5 分钟上手 Seedream 4 PPT Generator

### 步骤 1：安装依赖（1 分钟）

```bash
cd seedream_ppt_skill
pip install -r requirements.txt
```

### 步骤 2：配置 API 密钥（1 分钟）

**方式一：环境变量（推荐）**

```bash
export SEEDREAM_API_KEY="your-api-key-here"
```

**方式二：直接修改代码**

编辑 `ppt_generator.py`，找到第 28 行：

```python
SEEDREAM_API_KEY = os.environ.get(
    "SEEDREAM_API_KEY",
    "your-api-key-here"  # 替换为你的 API Key
)
```

### 步骤 3：运行测试（3 分钟）

```bash
python ppt_generator.py
```

**输出：**
- 生成 3 页示例 PPT
- 保存在 `./output/seedream_ppt_YYYYMMDD_HHMMSS.html`
- 在浏览器中打开即可查看

---

## 💡 快速使用示例

### 方法 1：使用内置示例

```bash
python example_usage.py
```

选择你想要生成的 PPT 类型（1-5），脚本会自动生成。

### 方法 2：自定义内容

创建一个新的 Python 文件 `my_ppt.py`：

```python
from ppt_generator import generate_ppt_with_seedream

slides = [
    {
        "title": "我的第一个 AI PPT",
        "content": "• 这是第一页\n• 内容非常简单\n• 但图片很酷",
        "image_prompt": "科技感的AI芯片，蓝色霓虹灯光，3d渲染，高品质"
    },
    {
        "title": "第二页",
        "content": "• 添加更多内容\n• 保持风格一致",
        "image_prompt": "数据可视化图表，蓝色霓虹灯光，3d渲染，高品质"
    }
]

output = generate_ppt_with_seedream(slides)
print(f"完成！文件：{output}")
```

运行：

```bash
python my_ppt.py
```

---

## 🎯 Prompt 速查表

| 场景 | 推荐 Prompt 模板 |
|------|------------------|
| **商务科技** | `[主体] + 3d渲染 + 等距视角 + 蓝色霓虹 + 科技感 + 高品质` |
| **数据图表** | `[图表类型] + 发光效果 + 深色背景 + 数据可视化 + 玻璃质感` |
| **创意插画** | `[场景] + 扁平化风格 + 渐变色背景 + 矢量图 + 柔和阴影` |
| **写实摄影** | `[场景] + 电影级光影 + 景深效果 + 写实风格 + 8k高清` |

### 示例：

```python
# 商务科技风
"透明的AI芯片漂浮在数字空间，3d渲染，等距视角，蓝色霓虹，科技感，高品质"

# 数据图表风
"上升的柱状图，发光效果，深色背景，数据可视化，玻璃质感"

# 创意插画风
"机器人和人类握手，扁平化风格，渐变色背景，矢量图，柔和阴影"

# 写实摄影风
"商务人士俯瞰城市夜景，电影级光影，景深效果，写实风格，8k高清"
```

---

## ⚠️ 常见问题速查

### Q: 安装依赖失败？

```bash
# 尝试使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q: API 调用失败？

1. 检查 API Key 是否正确
2. 检查网络连接
3. 查看控制台错误信息

### Q: 生成速度慢？

在 `ppt_generator.py` 中增加并发数：

```python
MAX_WORKERS = 10  # 默认是 5
```

### Q: 图片风格不一致？

在所有 Prompt 末尾加上统一的风格标签：

```python
"[你的描述] + 蓝色科技风格 + 3d渲染 + 高品质"
```

---

## 📚 下一步

- 📖 阅读完整文档：[README.md](README.md)
- 🎨 学习 Prompt 工程：[SKILL.md](SKILL.md)
- 💻 查看更多示例：[example_usage.py](example_usage.py)

---

**🎉 现在你已经准备好创建你的第一个 AI 驱动的 PPT 了！**

有问题？查看 [README.md](README.md) 的常见问题部分。
