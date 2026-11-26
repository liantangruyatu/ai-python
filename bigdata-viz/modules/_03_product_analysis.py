# =============================================================================
# 03_product_analysis.py — 任务三：商品维度分析
# 功能：商品主类别分析、优质商品识别、子类别分析
# 调用方式：results = run_product_analysis(df)
# =============================================================================

from modules.config import *


def run_product_analysis(df):
    """
    商品维度三维度分析
    参数：df — 预处理后的 DataFrame
    返回：results — 包含 pc1_stats, top5, top5_quality 等
    """
    results = {}

    print("\n" + "=" * 60)
    print("  任务三：商品维度分析")
    print("=" * 60)

    # =========================================================================
    # 3.1 商品主类别分析 (Product_Category_1)
    # =========================================================================
    print("\n" + "-" * 40)
    print("  3.1 商品主类别分析 (Product_Category_1)")
    print("-" * 40)

    pc1_stats = df.groupby('Product_Category_1').agg(
        销量=('Purchase', 'count'),
        销售额=('Purchase', 'sum'),
        平均价格=('Purchase', 'mean')
    ).round(2)
    pc1_stats['销量占比'] = (pc1_stats['销量'] / pc1_stats['销量'].sum() * 100).round(2)
    pc1_stats['销售额占比'] = (pc1_stats['销售额'] / pc1_stats['销售额'].sum() * 100).round(2)
    print(f"📊 商品主类别共 {len(pc1_stats)} 个品类")

    fig, axes = plt.subplots(1, 3, figsize=(18, 6))

    # 销量TOP10
    top10_sales = pc1_stats.nlargest(10, '销量')
    bars = axes[0].barh(range(10), top10_sales['销量'].values / 1000,
                         color='steelblue', edgecolor='white')
    axes[0].set_yticks(range(10))
    axes[0].set_yticklabels([f'品类 {int(i)}' for i in top10_sales.index])
    axes[0].set_title('销量TOP10品类', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('销量（千件）')
    axes[0].invert_yaxis()
    for bar, val in zip(bars, top10_sales['销量'].values):
        axes[0].text(bar.get_width()+0.5, bar.get_y()+bar.get_height()/2,
                     f'{val/1000:.1f}K', va='center', fontsize=9)

    # 销售额TOP10
    top10_revenue = pc1_stats.nlargest(10, '销售额')
    bars = axes[1].barh(range(10), top10_revenue['销售额'].values / 1e6,
                         color='coral', edgecolor='white')
    axes[1].set_yticks(range(10))
    axes[1].set_yticklabels([f'品类 {int(i)}' for i in top10_revenue.index])
    axes[1].set_title('销售额TOP10品类', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('销售额（百万元）')
    axes[1].invert_yaxis()
    for bar, val in zip(bars, top10_revenue['销售额'].values):
        axes[1].text(bar.get_width()+0.2, bar.get_y()+bar.get_height()/2,
                     f'{val/1e6:.1f}M', va='center', fontsize=9)

    # 平均价格TOP10
    top10_price = pc1_stats.nlargest(10, '平均价格')
    bars = axes[2].bar(range(10), top10_price['平均价格'].values,
                        color='seagreen', edgecolor='white')
    axes[2].set_xticks(range(10))
    axes[2].set_xticklabels([f'品类{int(i)}' for i in top10_price.index], rotation=45)
    axes[2].set_title('平均价格TOP10品类', fontsize=14, fontweight='bold')
    axes[2].set_ylabel('平均价格（元）')
    for bar, val in zip(bars, top10_price['平均价格'].values):
        axes[2].text(bar.get_x()+bar.get_width()/2, bar.get_height()+20,
                     f'{val:,.0f}', ha='center', fontsize=8)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "03_product_category.png"), dpi=150, bbox_inches="tight")
    plt.show()

    best_sales_cat = pc1_stats['销量'].idxmax()
    best_revenue_cat = pc1_stats['销售额'].idxmax()
    print(f"📝 热销品类={int(best_sales_cat)}({pc1_stats.loc[best_sales_cat,'销量']:,}件)，"
          f"热卖品类={int(best_revenue_cat)}({pc1_stats.loc[best_revenue_cat,'销售额']:,.0f}元)")

    # =========================================================================
    # 3.2 优质商品识别
    # =========================================================================
    print("\n" + "-" * 40)
    print("  3.2 优质商品识别")
    print("-" * 40)

    product_stats = df.groupby('Product_ID').agg(
        销量=('Purchase', 'count'),
        平均价格=('Purchase', 'mean'),
        销售额=('Purchase', 'sum')
    ).round(2)

    sales_median = product_stats['销量'].median()
    price_median = product_stats['平均价格'].median()

    quality_products = product_stats[(product_stats['销量'] > sales_median) &
                                      (product_stats['平均价格'] > price_median)]
    quality_sorted = quality_products.sort_values(['销售额', '销量'], ascending=False)

    print(f"📊 商品总数={len(product_stats):,}，销量中位数={sales_median:.0f}，"
          f"价格中位数={price_median:,.0f}，优质商品数={len(quality_products):,}")

    # 散点图
    fig, ax = plt.subplots(figsize=(12, 7))
    normal = product_stats[~product_stats.index.isin(quality_products.index)]
    ax.scatter(normal['销量'], normal['平均价格'], alpha=0.3, s=10,
               c='lightgray', label='普通商品', edgecolors='none')
    ax.scatter(quality_products['销量'], quality_products['平均价格'],
               alpha=0.6, s=30, c='coral', label='优质商品', edgecolors='white', linewidth=0.5)
    ax.axhline(y=price_median, color='red', linestyle='--', linewidth=1, alpha=0.7,
               label=f'价格中位数={price_median:,.0f}')
    ax.axvline(x=sales_median, color='blue', linestyle='--', linewidth=1, alpha=0.7,
               label=f'销量中位数={sales_median:,.0f}')

    top5_q = quality_sorted.head(5)
    for pid, row in top5_q.iterrows():
        ax.annotate(f'{pid[-5:]}', (row['销量'], row['平均价格']),
                    textcoords="offset points", xytext=(5, 10),
                    fontsize=8, color='darkred', fontweight='bold',
                    arrowprops=dict(arrowstyle='->', color='darkred', lw=0.8))

    ax.set_xlabel('销量（件）', fontsize=12)
    ax.set_ylabel('平均价格（元）', fontsize=12)
    ax.set_title('商品分布散点图：销量 vs 平均价格', fontsize=15, fontweight='bold')
    ax.legend(loc='upper right', fontsize=10)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "03_quality_products.png"), dpi=150, bbox_inches="tight")
    plt.show()

    print(f"📝 优质商品 TOP5：")
    for i, (pid, row) in enumerate(top5_q.iterrows()):
        print(f"   {i+1}. {pid} | 销量:{row['销量']:,.0f} | 均价:{row['平均价格']:,.0f} | 销售额:{row['销售额']:,.0f}")

    # =========================================================================
    # 3.3 商品子类别分析
    # =========================================================================
    print("\n" + "-" * 40)
    print("  3.3 商品子类别分析")
    print("-" * 40)

    # PC2 非零分布
    pc2_nonzero = df[df['Product_Category_2'] > 0]
    pc2_stats = pc2_nonzero.groupby('Product_Category_2').agg(
        销量=('Purchase', 'count'),
        销售额=('Purchase', 'sum')
    ).round(2).nlargest(10, '销量')
    print(f"📊 PC2：非零占比={len(pc2_nonzero)/len(df)*100:.1f}%，子类别数={df['Product_Category_2'].nunique()}")

    # PC3 非零分布
    pc3_nonzero = df[df['Product_Category_3'] > 0]
    pc3_stats = pc3_nonzero.groupby('Product_Category_3').agg(
        销量=('Purchase', 'count'),
        销售额=('Purchase', 'sum')
    ).round(2).nlargest(10, '销量')
    print(f"📊 PC3：非零占比={len(pc3_nonzero)/len(df)*100:.1f}%，子类别数={df['Product_Category_3'].nunique()}")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    for ax, stats, title, color in [
        (axes[0], pc2_stats, 'Product_Category_2 销量TOP10', 'steelblue'),
        (axes[1], pc3_stats, 'Product_Category_3 销量TOP10', 'coral')
    ]:
        bars = ax.barh(range(10), stats['销量'].values/1000, color=color, edgecolor='white')
        ax.set_yticks(range(10))
        ax.set_yticklabels([f'子类 {int(i)}' for i in stats.index])
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel('销量（千件）')
        ax.invert_yaxis()
        for bar, val in zip(bars, stats['销量'].values):
            ax.text(bar.get_width()+0.3, bar.get_y()+bar.get_height()/2,
                    f'{val/1000:.1f}K', va='center', fontsize=9)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "03_subcategory.png"), dpi=150, bbox_inches="tight")
    plt.show()

    # 透视表
    print("\n📊 主类别(PC1) × 子类别(PC2) 透视表（前5×5）：")
    pivot = df[df['Product_Category_2'] > 0].pivot_table(
        values='Purchase', index='Product_Category_1',
        columns='Product_Category_2', aggfunc='count', fill_value=0)
    print(pivot.iloc[:5, :5])

    # 保存结果
    results['pc1_stats'] = pc1_stats
    results['best_sales_cat'] = best_sales_cat
    results['best_revenue_cat'] = best_revenue_cat
    results['top5_quality'] = top5_q
    results['product_stats'] = product_stats

    print("\n✅ 商品维度分析完成！")
    return results


if __name__ == '__main__':
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from modules._01_data_loading import run_data_preprocessing
    df = run_data_preprocessing()
    results = run_product_analysis(df)
    print("\n✅ 模块 _03_product_analysis 独立运行完成")
