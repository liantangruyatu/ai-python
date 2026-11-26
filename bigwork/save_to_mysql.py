import sys
import pandas as pd
sys.path.insert(0, 'd:/Pythonitem/AI/BigWork')

from bilibili_crawler.storage.storage import DataStorage

def save_to_mysql():
    print("=" * 60)
    print("B站视频数据 - MySQL存储工具")
    print("=" * 60)
    
    print("\n请提供MySQL数据库连接信息：")
    host = input("主机地址 [localhost]: ").strip() or "localhost"
    port = input("端口 [3306]: ").strip() or "3306"
    user = input("用户名 [root]: ").strip() or "root"
    password = input("密码: ").strip()
    database = input("数据库名 [bilibili]: ").strip() or "bilibili"
    table = input("表名 [videos]: ").strip() or "videos"
    
    try:
        port = int(port)
    except ValueError:
        print("端口必须是数字，使用默认值3306")
        port = 3306
    
    print(f"\n加载数据 from CSV...")
    try:
        df = pd.read_csv('./output/bilibili_videos.csv')
        videos = df.to_dict('records')
        print(f"成功加载 {len(videos)} 条视频数据")
    except Exception as e:
        print(f"加载数据失败: {e}")
        return
    
    print(f"\n正在连接MySQL数据库...")
    print(f"主机: {host}:{port}")
    print(f"用户: {user}")
    print(f"数据库: {database}")
    print(f"表名: {table}")
    
    storage = DataStorage("./output")
    
    print(f"\n开始存储数据到MySQL...")
    success = storage.save_to_mysql(
        data=videos,
        host=host,
        port=port,
        user=user,
        password=password,
        database=database,
        table=table
    )
    
    if success:
        print("\n" + "=" * 60)
        print("[OK] Data successfully saved to MySQL database!")
        print("=" * 60)
        print(f"\nYou can use the following commands to view data:")
        print(f"  mysql -h {host} -P {port} -u {user} -p {database}")
        print(f"  SELECT COUNT(*) FROM {table};")
        print(f"  SELECT title, author, play FROM {table} LIMIT 5;")
    else:
        print("\n[X] Storage failed, please check error messages")

def create_database_if_not_exists():
    print("=" * 60)
    print("创建MySQL数据库")
    print("=" * 60)
    
    host = input("主机地址 [localhost]: ").strip() or "localhost"
    port = input("端口 [3306]: ").strip() or "3306"
    user = input("用户名 [root]: ").strip() or "root"
    password = input("密码: ").strip()
    database = input("要创建的数据库名 [bilibili]: ").strip() or "bilibili"
    
    try:
        import mysql.connector
        from mysql.connector import Error
        
        print(f"\n正在连接MySQL服务器...")
        connection = mysql.connector.connect(
            host=host,
            port=int(port),
            user=user,
            password=password
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database}")
            print(f"[OK] Database '{database}' created or already exists")

            cursor.close()
            connection.close()
            print("[OK] Connection closed")
            
    except ImportError:
        print("mysql-connector-python not installed.")
        print("请运行: pip install mysql-connector-python")
    except Error as e:
        print(f"MySQL错误: {e}")
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    print("\n请选择操作：")
    print("1. 将数据存储到MySQL")
    print("2. 创建数据库（如果不存在）")
    print("3. 退出")
    
    choice = input("\n请输入选择 (1/2/3): ").strip()
    
    if choice == "1":
        save_to_mysql()
    elif choice == "2":
        create_database_if_not_exists()
    elif choice == "3":
        print("已退出")
    else:
        print("无效选择")