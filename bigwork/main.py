import argparse
import logging
import os
from bilibili_crawler.crawler.bilibili_crawler import BilibiliCrawler
from bilibili_crawler.storage.storage import DataStorage
from bilibili_crawler.visualization.visualizer import DataVisualizer
from bilibili_crawler.analysis.analyzer import DataAnalyzer

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

bilibili_sample_data = [
    {"title": "【AI】2026年最值得期待的AI技术", "aid": 12345678, "play": "1000000", "danmaku": "50000", "favorite": "30000", "tname": "科技", "pubdate": 1753142400},
    {"title": "【游戏】2026年游戏大作盘点", "aid": 87654321, "play": "800000", "danmaku": "40000", "favorite": "25000", "tname": "游戏", "pubdate": 1753142400},
    {"title": "【生活】2026年生活方式趋势", "aid": 13579246, "play": "600000", "danmaku": "30000", "favorite": "20000", "tname": "生活", "pubdate": 1753142400},
    {"title": "【娱乐】2026年娱乐热点回顾", "aid": 24681357, "play": "900000", "danmaku": "45000", "favorite": "28000", "tname": "娱乐", "pubdate": 1753142400},
    {"title": "【教育】2026年学习方法分享", "aid": 35792468, "play": "500000", "danmaku": "25000", "favorite": "18000", "tname": "教育", "pubdate": 1753142400}
]

def main():
    parser = argparse.ArgumentParser(description="Bilibili Data Crawler")
    parser.add_argument("--crawl", action="store_true", help="Crawl Bilibili data")
    parser.add_argument("--store", action="store_true", help="Store data to file")
    parser.add_argument("--visualize", action="store_true", help="Generate visualizations")
    parser.add_argument("--analyze", action="store_true", help="Analyze data")
    parser.add_argument("--all", action="store_true", help="Run all tasks")
    parser.add_argument("--sample", action="store_true", help="Use sample data for testing")
    parser.add_argument("--cookie", type=str, help="Bilibili cookie")
    parser.add_argument("--keyword", type=str, default="热门", help="Bilibili search keyword")
    parser.add_argument("--max-videos", type=int, default=500, help="Maximum number of videos to crawl")
    parser.add_argument("--format", type=str, choices=["txt", "csv", "excel", "mdb"], default="csv", help="Storage format")
    parser.add_argument("--filename", type=str, help="Output filename")
    parser.add_argument("--input", type=str, help="Input data file")
    parser.add_argument("--output", type=str, default="./output", help="Output directory")
    
    args = parser.parse_args()
    
    crawler = BilibiliCrawler(args.cookie)
    storage = DataStorage(args.output)
    visualizer = DataVisualizer(os.path.join(args.output, "visualizations"))
    analyzer = DataAnalyzer()
    
    data = []
    
    if args.sample:
        logger.info("Using sample data for Bilibili...")
        data = bilibili_sample_data
    elif args.crawl or args.all:
        logger.info(f"Starting to crawl Bilibili video data...")
        videos = crawler.crawl_videos(args.keyword, max_videos=args.max_videos)
        logger.info(f"Crawled data for {len(videos)} videos")
        data = videos
        
        if not data:
            logger.warning("No data crawled, using sample data instead...")
            data = bilibili_sample_data
        else:
            logger.info(f"Successfully crawled {len(data)} videos")
    elif args.input:
        logger.info(f"Loading data from {args.input}...")
        import json
        with open(args.input, "r", encoding="utf-8") as f:
            data = json.load(f)
        logger.info(f"Loaded {len(data)} items from file")
    
    if not data:
        logger.info("No data available, using sample data for Bilibili...")
        data = bilibili_sample_data
    
    if (args.store or args.all) and data:
        logger.info(f"Storing data in {args.format} format...")
        output_file = storage.save(data, args.format, args.filename)
        logger.info(f"Data stored to {output_file}")
    
    if (args.visualize or args.all) and data:
        logger.info("Generating visualizations...")
        visualizations = visualizer.generate_all_visualizations(data)
        for viz_type, filepath in visualizations.items():
            logger.info(f"{viz_type} generated at {filepath}")
    
    if (args.analyze or args.all) and data:
        logger.info("Analyzing data...")
        basic_insights = analyzer.generate_insights(data)
        model_insights = analyzer.analyze_with_model(data)
        
        insights_file = os.path.join(args.output, "bilibili_analysis_report.md")
        with open(insights_file, "w", encoding="utf-8") as f:
            f.write("# B站视频数据分析\n\n")
            f.write("## 基本统计分析\n")
            f.write(basic_insights)
            f.write("\n## 大模型分析洞察\n")
            f.write(model_insights)
        
        logger.info(f"Analysis report saved to {insights_file}")
    
    logger.info("Task completed!")

if __name__ == "__main__":
    main()