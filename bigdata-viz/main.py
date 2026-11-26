# =============================================================================
# main.py — 黑色星期五消费行为数据分析 · 主入口
# 功能：按顺序串联所有分析模块，控制整体执行流程
#
# 运行方式：
#   方式一（全量运行）：  python main.py
#   方式二（Jupyter）：  在 Jupyter/VS Code 中逐 Cell 运行
#   方式三（单个模块）：  python -m modules._01_data_loading
# =============================================================================

import sys
import os

# 确保项目根目录在 sys.path 中
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from modules.config import *
from modules._01_data_loading import run_data_preprocessing
from modules._02_user_profile import run_user_profile_analysis
from modules._03_product_analysis import run_product_analysis
from modules._04_city_analysis import run_city_analysis
from modules._05_correlation import run_correlation_analysis
from modules._06_dashboard_report import run_dashboard_report


def main():
    """
    黑色星期五消费行为数据分析 — 完整流程
    按任务一到任务六的顺序依次执行
    """
    print("\n" + "█" * 60)
    print("█" + " " * 58 + "█")
    print("█" + "    黑色星期五消费行为数据分析项目".center(50) + "█")
    print("█" + "    Black Friday Consumer Behavior EDA".center(54) + "█")
    print("█" + " " * 58 + "█")
    print("█" * 60)

    # =========================================================================
    # 任务一：数据加载与预处理
    # =========================================================================
    print("\n>>> 执行任务一：数据加载与预处理...")
    df = run_data_preprocessing()

    # =========================================================================
    # 任务二：用户画像分析
    # =========================================================================
    print("\n>>> 执行任务二：用户画像分析...")
    user_results = run_user_profile_analysis(df)

    # =========================================================================
    # 任务三：商品维度分析
    # =========================================================================
    print("\n>>> 执行任务三：商品维度分析...")
    product_results = run_product_analysis(df)

    # =========================================================================
    # 任务四：城市维度分析
    # =========================================================================
    print("\n>>> 执行任务四：城市维度分析...")
    city_results = run_city_analysis(df)

    # =========================================================================
    # 任务五：相关性分析与综合建模
    # =========================================================================
    print("\n>>> 执行任务五：相关性分析与综合建模...")
    corr_results = run_correlation_analysis(df)

    # =========================================================================
    # 任务六：综合可视化看板与结论报告
    # =========================================================================
    print("\n>>> 执行任务六：综合可视化看板与结论报告...")

    # 汇总所有结果供报告模块使用
    results_all = {}
    results_all.update(user_results)
    results_all.update(product_results)
    results_all.update(city_results)
    results_all.update(corr_results)

    run_dashboard_report(df, results_all)

    # =========================================================================
    # 结束
    # =========================================================================
    print("\n" + "█" * 60)
    print("█" + " " * 58 + "█")
    print("█" + "    全部任务执行完毕！".center(50) + "█")
    print("█" + " " * 58 + "█")
    print("█" * 60)
    print("\n✅ 黑色星期五消费行为数据分析项目 全部完成！")


if __name__ == '__main__':
    main()
