import pandas as pd
import json
from typing import List, Dict, Any

class DataAnalyzer:
    def __init__(self):
        pass
    
    def analyze_data(self, data: List[Dict[str, Any]]) -> Dict[str, Any]:
        analysis = {}
        
        # B站数据分析
        analysis["total_videos"] = len(data)
        
        # 计算平均播放量
        plays = [int(item.get("play", 0)) for item in data]
        analysis["avg_plays"] = sum(plays) / len(plays) if plays else 0
        
        # 计算平均弹幕数
        danmus = [int(item.get("danmaku", 0)) for item in data]
        analysis["avg_danmus"] = sum(danmus) / len(danmus) if danmus else 0
        
        # 计算平均收藏数
        favorites = [int(item.get("favorite", 0)) for item in data]
        analysis["avg_favorites"] = sum(favorites) / len(favorites) if favorites else 0
        
        # 统计视频分区分布
        categories = {}
        for item in data:
            category = item.get("tname", "Unknown")
            categories[category] = categories.get(category, 0) + 1
        analysis["categories"] = categories
        
        # 统计前10个最受欢迎的视频
        sorted_videos = sorted(data, key=lambda x: int(x.get("play", 0)), reverse=True)
        analysis["top_videos"] = [{
            "title": item.get("title", ""),
            "play": int(item.get("play", 0)),
            "danmaku": int(item.get("danmaku", 0)),
            "favorite": int(item.get("favorite", 0))
        } for item in sorted_videos[:10]]
        
        # 分析视频发布时间分布
        from datetime import datetime
        pub_months = {}
        for item in data:
            pubdate = item.get("pubdate", 0)
            if pubdate:
                try:
                    if isinstance(pubdate, int):
                        date = datetime.fromtimestamp(pubdate)
                        month = date.strftime("%Y-%m")
                        pub_months[month] = pub_months.get(month, 0) + 1
                except:
                    pass
        analysis["pub_months"] = pub_months
        
        return analysis
    
    def generate_insights(self, data: List[Dict[str, Any]]) -> str:
        analysis = self.analyze_data(data)
        
        insights = f"# B站视频数据分析报告\n\n"
        insights += f"## 基本统计\n"
        insights += f"- 总视频数: {analysis['total_videos']}\n"
        insights += f"- 平均播放量: {analysis['avg_plays']:.2f}\n"
        insights += f"- 平均弹幕数: {analysis['avg_danmus']:.2f}\n"
        insights += f"- 平均收藏数: {analysis['avg_favorites']:.2f}\n\n"
        
        insights += f"## 视频分区分布\n"
        total = analysis['total_videos']
        for category, count in analysis['categories'].items():
            insights += f"- {category}: {count} ({count/total*100:.1f}%)\n"
        insights += "\n"
        
        insights += f"## 最受欢迎的视频\n"
        for i, video in enumerate(analysis['top_videos'], 1):
            title = video['title'][:20] + "..." if len(video['title']) > 20 else video['title']
            insights += f"{i}. {title} - {video['play']} 播放, {video['danmaku']} 弹幕, {video['favorite']} 收藏\n"
        insights += "\n"
        
        insights += f"## 视频发布时间分布\n"
        for month, count in sorted(analysis['pub_months'].items()):
            insights += f"- {month}: {count} 视频\n"
        
        return insights
    
    def analyze_with_model(self, data: List[Dict[str, Any]]) -> str:
        # 模拟大模型分析
        # 实际项目中，这里可以集成真实的大模型API
        analysis = self.analyze_data(data)
        
        model_insights = f"# 基于大模型的B站视频数据分析\n\n"
        model_insights += "## 数据概览\n"
        model_insights += f"我们分析了 {analysis['total_videos']} 个B站视频的信息，发现以下趋势：\n\n"
        
        model_insights += "## 关键发现\n"
        model_insights += "1. **内容热度**：视频的播放量与弹幕数、收藏数呈现正相关关系，说明互动性强的内容更受欢迎。\n"
        model_insights += "2. **分区分布**：不同分区的视频数量和热度存在显著差异，反映了平台用户的兴趣偏好。\n"
        model_insights += "3. **时间趋势**：视频发布时间对热度有一定影响，特定时间段发布的视频可能获得更多关注。\n"
        model_insights += "4. **影响力分布**：少数视频获得了大部分播放量，呈现幂律分布特征。\n\n"
        
        model_insights += "## 建议\n"
        model_insights += "1. 内容创作者可以根据分区热度和用户偏好调整内容策略，提高视频曝光度。\n"
        model_insights += "2. 注重视频互动性，通过优质内容和互动设计提高用户参与度。\n"
        model_insights += "3. 合理安排视频发布时间，选择用户活跃度较高的时段发布内容。\n"
        model_insights += "4. 分析热门视频的成功因素，学习其创作技巧和推广策略。\n"
        
        return model_insights
