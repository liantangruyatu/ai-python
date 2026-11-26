import sys
import pandas as pd
import argparse
sys.path.insert(0, 'd:/Pythonitem/AI/BigWork')

from bilibili_crawler.storage.storage import DataStorage

def main():
    parser = argparse.ArgumentParser(description="将B站视频数据保存到MySQL")
    parser.add_argument("--host", type=str, default="localhost", help="MySQL主机地址")
    parser.add_argument("--port", type=int, default=3306, help="MySQL端口")
    parser.add_argument("--user", type=str, default="root", help="MySQL用户名")
    parser.add_argument("--password", type=str, required=True, help="MySQL密码")
    parser.add_argument("--database", type=str, default="bilibili", help="数据库名")
    parser.add_argument("--table", type=str, default="videos", help="表名")
    parser.add_argument("--input", type=str, default="./output/bilibili_videos.csv", help="输入CSV文件路径")
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("B站视频数据 - MySQL存储工具")
    print("=" * 60)
    print(f"\n主机: {args.host}:{args.port}")
    print(f"用户: {args.user}")
    print(f"数据库: {args.database}")
    print(f"表名: {args.table}")
    print(f"输入文件: {args.input}")
    
    print(f"\n加载数据...")
    try:
        df = pd.read_csv(args.input)
        videos = df.to_dict('records')
        print(f"成功加载 {len(videos)} 条视频数据")
    except Exception as e:
        print(f"加载数据失败: {e}")
        return
    
    storage = DataStorage("./output")
    
    print(f"\n开始存储数据到MySQL...")
    success = storage.save_to_mysql(
        data=videos,
        host=args.host,
        port=args.port,
        user=args.user,
        password=args.password,
        database=args.database,
        table=args.table
    )
    
    if success:
        print("\n" + "=" * 60)
        print("[OK] Data successfully saved to MySQL database!")
        print("=" * 60)
    else:
        print("\n[X] Storage failed")

if __name__ == "__main__":
    main()