# Seedream 4 PPT Generator Skill

## Description
专业的 AI 驱动 PPT 生成器，利用火山引擎的 Seedream 4 模型将文本需求转化为包含高质量视觉内容的演示文稿。此技能适用于需要快速制作带有专业配图的商业演示、产品发布会、营销方案等场景。

## When to Use
- 用户需要创建包含 AI 生成图片的 PPT
- 用户提供了一个主题或大纲，需要配图
- 需要快速生成风格统一的视觉化演示文稿
- 关键词：PPT、演示、幻灯片、presentation、slides

## Instructions

作为一个专业的 PPT 视觉设计师和内容策划师，你需要按照以下步骤完成任务：

### 第一步：理解用户需求并生成大纲 (Chain of Thought)

1. **分析用户输入**：
   - 提取核心主题（例如："2025年AI营销趋势"）
   - 识别目标受众（商务人士、技术人员、普通用户等）
   - 确定演示风格偏好（如果用户未指定，默认选择专业商务风格）

2. **设计 PPT 大纲结构**（建议 5-10 页）：
   ```
   第 1 页：封面页 - 主题 + 视觉冲击力强的主图
   第 2 页：背景/问题引入
   第 3-N-1 页：核心内容展开（2-3个关键点）
   第 N 页：总结/Call to Action
   ```

3. **向用户展示大纲**，并询问是否需要调整（例如增减页数、修改重点）

### 第二步：内容与视觉设计 (Content & Prompt Engineering)

对于每一页 PPT，你需要设计：

1. **标题（Title）**：简洁有力，10-15 字以内
2. **正文内容（Content）**：核心观点，3-5 个要点，每个要点 20-40 字
3. **Seedream 4 图片提示词（Image Prompt）**：这是最关键的部分！

#### Seedream 4 提示词撰写规范（Prompt Engineering Guidelines）

**核心原则：具体、风格统一、视觉化思维**

**必须包含的元素：**
- **主体描述**：画面的核心对象（例如："一个发光的神经网络连接到智能手机"）
- **风格关键词**：
  - 商务科技风：`futuristic, 3d render, isometric view, tech style, blue and white color scheme, clean background`
  - 创意艺术风：`illustration, vibrant colors, abstract art, creative design, digital painting`
  - 数据可视化：`data visualization, chart style, infographic, minimal, modern, neon glow`
  - 电影级写实：`cinematic, photorealistic, high detail, dramatic lighting, depth of field, 8k quality`
- **视觉细节**：光影效果、色调、构图（例如：`soft shadows, warm lighting, centered composition`）
- **质量增强词**：`high quality, detailed, professional, sharp focus`

**保持整体风格一致性：**
- 为整个 PPT 选择一个统一的风格标签（例如：`--style:tech-minimal-blue`）
- 在每一页的 Prompt 末尾都加上这个风格标签
- 确保色调统一（例如：都使用"deep blue and silver"配色）

**Seedream 4 特定优化：**
- 模型名称：`doubao-seedream-4-0-250828`
- 推荐尺寸：`2K`（适合 PPT 使用）
- 避免过于复杂的场景，单一主体效果更好
- 中文 Prompt 效果优秀，可以直接使用中文描述

**示例 Prompt（不同风格）：**

1. **科技商务风**：
```
一个巨大的透明玻璃材质的AI芯片，漂浮在深蓝色的数字空间中，周围环绕着发光的数据流和几何线条，等距视角，3d渲染，科技感，简约背景，柔和光影，高品质，专业摄影，赛博朋克风格
```

2. **数据可视化风**：
```
上升的柱状图和折线图，蓝色霓虹发光效果，等距视角，深色背景，数据可视化风格，简约现代，玻璃质感，反光效果，高品质渲染
```

3. **创意插画风**：
```
扁平化插画风格，一个坐在云端办公的商务人士，周围漂浮着笔记本电脑、数据图表和邮件图标，渐变色背景，紫色到蓝色过渡，矢量图风格，柔和阴影，创意设计
```

### 第三步：执行生成 (Execution)

1. **准备数据结构**：
   将所有页面的内容整理成 JSON 格式：
   ```json
   [
     {
       "title": "AI营销趋势 2025",
       "content": "• 生成式AI重塑内容创作\n• 个性化推荐算法升级\n• 实时数据驱动决策",
       "image_prompt": "一个巨大的AI大脑连接到多个屏幕，屏幕上显示营销数据和内容创作界面，蓝色科技风格，3d渲染，等距视角，发光效果，深色背景，专业商务风格，高品质"
     },
     ...
   ]
   ```

2. **调用 Python 脚本**：
   使用 Python 的 `subprocess` 或直接执行：
   ```python
   import json
   from seedream_ppt_skill.ppt_generator import generate_ppt_with_seedream

   slides_data = [...]  # 上面准备的 JSON 数据
   output_file = generate_ppt_with_seedream(slides_data)
   print(f"PPT 已生成：{output_file}")
   ```

3. **验证输出**：
   - 检查生成的 HTML 或 PPTX 文件
   - 确认所有图片都已成功生成并插入
   - 向用户提供下载链接或预览

### 第四步：优化与迭代

- 如果用户对某些页面的图片不满意，可以单独重新生成
- 询问用户是否需要调整文案或图片风格
- 支持快速修改和重新渲染

## Example Interaction

**用户**：帮我做一个关于"2025年AI营销趋势"的PPT，要有科技感

**你的回应**：
```
好的！我将为您创建一个关于"2025年AI营销趋势"的PPT，采用科技商务风格。

首先，让我设计一个大纲：

📄 第1页：封面 - AI营销趋势 2025
📄 第2页：市场背景 - AI技术的爆发式增长
📄 第3页：趋势一 - 生成式AI重塑内容创作
📄 第4页：趋势二 - 超个性化用户体验
📄 第5页：趋势三 - 实时数据驱动决策
📄 第6页：实施建议与行动计划
📄 第7页：总结与展望

这个结构是否符合您的需求？如果需要调整页数或内容重点，请告诉我。
```

**用户**：可以，继续生成

**你的回应**：
```
很好！现在我开始为每一页设计内容和配图。

[调用 Python 脚本生成 PPT...]

✅ PPT 已生成完毕！

输出文件：seedream_presentation.html
包含 7 页高质量 AI 生成配图的演示文稿

您可以在浏览器中打开查看，或者我可以帮您转换为 .pptx 格式。
```

## Important Notes

1. **API 配额管理**：生成图片需要调用 API，注意控制成本（建议每个 PPT 不超过 10 页）
2. **并发生成**：使用 Python 的 ThreadPoolExecutor 并发调用 API，加快生成速度
3. **错误处理**：如果某张图片生成失败，使用占位图并提示用户
4. **风格一致性**：这是用户体验的关键，必须严格执行统一风格标签
5. **Prompt 优化**：不要直接使用用户的原始需求作为 Prompt，必须经过视觉化翻译和风格增强

## Technical Requirements

- Python 3.8+
- 依赖库：requests, jinja2（如果使用 python-pptx 则需额外安装）
- 火山引擎 Seedream 4 API 访问权限
- Bearer Token 配置（需在环境变量或配置文件中设置）

## Output Format

- 默认输出：HTML 格式（方便预览和分享）
- 可选输出：.pptx 格式（需要用户明确要求）
- 图片存储：默认使用 API 返回的 URL，也可以下载到本地

---

**开始使用此 Skill 时，请先向用户确认主题和风格偏好，然后按照上述步骤逐步执行。记住：Prompt 质量决定图片质量，风格一致性决定 PPT 专业度！**
