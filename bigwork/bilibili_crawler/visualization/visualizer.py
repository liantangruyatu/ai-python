import matplotlib.pyplot as plt
from wordcloud import WordCloud
import pandas as pd
import numpy as np
import os
from typing import List, Dict, Any

# 配置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.family'] = 'SimHei'

class DataVisualizer:
    def __init__(self, output_dir: str = "./output/visualizations"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_wordcloud(self, data: List[Dict[str, Any]], filename: str = "wordcloud.png") -> str:
        # 提取视频标题和分区名称作为词云的输入
        text = ""
        for item in data:
            text += item.get("title", "") + " "
            text += item.get("tname", "") + " "
        
        wordcloud = WordCloud(width=800, height=400, background_color="white", font_path="simhei.ttf").generate(text)
        
        filepath = os.path.join(self.output_dir, filename)
        wordcloud.to_file(filepath)
        
        return filepath
    
    def generate_bar_chart(self, data: List[Dict[str, Any]], filename: str = "bar_chart.png") -> str:
        # 统计视频播放量
        values = []
        labels = []
        # 按播放量排序
        sorted_data = sorted(data, key=lambda x: int(x.get("play", 0)), reverse=True)[:10]
        for item in sorted_data:
            values.append(int(item.get("play", 0)))
            title = item.get("title", "")
            labels.append(title[:10] + "..." if len(title) > 10 else title)
        
        plt.figure(figsize=(12, 6))
        plt.bar(labels, values)
        plt.xlabel("视频")
        plt.ylabel("播放量")
        plt.title("播放量Top 10视频")
        
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath)
        plt.close()
        
        return filepath
    
    def generate_pie_chart(self, data: List[Dict[str, Any]], filename: str = "pie_chart.png") -> str:
        # 统计视频标签分布
        categories = {}
        for item in data:
            tags = item.get("tag", "")
            if tags and isinstance(tags, str):
                tag_list = [t.strip() for t in tags.split(",")]
                for tag in tag_list[:3]:
                    categories[tag] = categories.get(tag, 0) + 1
        
        if not categories:
            categories = {"无标签": len(data)}
        
        sorted_cats = sorted(categories.items(), key=lambda x: x[1], reverse=True)[:8]
        labels = [c[0] for c in sorted_cats]
        sizes = [c[1] for c in sorted_cats]
        
        plt.figure(figsize=(10, 10))
        plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90)
        plt.title("视频标签分布")
        
        plt.tight_layout()
        
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath)
        plt.close()
        
        return filepath
    
    def generate_violin_plot(self, data: List[Dict[str, Any]], filename: str = "violin_plot.png") -> str:
        # 分析视频播放量分布
        values = [int(item.get("play", 0)) for item in data if int(item.get("play", 0)) > 0]
        # 对数据进行对数转换，以便更好地展示
        values = [max(1, v) for v in values]  # 避免0值
        values = [np.log10(v) for v in values]
        plt.figure(figsize=(10, 6))
        plt.violinplot(values)
        plt.xlabel("Videos")
        plt.ylabel("log10(Views)")
        plt.title("Views Distribution")
        
        plt.tight_layout()
        
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath)
        plt.close()
        
        return filepath
    
    def generate_line_chart(self, data: List[Dict[str, Any]], filename: str = "line_chart.png") -> str:
        from datetime import datetime
        
        # 使用视频发布时间
        pub_dates = []
        for item in data:
            pubdate = item.get("pubdate", 0)
            if pubdate:
                try:
                    # B站API返回的是时间戳
                    if isinstance(pubdate, int):
                        date = datetime.fromtimestamp(pubdate)
                        pub_dates.append(date)
                except:
                    pass
        # 按月份分组
        time_counts = {}
        for date in pub_dates:
            month = date.strftime("%Y-%m")
            time_counts[month] = time_counts.get(month, 0) + 1
        # 排序月份
        sorted_times = sorted(time_counts.keys())
        counts = [time_counts[t] for t in sorted_times]
        plt.figure(figsize=(12, 6))
        plt.plot(sorted_times, counts, marker="o")
        plt.xlabel("Month")
        plt.ylabel("Number of Videos")
        plt.title("Video Publication Trend")
        plt.xticks(rotation=45)
        
        plt.tight_layout()
        
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath)
        plt.close()
        
        return filepath
    
    def generate_all_visualizations(self, data: List[Dict[str, Any]]) -> Dict[str, str]:
        visualizations = {}
        
        visualizations["wordcloud"] = self.generate_wordcloud(data)
        visualizations["bar_chart"] = self.generate_bar_chart(data)
        visualizations["pie_chart"] = self.generate_pie_chart(data)
        visualizations["violin_plot"] = self.generate_violin_plot(data)
        visualizations["line_chart"] = self.generate_line_chart(data)
        
        return visualizations
