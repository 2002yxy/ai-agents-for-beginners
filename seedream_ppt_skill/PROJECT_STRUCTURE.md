# 📁 Seedream 4 PPT Generator - 项目结构

## 完整文件清单

```
seedream_ppt_skill/
│
├── 📘 核心文档
│   ├── SKILL.md              # Agent 指令文件 - 定义 AI 的思考和工作流程
│   ├── README.md             # 完整项目文档 - 详细使用说明和最佳实践
│   ├── QUICKSTART.md         # 快速开始指南 - 5分钟上手教程
│   └── PROJECT_STRUCTURE.md  # 本文件 - 项目结构说明
│
├── 🐍 Python 脚本
│   ├── ppt_generator.py      # 核心生成引擎 - API调用和PPT组装
│   └── example_usage.py      # 使用示例集 - 4个不同风格的完整示例
│
├── 🎨 模板和配置
│   ├── template.html         # HTML演示文稿模板 - 专业响应式设计
│   ├── requirements.txt      # Python依赖库清单
│   └── .gitignore           # Git忽略规则
│
└── 📂 输出目录（自动创建）
    └── output/               # 生成的PPT文件保存位置
```

---

## 核心文件说明

### 1. SKILL.md（8 KB）
**作用：** Claude Agent 的"大脑"

**内容：**
- Agent 的思考流程（Chain of Thought）
- Prompt 工程指南（最重要！）
- 与用户的交互范式
- 风格一致性保证机制

**关键价值：** 教会 Agent 如何把"模糊需求"转化为"高质量 Prompt"

---

### 2. ppt_generator.py（15 KB）
**作用：** 核心生成引擎

**功能模块：**
```python
1. API 调用层
   - call_seedream_api()       # 单张图片生成
   - batch_generate_images()   # 并发批量生成

2. PPT 组装层
   - render_html_presentation() # HTML渲染
   - generate_default_html()    # 默认模板

3. 主入口
   - generate_ppt_with_seedream() # 统一入口函数
```

**技术亮点：**
- ✅ 并发生成（ThreadPoolExecutor）
- ✅ 自动重试机制（指数退避）
- ✅ 错误处理和占位图
- ✅ 支持 HTML 和 PPTX 双格式

---

### 3. template.html（13 KB）
**作用：** 专业的 HTML 演示文稿模板

**设计特点：**
- 🎨 响应式设计（支持桌面/平板/手机）
- ✨ 优雅的动画效果（slideIn, hover）
- 📱 打印友好（支持导出PDF）
- 🚀 性能优化（图片懒加载）
- ⌨️ 快捷键支持（Home/End/Ctrl+P）

**CSS 变量系统：**
```css
--primary-gradient   # 主渐变色
--tech-gradient      # 科技风格色
--shadow-lg          # 大阴影
--shadow-md          # 中等阴影
```

---

### 4. example_usage.py（11 KB）
**作用：** 4个完整的使用示例

**示例列表：**
1. 商务科技风 - AI营销趋势（5页）
2. 创意插画风 - 新产品发布（4页）
3. 数据可视化风 - 年度业绩报告（5页）
4. 电影级写实风 - 品牌故事（4页）

**使用方式：**
```bash
python example_usage.py
# 然后选择 1-5（5 = 运行所有示例）
```

---

### 5. README.md（8 KB）
**作用：** 完整的项目文档

**章节结构：**
- 项目简介和特性
- 快速开始（安装、配置、运行）
- 详细使用方法（Agent交互 + Python API）
- Prompt 工程指南（含4种风格示例）
- 高级配置和参数调整
- 常见问题（FAQ）
- 最佳实践（受众分析、结构设计）
- 未来计划

---

### 6. QUICKSTART.md（4 KB）
**作用：** 5分钟快速上手教程

**内容：**
- 3步骤快速开始
- 内置示例运行
- Prompt 速查表
- 常见问题速查

---

## 工作流程图

```
用户需求
   │
   ▼
┌─────────────────────┐
│  Claude Agent       │
│  (读取 SKILL.md)    │ ◀── 生成大纲
│                     │ ◀── 设计 Prompt
│                     │ ◀── 调用 Python
└─────────────────────┘
   │
   ▼
┌─────────────────────┐
│  ppt_generator.py   │
│                     │ ◀── 并发调用 API
│                     │ ◀── 下载图片
│                     │ ◀── 渲染模板
└─────────────────────┘
   │
   ▼
┌─────────────────────┐
│  template.html      │
│                     │ ◀── 插入内容
│                     │ ◀── 插入图片
│                     │ ◀── 生成文件
└─────────────────────┘
   │
   ▼
output/seedream_ppt_YYYYMMDD_HHMMSS.html
```

---

## 技术栈

| 分类 | 技术 | 说明 |
|------|------|------|
| **AI 模型** | Seedream 4 | 火山引擎的图像生成模型 |
| **后端语言** | Python 3.8+ | 核心逻辑实现 |
| **HTTP 库** | requests | API 调用 |
| **并发** | ThreadPoolExecutor | 多线程并发生图 |
| **前端** | HTML5 + CSS3 + JS | 演示文稿渲染 |
| **可选库** | python-pptx | PPTX格式支持 |
| **可选库** | Jinja2 | 模板引擎（当前未使用） |

---

## 配置项总览

### 环境变量

```bash
SEEDREAM_API_KEY  # 火山引擎 API 密钥（必需）
```

### Python 配置（ppt_generator.py）

```python
# API 配置
SEEDREAM_API_URL = "https://ark.cn-beijing.volces.com/api/v3/images/generations"
SEEDREAM_MODEL = "doubao-seedream-4-0-250828"
DEFAULT_SIZE = "2K"  # 1K / 2K / 4K

# 性能配置
MAX_WORKERS = 5      # 并发线程数（建议 3-10）
MAX_RETRIES = 3      # 失败重试次数
RETRY_DELAY = 2      # 重试延迟（秒）

# 输出配置
OUTPUT_DIR = Path("./output")  # 输出目录
```

---

## 依赖关系

```
requirements.txt
├── requests>=2.31.0          # HTTP 请求（核心依赖）
├── python-pptx>=0.6.21       # PPTX 生成（可选）
├── Pillow>=10.0.0            # 图片处理（可选）
├── jinja2>=3.1.2             # 模板引擎（可选）
└── tqdm>=4.66.0              # 进度条（可选）
```

**最小依赖：** 仅需 `requests`，其他库为可选增强功能

---

## 扩展建议

### 短期增强（1周内可实现）

1. **配置文件支持**
   - 创建 `config.yaml` 统一管理配置
   - 支持多套 API Key 轮换

2. **样式主题包**
   - 创建 `themes/` 目录
   - 提供 3-5 套预设模板（商务、创意、学术等）

3. **命令行工具**
   ```bash
   ppt-gen --theme tech --title "我的PPT" --slides 5
   ```

### 中期增强（1个月内可实现）

1. **Reveal.js 集成**
   - 支持全屏演示模式
   - 添加翻页动画和快捷键

2. **图片缓存机制**
   - 相同 Prompt 不重复生成
   - 节省 API 调用成本

3. **批量处理**
   - 支持 CSV/Excel 批量输入
   - 一次生成多个 PPT

### 长期愿景（3-6个月）

1. **Web 界面**
   - Flask/FastAPI 后端
   - React/Vue 前端可视化编辑

2. **在线协作**
   - 多人同时编辑
   - 版本控制和历史记录

3. **多模态支持**
   - 语音生成演讲稿
   - 视频片段嵌入

---

## 性能指标

| 指标 | 数值 | 说明 |
|------|------|------|
| **单张图片生成时间** | 5-15秒 | 取决于网络和服务器负载 |
| **5页PPT总耗时** | 30-60秒 | 并发生成（5个线程） |
| **10页PPT总耗时** | 60-120秒 | 分两批并发生成 |
| **HTML文件大小** | 20-50 KB | 不包含图片（图片为URL） |
| **内存占用** | <100 MB | Python 进程 |

---

## 安全注意事项

1. ⚠️ **API Key 保护**
   - 不要将 API Key 提交到 Git
   - 使用环境变量或密钥管理服务

2. ⚠️ **输入验证**
   - 检查 Prompt 长度（建议 <500 字符）
   - 过滤敏感词汇

3. ⚠️ **速率限制**
   - 遵守 API 调用频率限制
   - 实现请求队列和限流

4. ⚠️ **成本控制**
   - 监控 API 调用次数
   - 设置每日/每月配额上限

---

## 维护清单

### 日常维护
- [ ] 检查 API 调用成功率
- [ ] 监控生成速度
- [ ] 收集用户反馈

### 每周维护
- [ ] 更新依赖库版本
- [ ] 检查模板兼容性
- [ ] 清理临时文件

### 每月维护
- [ ] 优化 Prompt 模板库
- [ ] 更新文档和示例
- [ ] 性能调优

---

## 📞 贡献指南

欢迎贡献代码、报告问题或提出建议！

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

---

**🎉 项目结构一目了然，开始你的创作之旅吧！**
