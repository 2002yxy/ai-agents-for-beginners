#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Seedream 4 PPT Generator - 核心生成引擎

功能：
1. 调用火山引擎 Seedream 4 API 批量生成图片
2. 支持并发生成，提升速度
3. 将图片和文本内容组装成 HTML 或 PPTX 文件
4. 错误处理和重试机制
"""

import os
import json
import time
import requests
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Optional
from datetime import datetime


# =========================
# 配置项
# =========================

# 火山引擎 Seedream 4 API 配置
SEEDREAM_API_URL = "https://ark.cn-beijing.volces.com/api/v3/images/generations"
SEEDREAM_API_KEY = os.environ.get(
    "SEEDREAM_API_KEY",
    "4043ce72-bc2a-4b56-8f3d-8cf3bfff76e6"  # 默认使用用户提供的 token（生产环境应使用环境变量）
)
SEEDREAM_MODEL = "doubao-seedream-4-0-250828"

# 生成配置
DEFAULT_SIZE = "2K"  # 2K 分辨率适合 PPT
MAX_WORKERS = 5      # 并发线程数
MAX_RETRIES = 3      # API 调用失败时的最大重试次数
RETRY_DELAY = 2      # 重试延迟（秒）

# 输出配置
OUTPUT_DIR = Path("./output")
OUTPUT_DIR.mkdir(exist_ok=True)


# =========================
# Seedream 4 API 调用
# =========================

def call_seedream_api(prompt: str, size: str = DEFAULT_SIZE, retries: int = MAX_RETRIES) -> Optional[str]:
    """
    调用 Seedream 4 API 生成单张图片

    Args:
        prompt: 图片描述提示词
        size: 图片尺寸（1K, 2K, 4K）
        retries: 重试次数

    Returns:
        图片 URL 或 None（失败时）
    """
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {SEEDREAM_API_KEY}"
    }

    payload = {
        "model": SEEDREAM_MODEL,
        "prompt": prompt,
        "sequential_image_generation": "disabled",
        "response_format": "url",
        "size": size,
        "stream": False,
        "watermark": True  # 根据需求可以设置为 False
    }

    for attempt in range(retries):
        try:
            print(f"🎨 正在生成图片: {prompt[:50]}..." + ("（重试中...）" if attempt > 0 else ""))

            response = requests.post(
                SEEDREAM_API_URL,
                headers=headers,
                json=payload,
                timeout=60
            )

            if response.status_code == 200:
                result = response.json()
                # 根据 API 返回格式提取图片 URL（需要根据实际返回调整）
                if "data" in result and len(result["data"]) > 0:
                    image_url = result["data"][0].get("url")
                    if image_url:
                        print(f"✅ 图片生成成功")
                        return image_url

                print(f"⚠️ API 返回格式异常: {result}")

            else:
                print(f"❌ API 调用失败 (HTTP {response.status_code}): {response.text}")

        except requests.exceptions.Timeout:
            print(f"⏱️ 请求超时（第 {attempt + 1}/{retries} 次）")

        except Exception as e:
            print(f"❌ 发生错误: {str(e)}")

        if attempt < retries - 1:
            time.sleep(RETRY_DELAY * (attempt + 1))  # 指数退避

    print(f"💔 图片生成失败，已达到最大重试次数")
    return None


def batch_generate_images(prompts: List[str]) -> List[Optional[str]]:
    """
    并发批量生成图片

    Args:
        prompts: 提示词列表

    Returns:
        图片 URL 列表（失败的位置为 None）
    """
    print(f"\n{'='*60}")
    print(f"开始批量生成 {len(prompts)} 张图片（并发数：{MAX_WORKERS}）")
    print(f"{'='*60}\n")

    results = [None] * len(prompts)

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # 提交所有任务
        future_to_index = {
            executor.submit(call_seedream_api, prompt): i
            for i, prompt in enumerate(prompts)
        }

        # 收集结果
        for future in as_completed(future_to_index):
            index = future_to_index[future]
            try:
                image_url = future.result()
                results[index] = image_url
            except Exception as e:
                print(f"❌ 任务 {index} 执行异常: {str(e)}")
                results[index] = None

    success_count = sum(1 for url in results if url is not None)
    print(f"\n✅ 批量生成完成: {success_count}/{len(prompts)} 成功\n")

    return results


# =========================
# PPT 组装
# =========================

def render_html_presentation(slides_data: List[Dict]) -> str:
    """
    将幻灯片数据渲染成 HTML 演示文稿

    Args:
        slides_data: 包含 title, content, image_url 的字典列表

    Returns:
        HTML 内容字符串
    """
    # 读取模板文件（如果存在）
    template_path = Path(__file__).parent / "template.html"

    if template_path.exists():
        with open(template_path, "r", encoding="utf-8") as f:
            template = f.read()

        # 简单的模板替换（生产环境建议使用 Jinja2）
        slides_html = ""
        for i, slide in enumerate(slides_data):
            slide_html = f"""
            <div class="slide" data-slide="{i+1}">
                <h1>{slide['title']}</h1>
                <div class="content-wrapper">
                    <div class="image-container">
                        <img src="{slide['image_url']}" alt="{slide['title']}" onerror="this.src='https://via.placeholder.com/1920x1080?text=Image+Not+Available'">
                    </div>
                    <div class="text-content">
                        <p>{slide['content'].replace(chr(10), '<br>')}</p>
                    </div>
                </div>
            </div>
            """
            slides_html += slide_html

        html_content = template.replace("{{SLIDES_CONTENT}}", slides_html)
        html_content = html_content.replace("{{TOTAL_SLIDES}}", str(len(slides_data)))

    else:
        # 使用内置的简单模板
        html_content = generate_default_html(slides_data)

    return html_content


def generate_default_html(slides_data: List[Dict]) -> str:
    """
    生成默认的 HTML 演示文稿（当模板文件不存在时）
    """
    slides_html = ""
    for i, slide in enumerate(slides_data):
        # 处理图片失败的情况
        image_url = slide.get('image_url') or 'https://via.placeholder.com/1920x1080?text=Image+Generation+Failed'

        slides_html += f"""
        <div class="slide">
            <h1>{slide['title']}</h1>
            <img src="{image_url}" alt="{slide['title']}"
                 onerror="this.src='https://via.placeholder.com/1920x1080?text=Image+Not+Available'"
                 style="width: 100%; max-height: 60vh; object-fit: contain; margin: 20px 0;">
            <div class="content">
                <p style="white-space: pre-line;">{slide['content']}</p>
            </div>
        </div>
        """

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Seedream 4 AI 演示文稿</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Microsoft YaHei', 'PingFang SC', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 40px 20px;
        }}

        .slide {{
            background: white;
            border-radius: 16px;
            padding: 60px;
            margin-bottom: 40px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            animation: slideIn 0.6s ease-out;
        }}

        @keyframes slideIn {{
            from {{
                opacity: 0;
                transform: translateY(30px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}

        h1 {{
            font-size: 48px;
            margin-bottom: 30px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}

        .content {{
            font-size: 20px;
            line-height: 1.8;
            color: #555;
        }}

        img {{
            border-radius: 12px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
        }}

        .footer {{
            text-align: center;
            color: white;
            padding: 40px;
            font-size: 14px;
        }}

        @media print {{
            .slide {{
                page-break-after: always;
                margin: 0;
                box-shadow: none;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        {slides_html}
    </div>
    <div class="footer">
        Generated by Seedream 4 AI PPT Generator | {datetime.now().strftime('%Y-%m-%d %H:%M')}
    </div>
</body>
</html>"""

    return html


# =========================
# 主入口函数
# =========================

def generate_ppt_with_seedream(slides_data: List[Dict], output_format: str = "html") -> str:
    """
    使用 Seedream 4 生成完整的 PPT

    Args:
        slides_data: 幻灯片数据列表，每个元素包含：
            - title: 标题
            - content: 正文内容
            - image_prompt: Seedream 4 图片生成提示词
        output_format: 输出格式 ("html" 或 "pptx")

    Returns:
        生成的文件路径
    """
    print("\n" + "="*60)
    print("🚀 Seedream 4 PPT Generator 启动")
    print("="*60)

    # 1. 提取所有 Prompt
    prompts = [slide['image_prompt'] for slide in slides_data]

    # 2. 批量生成图片
    image_urls = batch_generate_images(prompts)

    # 3. 将图片 URL 回填到数据中
    for i, slide in enumerate(slides_data):
        slide['image_url'] = image_urls[i] or 'https://via.placeholder.com/1920x1080?text=Failed+to+Generate'

    # 4. 生成输出文件
    if output_format == "html":
        html_content = render_html_presentation(slides_data)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = OUTPUT_DIR / f"seedream_ppt_{timestamp}.html"

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(html_content)

        print(f"\n✅ PPT 生成完成！")
        print(f"📁 文件路径: {output_file.absolute()}")
        print(f"🌐 在浏览器中打开即可查看")

    elif output_format == "pptx":
        # PPTX 格式需要 python-pptx 库
        try:
            from pptx import Presentation
            from pptx.util import Inches, Pt
            import io
            from PIL import Image

            prs = Presentation()
            prs.slide_width = Inches(16)
            prs.slide_height = Inches(9)

            for slide_data in slides_data:
                slide_layout = prs.slide_layouts[6]  # 空白布局
                slide = prs.slides.add_slide(slide_layout)

                # 添加标题
                title_box = slide.shapes.add_textbox(
                    Inches(0.5), Inches(0.5), Inches(15), Inches(1)
                )
                title_frame = title_box.text_frame
                title_frame.text = slide_data['title']
                title_frame.paragraphs[0].font.size = Pt(44)
                title_frame.paragraphs[0].font.bold = True

                # 添加图片（需要下载）
                if slide_data['image_url'] and not slide_data['image_url'].startswith('https://via.placeholder.com'):
                    try:
                        img_response = requests.get(slide_data['image_url'], timeout=30)
                        img = Image.open(io.BytesIO(img_response.content))
                        img_path = OUTPUT_DIR / f"temp_img_{id(slide_data)}.png"
                        img.save(img_path)
                        slide.shapes.add_picture(
                            str(img_path), Inches(0.5), Inches(2), width=Inches(15)
                        )
                        img_path.unlink()  # 删除临时文件
                    except Exception as e:
                        print(f"⚠️ 图片下载失败: {e}")

                # 添加内容
                content_box = slide.shapes.add_textbox(
                    Inches(0.5), Inches(6.5), Inches(15), Inches(2)
                )
                content_frame = content_box.text_frame
                content_frame.text = slide_data['content']
                content_frame.paragraphs[0].font.size = Pt(18)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = OUTPUT_DIR / f"seedream_ppt_{timestamp}.pptx"
            prs.save(output_file)

            print(f"\n✅ PPTX 生成完成！")
            print(f"📁 文件路径: {output_file.absolute()}")

        except ImportError:
            print("❌ 错误：需要安装 python-pptx 库才能生成 PPTX 格式")
            print("请运行：pip install python-pptx pillow")
            return None

    else:
        raise ValueError(f"不支持的输出格式: {output_format}")

    return str(output_file.absolute())


# =========================
# 测试代码
# =========================

if __name__ == "__main__":
    # 测试数据
    test_slides = [
        {
            "title": "AI 营销趋势 2025",
            "content": "• 生成式AI重塑内容创作\n• 个性化推荐算法升级\n• 实时数据驱动决策",
            "image_prompt": "一个巨大的透明玻璃材质的AI芯片，漂浮在深蓝色的数字空间中，周围环绕着发光的数据流和几何线条，等距视角，3d渲染，科技感，简约背景，柔和光影，高品质，专业摄影，赛博朋克风格"
        },
        {
            "title": "市场规模",
            "content": "• 2025年AI营销市场预计达到500亿美元\n• 年复合增长率达到35%\n• 中国市场占比25%",
            "image_prompt": "上升的柱状图和折线图，蓝色霓虹发光效果，等距视角，深色背景，数据可视化风格，简约现代，玻璃质感，反光效果，高品质渲染"
        },
        {
            "title": "技术应用",
            "content": "• 智能内容生成\n• 精准用户画像\n• 自动化营销流程",
            "image_prompt": "扁平化插画风格，一个坐在云端办公的商务人士，周围漂浮着笔记本电脑、数据图表和邮件图标，渐变色背景，紫色到蓝色过渡，矢量图风格，柔和阴影，创意设计"
        }
    ]

    # 生成 PPT
    output_path = generate_ppt_with_seedream(test_slides, output_format="html")
    print(f"\n🎉 测试完成！输出文件: {output_path}")
