# Bilibili Data Crawler

一个用于爬取B站视频数据的项目，包含数据爬取、存储、可视化和分析功能。

## 功能特性

- **数据爬取**：使用B站API爬取视频信息，支持Cookie认证提高API限制
- **数据存储**：支持保存为txt、csv、excel、mdb(SQLite)等格式，同时支持MySQL数据库存储
- **数据可视化**：生成词云图、柱状图、扇形图、小提琴图、折线图等
- **数据分析**：基于大模型的数据分析和洞察生成

## 目录结构

```
BigWork/
├── bilibili_crawler/        # 核心爬虫模块
│   ├── crawler/             # 数据爬取模块
│   │   └── bilibili_crawler.py
│   ├── storage/             # 数据存储模块
│   │   └── storage.py
│   ├── visualization/       # 数据可视化模块
│   │   └── visualizer.py
│   ├── analysis/            # 数据分析模块
│   │   └── analyzer.py
│   └── utils/               # 工具函数
├── output/                  # 输出目录
├── main.py                  # 主程序入口
├── save_to_mysql.py         # MySQL存储工具（交互式）
├── save_to_mysql_cmd.py     # MySQL存储工具（命令行）
├── run.bat                  # Windows运行脚本
├── run.sh                   # Linux/Mac运行脚本
└── requirements.txt         # 依赖列表
```

## 安装依赖

```bash
pip install -r requirements.txt
```

如果需要使用MySQL存储功能，额外安装：

```bash
pip install mysql-connector-python
```

## 使用方法

### 基本使用

1. **仅爬取数据**：
   ```bash
   python main.py --crawl --keyword 热门
   ```

2. **爬取并存储数据**：
   ```bash
   python main.py --crawl --store --format csv
   ```

3. **爬取、存储并可视化**：
   ```bash
   python main.py --crawl --store --visualize --format excel
   ```

4. **执行所有功能（爬取、存储、可视化、分析）**：
   ```bash
   python main.py --all --format csv
   ```

5. **使用Cookie爬取更多数据**：
   ```bash
   python main.py --all --cookie "your_bilibili_cookie" --max-videos 500
   ```

### 测试模式

使用示例数据进行测试，无需实际爬取：

```bash
python main.py --all --sample
```

### 交互式运行

Windows用户可以使用批处理文件：
```bash
run.bat
```

### 命令行参数

- `--crawl`：爬取B站数据
- `--store`：存储数据到文件
- `--visualize`：生成可视化图表
- `--analyze`：分析数据
- `--all`：执行所有功能（爬取、存储、可视化、分析）
- `--sample`：使用示例数据进行测试
- `--cookie`：B站cookie（用于提高API调用限制）
- `--keyword`：B站搜索关键词，默认"热门"
- `--max-videos`：爬取的最大视频数量，默认500
- `--format`：存储格式，可选值：txt、csv、excel、mdb
- `--filename`：输出文件名
- `--input`：输入数据文件路径（用于从文件加载数据）
- `--output`：输出目录，默认./output

### MySQL存储

**方法1：命令行方式**
```bash
python save_to_mysql_cmd.py --host localhost --port 3306 --user root --password your_password --database bilibili --table videos
```

**方法2：交互式方式**
```bash
python save_to_mysql.py
```

**方法3：快速启动（Windows）**
```bash
run_mysql_storage.bat
```

## 示例输出

- **数据文件**：存储在output目录下，文件名为bilibili_videos.xxx
- **可视化图表**：存储在output/visualizations目录下
  - wordcloud.png：词云图
  - bar_chart.png：柱状图
  - pie_chart.png：饼图
  - violin_plot.png：小提琴图
  - line_chart.png：折线图
- **分析报告**：存储在output/bilibili_analysis_report.md
- **MySQL数据库**：存储在指定的MySQL数据库中

## 项目文件说明

| 文件 | 说明 |
|------|------|
| `main.py` | 主程序入口，支持多种命令行参数 |
| `bilibili_crawler/crawler/bilibili_crawler.py` | B站视频爬虫核心模块 |
| `bilibili_crawler/storage/storage.py` | 数据存储模块，支持多格式和MySQL |
| `bilibili_crawler/visualization/visualizer.py` | 数据可视化模块 |
| `bilibili_crawler/analysis/analyzer.py` | 数据分析模块 |
| `save_to_mysql.py` | MySQL存储工具（交互式） |
| `save_to_mysql_cmd.py` | MySQL存储工具（命令行） |
| `MYSQL使用说明.md` | MySQL详细使用指南 |

## 注意事项

1. **B站API限制**：建议使用Cookie以提高API调用限制
2. **Cookie获取**：登录B站后，从浏览器开发者工具获取Cookie
3. **MySQL配置**：使用MySQL存储前，请确保MySQL服务已启动，并创建好数据库
4. **数据格式**：
   - mdb格式实际保存为SQLite数据库文件（.db）
   - MySQL存储需要提前安装mysql-connector-python

## 许可证

MIT