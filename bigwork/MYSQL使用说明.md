# MySQL存储功能使用说明

## 安装MySQL连接库

在运行MySQL存储功能之前，需要先安装MySQL连接库：

```bash
pip install mysql-connector-python
```

## 使用方法

### 方法1：命令行参数方式（推荐）

```bash
python save_to_mysql_cmd.py --host localhost --port 3306 --user root --password 你的密码 --database bilibili --table videos
```

参数说明：
- `--host`: MySQL主机地址，默认localhost
- `--port`: MySQL端口，默认3306
- `--user`: MySQL用户名，默认root
- `--password`: MySQL密码（必填）
- `--database`: 数据库名，默认bilibili
- `--table`: 表名，默认videos
- `--input`: 输入CSV文件路径，默认./output/bilibili_videos.csv

### 方法2：交互式方式

```bash
python save_to_mysql.py
```

程序会提示你依次输入：
1. 主机地址（默认localhost）
2. 端口（默认3306）
3. 用户名（默认root）
4. 密码
5. 数据库名（默认bilibili）
6. 表名（默认videos）

## 示例

### 示例1：基本使用

```bash
python save_to_mysql_cmd.py --password mypassword
```

### 示例2：指定数据库和表

```bash
python save_to_mysql_cmd.py --password mypassword --database bilibili_data --table bilibili_videos
```

### 示例3：指定远程数据库

```bash
python save_to_mysql_cmd.py --host 192.168.1.100 --port 3306 --user admin --password secret --database bilibili --table videos
```

## MySQL数据库准备

如果数据库不存在，可以先创建：

1. 使用交互式脚本的"创建数据库"功能
2. 或者手动创建：

```sql
CREATE DATABASE IF NOT EXISTS bilibili;
```

## 验证数据存储

存储成功后，可以登录MySQL验证数据：

```bash
mysql -h localhost -u root -p bilibili
```

然后执行SQL查询：

```sql
-- 查看表结构
DESCRIBE videos;

-- 查看记录总数
SELECT COUNT(*) FROM videos;

-- 查看前5条视频信息
SELECT title, author, play, favorite FROM videos LIMIT 5;

-- 查看播放量最高的10个视频
SELECT title, author, play FROM videos ORDER BY play DESC LIMIT 10;
```

## 注意事项

1. **密码包含特殊字符**：如果密码包含特殊字符（如@、#、$等），可能会导致连接失败，建议使用简单密码测试
2. **数据库权限**：确保用户对指定数据库有读写权限
3. **防火墙设置**：如果是远程数据库，确保MySQL端口已开放
4. **字符编码**：确保MySQL使用UTF-8编码以支持中文数据

## 故障排除

### 错误：ModuleNotFoundError: No module named 'mysql'

解决方案：
```bash
pip install mysql-connector-python
```

### 错误：Authentication failed

解决方案：检查用户名和密码是否正确

### 错误：Can't connect to MySQL server

解决方案：
1. 检查MySQL服务是否启动
2. 检查主机地址和端口是否正确
3. 检查防火墙设置

### 错误：Unknown database

解决方案：
```sql
CREATE DATABASE IF NOT EXISTS 数据库名;
```