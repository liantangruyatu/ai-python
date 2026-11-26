#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
词云图生成器
支持从文本文件或字符串生成词云图
"""

import jieba
import jieba.analyse
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from PIL import Image
import numpy as np
import os
import re
from collections import Counter


class WordCloudGenerator:
    """词云图生成器类"""
    
    def __init__(self, font_path=None, width=800, height=400, background_color='white'):
        """
        初始化词云生成器
        
        参数:
            font_path: 字体文件路径，用于显示中文
            width: 图片宽度
            height: 图片高度
            background_color: 背景颜色
        """
        self.width = width
        self.height = height
        self.background_color = background_color
        
        # 设置中文字体
        if font_path and os.path.exists(font_path):
            self.font_path = font_path
        else:
            # 尝试常见的中文字体路径
            possible_fonts = [
                'C:/Windows/Fonts/simhei.ttf',  # Windows 黑体
                'C:/Windows/Fonts/simsun.ttc',  # Windows 宋体
                'C:/Windows/Fonts/msyh.ttc',    # Windows 微软雅黑
                '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',  # Linux
                '/System/Library/Fonts/PingFang.ttc',  # macOS
            ]
            self.font_path = None
            for font in possible_fonts:
                if os.path.exists(font):
                    self.font_path = font
                    break
            
            if not self.font_path:
                print("警告: 未找到中文字体，中文可能显示为方框")
                self.font_path = None
    
    def preprocess_text(self, text):
        """
        预处理文本：去除标点符号、数字、空格等
        """
        # 去除标点符号和数字
        text = re.sub(r'[^\u4e00-\u9fa5a-zA-Z]', ' ', text)
        # 去除多余空格
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    def extract_keywords(self, text, top_k=100):
        """
        使用jieba提取关键词
        
        参数:
            text: 输入文本
            top_k: 返回前k个关键词
        
        返回:
            关键词列表，格式为 [(词, 权重), ...]
        """
        keywords = jieba.analyse.extract_tags(text, topK=top_k, withWeight=True)
        return keywords
    
    def segment_text(self, text):
        """
        使用jieba进行中文分词
        
        参数:
            text: 输入文本
        
        返回:
            分词后的字符串（空格分隔）
        """
        # 添加自定义词典（如果有）
        # jieba.load_userdict('user_dict.txt')
        
        words = jieba.cut(text)
        # 过滤停用词
        stopwords = self.get_stopwords()
        filtered_words = [w for w in words if w not in stopwords and len(w) > 1]
        return ' '.join(filtered_words)
    
    def get_stopwords(self):
        """
        获取停用词表
        """
        stopwords = set([
            '的', '了', '在', '是', '我', '有', '和', '就', '不', '人', '都', '一', '一个', '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好', '自己', '这', '那', '这些', '那些', '这个', '那个', '之', '与', '及', '等', '或', '但', '而', '如果', '因为', '所以', '虽然', '但是', '可以', '需要', '进行', '通过', '对', '将', '还', '被', '让', '把', '给', '为', '以', '于', '则', '即', '便', '仍', '又', '如', '其', '它', '他', '她', '们', '我们', '你们', '他们', '她们', '它们', '这里', '那里', '哪里', '什么', '怎么', '为什么', '如何', '谁', '哪', '个', '种', '类', '些', '者', '家', '员', '性', '化', '学', '中', '大', '小', '多', '少', '高', '低', '长', '短', '来', '过', '下', '前', '后', '内', '外', '里', '间', '边', '面', '头', '部', '身', '体', '心', '手', '眼', '口', '声', '地', '得', '着', '过', '吗', '呢', '吧', '啊', '哦', '嗯', '唉', '哈', '哼'
        ])
        return stopwords
    
    def generate_from_text(self, text, output_path='wordcloud.png', mask_path=None, colormap='viridis'):
        """
        从文本生成词云图
        
        参数:
            text: 输入文本
            output_path: 输出图片路径
            mask_path: 蒙版图片路径（可选）
            colormap: 颜色映射
        
        返回:
            WordCloud 对象
        """
        # 预处理文本
        processed_text = self.preprocess_text(text)
        
        # 分词
        segmented_text = self.segment_text(processed_text)
        
        # 准备词云参数
        wc_params = {
            'width': self.width,
            'height': self.height,
            'background_color': self.background_color,
            'colormap': colormap,
            'max_words': 200,
            'max_font_size': 150,
            'random_state': 42,
            'prefer_horizontal': 0.9,
        }
        
        if self.font_path:
            wc_params['font_path'] = self.font_path
        
        # 如果有蒙版图片
        if mask_path and os.path.exists(mask_path):
            mask = np.array(Image.open(mask_path))
            wc_params['mask'] = mask
            wc_params['contour_width'] = 3
            wc_params['contour_color'] = 'steelblue'
        
        # 生成词云
        wordcloud = WordCloud(**wc_params)
        wordcloud.generate(segmented_text)
        
        # 保存图片
        wordcloud.to_file(output_path)
        print(f"词云图已保存至: {output_path}")
        
        return wordcloud
    
    def generate_from_frequencies(self, word_freq, output_path='wordcloud.png', mask_path=None, colormap='viridis'):
        """
        从词频字典生成词云图
        
        参数:
            word_freq: 词频字典，格式为 {词: 频次, ...}
            output_path: 输出图片路径
            mask_path: 蒙版图片路径（可选）
            colormap: 颜色映射
        
        返回:
            WordCloud 对象
        """
        # 准备词云参数
        wc_params = {
            'width': self.width,
            'height': self.height,
            'background_color': self.background_color,
            'colormap': colormap,
            'max_words': 200,
            'max_font_size': 150,
            'random_state': 42,
        }
        
        if self.font_path:
            wc_params['font_path'] = self.font_path
        
        # 如果有蒙版图片
        if mask_path and os.path.exists(mask_path):
            mask = np.array(Image.open(mask_path))
            wc_params['mask'] = mask
            wc_params['contour_width'] = 3
            wc_params['contour_color'] = 'steelblue'
        
        # 生成词云
        wordcloud = WordCloud(**wc_params)
        wordcloud.generate_from_frequencies(word_freq)
        
        # 保存图片
        wordcloud.to_file(output_path)
        print(f"词云图已保存至: {output_path}")
        
        return wordcloud
    
    def display(self, wordcloud, title='词云图'):
        """
        显示词云图
        
        参数:
            wordcloud: WordCloud 对象
            title: 图表标题
        """
        plt.figure(figsize=(15, 8))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title(title, fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.show()
    
    def analyze_text(self, text, top_k=20):
        """
        分析文本，返回词频统计
        
        参数:
            text: 输入文本
            top_k: 返回前k个高频词
        
        返回:
            词频列表，格式为 [(词, 频次), ...]
        """
        # 预处理
        processed_text = self.preprocess_text(text)
        
        # 分词
        words = jieba.cut(processed_text)
        
        # 过滤停用词和单字
        stopwords = self.get_stopwords()
        filtered_words = [w for w in words if w not in stopwords and len(w) > 1]
        
        # 统计词频
        word_freq = Counter(filtered_words)
        
        return word_freq.most_common(top_k)


def demo():
    """
    演示函数：使用示例文本生成词云图
    """
    # 示例文本 - 关于人工智能的中文文章
    sample_text = """
    人工智能（Artificial Intelligence，简称AI）是计算机科学的一个分支，它企图了解智能的实质，并生产出一种新的能以人类智能相似的方式做出反应的智能机器。
    
    人工智能的研究包括机器人、语言识别、图像识别、自然语言处理和专家系统等。人工智能从诞生以来，理论和技术日益成熟，应用领域也不断扩大。
    
    机器学习是人工智能的一个重要子领域。它使计算机能够在没有明确编程的情况下从数据中学习。深度学习是机器学习的一个分支，它使用神经网络来模拟人脑的工作方式。
    
    人工智能在医疗、金融、教育、交通等领域都有广泛的应用。在医疗领域，AI可以帮助医生诊断疾病、分析医学影像。在金融领域，AI用于风险评估、欺诈检测和算法交易。
    
    随着技术的进步，人工智能正在改变我们的生活方式。智能家居、自动驾驶汽车、语音助手等应用已经成为现实。未来，人工智能将继续发展，为人类社会带来更多便利和创新。
    
    然而，人工智能的发展也带来了一些挑战和问题。数据隐私、算法偏见、就业影响等问题需要引起重视。我们需要在推动技术发展的同时，确保人工智能的安全、公平和透明。
    
    中国在全球人工智能发展中扮演着重要角色。中国在AI研究、应用和产业化方面取得了显著成就。众多科技公司和研究机构正在推动人工智能技术的创新和发展。
    
    人工智能的未来充满无限可能。随着计算能力的提升和数据的积累，人工智能将变得更加智能和强大。我们期待着人工智能为人类社会带来更多的积极变化。
    """
    
    # 创建词云生成器
    generator = WordCloudGenerator(width=1200, height=600)
    
    # 分析文本词频
    print("=" * 50)
    print("文本词频分析（前20个高频词）：")
    print("=" * 50)
    word_freq = generator.analyze_text(sample_text, top_k=20)
    for word, count in word_freq:
        print(f"{word}: {count}次")
    
    # 生成词云图
    print("\n" + "=" * 50)
    print("生成词云图...")
    print("=" * 50)
    
    # 生成词云
    wordcloud = generator.generate_from_text(
        text=sample_text,
        output_path='wordcloud_demo.png',
        colormap='Set2'
    )
    
    # 显示词云图
    generator.display(wordcloud, title='人工智能词云图')
    
    # 使用词频生成另一种风格的词云
    print("\n生成基于词频的词云图...")
    freq_dict = dict(word_freq)
    wordcloud2 = generator.generate_from_frequencies(
        word_freq=freq_dict,
        output_path='wordcloud_freq.png',
        colormap='plasma'
    )
    generator.display(wordcloud2, title='基于词频的词云图')
    
    print("\n词云图生成完成！")
    print("生成的文件:")
    print("  - wordcloud_demo.png")
    print("  - wordcloud_freq.png")


if __name__ == '__main__':
    demo()
