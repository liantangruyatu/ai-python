# =============================================================================
# 04_city_analysis.py — 任务四：城市维度分析
# 功能：城市基础统计、消费水平对比（含ANOVA）、消费结构分析
# 调用方式：results = run_city_analysis(df)
# =============================================================================

from modules.config import *


def run_city_analysis(df):
    """
    城市维度三维度分析
    参数：df — 预处理后的 DataFrame
    返回：results — 包含 city_stats, city_gender_pct, city_top3 等
    """
    results = {}

    print("\n" + "=" * 60)
    print("  任务四：城市维度分析")
    print("=" * 60)

    city_order = ['A', 'B', 'C']

    # =========================================================================
    # 4.1 城市基础统计
    # =========================================================================
    print("\n" + "-" * 40)
    print("  4.1 城市基础统计")
    print("-" * 40)

    city_stats = df.groupby('City_Category', observed=False).agg(
        用户数=('User_ID', 'nunique'),
        交易次数=('Purchase', 'count'),
        消费总额=('Purchase', 'sum'),
        平均消费=('Purchase', 'mean'),
        消费中位数=('Purchase', 'median')
    ).round(2)
    city_stats['消费占比'] = (city_stats['消费总额'] / city_stats['消费总额'].sum() * 100).round(2)
    city_stats['用户占比'] = (city_stats['用户数'] / city_stats['用户数'].sum() * 100).round(2)
    print(f"📊 城市消费统计：\n{city_stats}")

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    # 用户数
    bars = axes[0].bar(['城市A', '城市B', '城市C'], city_stats['用户数'].values,
                        color=COLORS_CITY, edgecolor='white')
    axes[0].set_title('各城市用户数量', fontsize=14, fontweight='bold')
    axes[0].set_ylabel('用户数')
    for bar, val in zip(bars, city_stats['用户数'].values):
        axes[0].text(bar.get_x()+bar.get_width()/2, bar.get_height()+200,
                     f'{val:,}', ha='center', fontsize=11, fontweight='bold')
    # 交易次数
    bars = axes[1].bar(['城市A', '城市B', '城市C'], city_stats['交易次数'].values/1000,
                        color=COLORS_CITY, edgecolor='white')
    axes[1].set_title('各城市交易次数', fontsize=14, fontweight='bold')
    axes[1].set_ylabel('交易次数（千次）')
    for bar, val in zip(bars, city_stats['交易次数'].values):
        axes[1].text(bar.get_x()+bar.get_width()/2, bar.get_height()+1,
                     f'{val/1000:.1f}K', ha='center', fontsize=11, fontweight='bold')
    # 消费总额占比饼图
    axes[2].pie(city_stats['消费总额'].values,
                labels=[f'城市A\n({city_stats.loc["A","消费占比"]:.1f}%)',
                        f'城市B\n({city_stats.loc["B","消费占比"]:.1f}%)',
                        f'城市C\n({city_stats.loc["C","消费占比"]:.1f}%)'],
                autopct='%1.1f%%', colors=COLORS_CITY,
                explode=(0.02, 0.02, 0.02), startangle=90, textprops={'fontsize': 10})
    axes[2].set_title('各城市消费总额占比', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "04_city_basic_stats.png"), dpi=150, bbox_inches="tight")
    plt.show()

    max_user_city = city_stats['用户数'].idxmax()
    max_spend_city = city_stats['消费总额'].idxmax()
    max_avg_city = city_stats['平均消费'].idxmax()
    print(f"📝 用户最多=城市{max_user_city}，消费最高=城市{max_spend_city}，均消最高=城市{max_avg_city}")

    # =========================================================================
    # 4.2 城市消费水平对比
    # =========================================================================
    print("\n" + "-" * 40)
    print("  4.2 城市消费水平对比")
    print("-" * 40)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # 箱线图
    plot_data = [df[df['City_Category'] == c]['Purchase'].dropna().values for c in city_order]
    axes[0].boxplot(plot_data, labels=['城市A', '城市B', '城市C'], patch_artist=True,
                    boxprops=dict(facecolor='steelblue', alpha=0.6),
                    flierprops=dict(marker='o', markerfacecolor='red', markersize=2, alpha=0.2))
    axes[0].set_title('各城市消费金额箱线图', fontsize=14, fontweight='bold')
    axes[0].set_ylabel('消费金额（元）')
    for i, data in enumerate(plot_data):
        median = np.median(data)
        axes[0].annotate(f'{median:,.0f}', (i+1, median), textcoords="offset points",
                         xytext=(15, 0), fontsize=9, fontweight='bold', color='darkred')

    # 均值+标准差
    city_mean = city_stats['平均消费'].values
    city_std = [df[df['City_Category'] == c]['Purchase'].std() for c in city_order]
    bars = axes[1].bar(range(3), city_mean, color=COLORS_CITY, edgecolor='white',
                        yerr=city_std, capsize=8, error_kw={'linewidth': 1.5})
    axes[1].set_xticks(range(3))
    axes[1].set_xticklabels(['城市A', '城市B', '城市C'])
    axes[1].set_title('各城市平均消费（含标准差）', fontsize=14, fontweight='bold')
    axes[1].set_ylabel('平均消费（元）')
    for bar, val, std_val in zip(bars, city_mean, city_std):
        axes[1].text(bar.get_x()+bar.get_width()/2, bar.get_height()+std_val+50,
                     f'{val:,.0f}\n±{std_val:,.0f}', ha='center', fontsize=10, fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "04_city_consumption.png"), dpi=150, bbox_inches="tight")
    plt.show()

    # ANOVA检验
    city_groups = [df[df['City_Category'] == c]['Purchase'].dropna().values for c in city_order]
    f_stat, p_value = stats.f_oneway(*city_groups)
    print(f"📊 ANOVA: F={f_stat:,.2f}, p={p_value:.10f} → "
          f"{'显著差异' if p_value < 0.05 else '无显著差异'}")

    city_variability = sorted(zip(city_order, city_std), key=lambda x: x[1])
    print(f"📝 城市{city_variability[0][0]}消费最均衡(σ={city_variability[0][1]:,.0f})")

    # =========================================================================
    # 4.3 城市消费结构分析
    # =========================================================================
    print("\n" + "-" * 40)
    print("  4.3 城市消费结构分析")
    print("-" * 40)

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # 性别堆叠
    city_gender = df.groupby(['City_Category', 'Gender'], observed=False).size().unstack()
    city_gender_pct = city_gender.div(city_gender.sum(axis=1), axis=0) * 100
    city_gender_pct.plot(kind='bar', stacked=True, ax=axes[0],
                          color=COLORS_GENDER, edgecolor='white')
    axes[0].set_title('各城市性别分布（堆叠比例）', fontsize=14, fontweight='bold')
    axes[0].set_ylabel('占比（%）')
    axes[0].set_xticklabels(['城市A', '城市B', '城市C'], rotation=0)
    axes[0].legend(['女性(F)', '男性(M)'], loc='upper right')
    for c in axes[0].containers:
        axes[0].bar_label(c, fmt='%.1f%%', fontsize=8)

    # 年龄分组
    city_age = df.groupby(['City_Category', 'Age'], observed=False).size().unstack()
    city_age_pct = city_age.div(city_age.sum(axis=1), axis=0) * 100
    city_age_pct.T.plot(kind='bar', ax=axes[1], colormap='Set2', edgecolor='white')
    axes[1].set_title('各城市年龄分布', fontsize=14, fontweight='bold')
    axes[1].set_ylabel('占比（%）')
    axes[1].set_xticklabels(axes[1].get_xticklabels(), rotation=45)
    axes[1].legend(['城市A', '城市B', '城市C'], fontsize=9)

    # TOP3品类
    city_top3 = {}
    for city in city_order:
        city_data = df[df['City_Category'] == city]
        top3 = city_data.groupby('Product_Category_1')['Purchase'].count().nlargest(3)
        city_top3[city] = top3

    all_cats = sorted(set().union(*[t.index for t in city_top3.values()]))
    x = np.arange(len(city_order))
    w = 0.2
    for i, cat in enumerate(all_cats[:9]):
        values = [city_top3[c].get(cat, 0) / 1000 for c in city_order]
        axes[2].bar(x + (i-1)*w, values, w, label=f'品类{int(cat)}', edgecolor='white', alpha=0.85)
    axes[2].set_xticks(x)
    axes[2].set_xticklabels(['城市A', '城市B', '城市C'])
    axes[2].set_title('各城市TOP商品品类销量对比', fontsize=14, fontweight='bold')
    axes[2].set_ylabel('销量（千件）')
    axes[2].legend(fontsize=7, ncol=3)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "04_city_structure.png"), dpi=150, bbox_inches="tight")
    plt.show()

    print("📝 城市间消费结构差异：")
    for city in city_order:
        top_cat = city_top3[city].index[0]
        male_pct = city_gender_pct.loc[city, 'M'] if 'M' in city_gender_pct.columns else 0
        desc = f"男性主导(男{male_pct:.0f}%)" if male_pct > 50 else f"女性主导(女{100-male_pct:.0f}%)"
        print(f"   城市{city}：{desc}，最热品类=品类{int(top_cat)}")

    # 保存结果
    results['city_stats'] = city_stats
    results['max_user_city'] = max_user_city
    results['max_spend_city'] = max_spend_city
    results['max_avg_city'] = max_avg_city
    results['city_gender_pct'] = city_gender_pct
    results['city_top3'] = city_top3
    results['city_variability'] = city_variability
    results['city_mean'] = city_mean
    results['city_std'] = city_std

    print("\n✅ 城市维度分析完成！")
    return results


if __name__ == '__main__':
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from modules._01_data_loading import run_data_preprocessing
    df = run_data_preprocessing()
    results = run_city_analysis(df)
    print("\n✅ 模块 _04_city_analysis 独立运行完成")
