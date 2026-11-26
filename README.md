# AI / Python 项目合集

个人在深度学习、RAG、爬虫与自动化方向的项目集合。

## 项目列表

| 目录 | 说明 | 技术栈 |
|---|---|---|
| `kgb-rag` | 知识图谱 + RAG 问答（语音/图像解析、图数据库） | Python、Neo4j、LLM API |
| `sign-language` | 手语识别（Sign-MNIST 训练与推理） | Python、Jupyter、TensorFlow/PyTorch |
| `sign-language-v2` | 手语识别改进版 | 同上 |
| `bigdata-viz` | 大数据分析与可视化（多模块 + 输出报告） | Python、pandas、matplotlib |
| `data-element` | 「数据要素×」大赛项目文档生成 | Python（python-docx） |
| `wechat-auto-reply` | 微信自动回复 | Python（itchat/微信接口） |
| `qq-bridge` | OneBot v11 ⇄ DeepSeek Harness 的 QQ 消息桥 | Node.js |
| `whale-girl` | 主题资源生成脚本（立绘/动图/打包） | Python + Node |
| `bigwork` | Python 课程大作业 | Python |
| `dashuju-ciyun` / `dashuju-ciyun2` | 词云生成 | Python |
| `dashuju-juzhen` | 矩阵运算练习 | Python |
| `dashuju-pachong` | 网页爬虫练习 | Python |
| `dashuju-python` | Python 基础练习 | Python |

## 说明

- 训练数据与模型权重（`sign_mnist/*.csv`、`archive/train.csv` 等）体积超过 10 MB，未纳入仓库，按各项目 README 或代码中的路径自行下载。
- 脚本中的 API Key 已替换为占位符 `YOUR_API_KEY`，运行前请通过环境变量或本地配置注入。
