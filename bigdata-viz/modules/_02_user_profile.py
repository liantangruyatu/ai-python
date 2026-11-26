# =============================================================================
# 02_user_profile.py — 任务二：用户画像分析
# 功能：性别、年龄、职业、婚姻状况、居住年限 五维度分析
# 调用方式：results = run_user_profile_analysis(df)
# =============================================================================

from modules.config import *


def run_user_profile_analysis(df):
    """
    用户画像五维度分析
    参数：df — 预处理后的 DataFrame
    返回：results — 包含各维度统计变量的字典
    """
    results = {}

    print("\n" + "=" * 60)
    print("  任务二：用户画像分析")
    print("=" * 60)

    # =========================================================================
    # 2.1 性别维度分析
    # =========================================================================
    print("\n" + "-" * 40)
    print("  2.1 性别维度分析")
    print("-" * 40)

    gender_counts = df['Gender'].value_counts()
    gender_pct = df['Gender'].value_counts(normalize=True) * 100
    gender_spend = df.groupby('Gender', observed=False)['Purchase'].agg(
        ['sum', 'mean', 'count']).round(2)
    gender_spend.columns = ['消费总额', '平均消费', '交易次数']
    gender_spend['消费贡献占比'] = (gender_spend['消费总额'] / gender_spend['消费总额'].sum() * 100).round(2)

    print(f"\n📊 性别分布：男={gender_counts.get('M',0):,}人({gender_pct.get('M',0):.1f}%)  "
          f"女={gender_counts.get('F',0):,}人({gender_pct.get('F',0):.1f}%)")
    print(f"📊 性别消费统计：\n{gender_spend}")

    # 三子图
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    # 饼图
    axes[0].pie(gender_counts.values, labels=['女性(F)', '男性(M)'],
                autopct='%1.1f%%', colors=COLORS_GENDER, explode=(0.02, 0.02),
                startangle=90, textprops={'fontsize': 11})
    axes[0].set_title('用户性别分布', fontsize=14, fontweight='bold')
    # 消费总额双柱
    x_pos = np.arange(2)
    width = 0.35
    bars1 = axes[1].bar(x_pos - width/2, gender_spend['消费总额'].values/1e6,
                         width, color=COLORS_GENDER, edgecolor='white', label='消费总额(百万)')
    axes[1].set_xticks(x_pos)
    axes[1].set_xticklabels(['女性(F)', '男性(M)'])
    axes[1].set_title('男女消费总额对比', fontsize=14, fontweight='bold')
    axes[1].set_ylabel('消费总额（百万元）')
    for bar, val in zip(bars1, gender_spend['消费总额'].values/1e6):
        axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,
                     f'{val:.1f}M', ha='center', fontsize=10, fontweight='bold')
    # 平均消费
    bars2 = axes[2].bar(['女性(F)', '男性(M)'], gender_spend['平均消费'].values,
                         color=COLORS_GENDER, edgecolor='white')
    axes[2].set_title('男女平均消费对比', fontsize=14, fontweight='bold')
    axes[2].set_ylabel('平均消费（元）')
    for bar, val in zip(bars2, gender_spend['平均消费'].values):
        axes[2].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
                     f'{val:,.0f}', ha='center', fontsize=11, fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "02_gender_analysis.png"), dpi=150, bbox_inches="tight")
    plt.show()

    m_avg = gender_spend.loc['M', '平均消费'] if 'M' in gender_spend.index else 0
    f_avg = gender_spend.loc['F', '平均消费'] if 'F' in gender_spend.index else 0
    print(f"\n📝 性别结论：男性消费力全面领先，均消 {m_avg:,.0f} > 女性 {f_avg:,.0f}")

    # 保存到 results
    results['gender_counts'] = gender_counts
    results['gender_pct'] = gender_pct
    results['gender_spend'] = gender_spend
    results['m_avg'] = m_avg
    results['f_avg'] = f_avg

    # =========================================================================
    # 2.2 年龄维度分析
    # =========================================================================
    print("\n" + "-" * 40)
    print("  2.2 年龄维度分析")
    print("-" * 40)

    age_stats = df.groupby('Age', observed=False).agg(
        交易次数=('Purchase', 'count'),
        用户数=('User_ID', 'nunique'),
        消费总额=('Purchase', 'sum'),
        平均消费=('Purchase', 'mean')
    ).round(2)
    age_stats['消费占比'] = (age_stats['消费总额'] / age_stats['消费总额'].sum() * 100).round(2)
    print(f"📊 年龄消费统计：\n{age_stats}")

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    # 用户数
    bars = axes[0].bar(age_stats.index.astype(str), age_stats['用户数'].values,
                        color='steelblue', edgecolor='white')
    axes[0].set_title('各年龄段用户数量', fontsize=14, fontweight='bold')
    axes[0].set_ylabel('用户数')
    axes[0].tick_params(axis='x', rotation=45)
    for bar, val in zip(bars, age_stats['用户数'].values):
        axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 100,
                     f'{val:,}', ha='center', fontsize=8)
    # 消费总额+占比
    bars2 = axes[1].bar(age_stats.index.astype(str), age_stats['消费总额'].values/1e6,
                         color='coral', edgecolor='white')
    axes[1].set_title('各年龄段消费总额（标注占比）', fontsize=14, fontweight='bold')
    axes[1].set_ylabel('消费总额（百万元）')
    axes[1].tick_params(axis='x', rotation=45)
    for bar, pct in zip(bars2, age_stats['消费占比'].values):
        axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2,
                     f'{bar.get_height():.1f}M\n({pct:.1f}%)', ha='center', fontsize=8)
    # 平均消���折线
    axes[2].plot(age_stats.index.astype(str), age_stats['平均消费'].values,
                  marker='o', linewidth=2, markersize=8, color='seagreen')
    axes[2].fill_between(range(len(age_stats)), age_stats['平均消费'].values,
                          alpha=0.2, color='seagreen')
    axes[2].set_title('各年龄段平均消费', fontsize=14, fontweight='bold')
    axes[2].set_ylabel('平均消费（元）')
    axes[2].tick_params(axis='x', rotation=45)
    for i, (x, y) in enumerate(zip(range(len(age_stats)), age_stats['平均消费'].values)):
        axes[2].annotate(f'{y:,.0f}', (x, y), textcoords="offset points",
                          xytext=(0, 12), ha='center', fontsize=9)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "02_age_analysis.png"), dpi=150, bbox_inches="tight")
    plt.show()

    top2_age = age_stats.nlargest(2, '消费占比')
    print(f"📝 年龄结论：主力={top2_age.index[0]}({top2_age['消费占比'].iloc[0]:.1f}%) + "
          f"{top2_age.index[1]}({top2_age['消费占比'].iloc[1]:.1f}%)")

    results['age_stats'] = age_stats
    results['top2_age'] = top2_age

    # =========================================================================
    # 2.3 职业维度分析
    # =========================================================================
    print("\n" + "-" * 40)
    print("  2.3 职业维度分析")
    print("-" * 40)

    occ_stats = df.groupby('Occupation').agg(
        用户数=('User_ID', 'nunique'),
        交易次数=('Purchase', 'count'),
        消费总额=('Purchase', 'sum'),
        平均消费=('Purchase', 'mean')
    ).round(2)
    print(f"📊 职业数={len(occ_stats)}，消费TOP5：\n{occ_stats.nlargest(5,'消费总额')[['用户数','消费总额','平均消费']]}")

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    # 用户数TOP10
    top10_u = occ_stats.nlargest(10, '用户数')
    bars = axes[0].barh(range(10), top10_u['用户数'].values, color='steelblue', edgecolor='white')
    axes[0].set_yticks(range(10))
    axes[0].set_yticklabels([f'职业{int(i)}' for i in top10_u.index])
    axes[0].set_title('用户数TOP10职业', fontsize=14, fontweight='bold')
    axes[0].invert_yaxis()
    for bar, val in zip(bars, top10_u['用户数'].values):
        axes[0].text(bar.get_width()+20, bar.get_y()+bar.get_height()/2, f'{val:,}', va='center', fontsize=9)
    # 消费总额TOP10
    top10_s = occ_stats.nlargest(10, '消费总额')
    bars = axes[1].barh(range(10), top10_s['消费总额'].values/1e6, color='coral', edgecolor='white')
    axes[1].set_yticks(range(10))
    axes[1].set_yticklabels([f'职业{int(i)}' for i in top10_s.index])
    axes[1].set_title('消费总额TOP10职业', fontsize=14, fontweight='bold')
    axes[1].invert_yaxis()
    for bar, val in zip(bars, top10_s['消费总额'].values/1e6):
        axes[1].text(bar.get_width()+0.5, bar.get_y()+bar.get_height()/2, f'{val:.1f}M', va='center', fontsize=9)
    # 平均消费TOP10
    top10_a = occ_stats.nlargest(10, '平均消费')
    bars = axes[2].barh(range(10), top10_a['平均消费'].values, color='seagreen', edgecolor='white')
    axes[2].set_yticks(range(10))
    axes[2].set_yticklabels([f'职业{int(i)}' for i in top10_a.index])
    axes[2].set_title('平均消费TOP10职业', fontsize=14, fontweight='bold')
    axes[2].invert_yaxis()
    for bar, val in zip(bars, top10_a['平均消费'].values):
        axes[2].text(bar.get_width()+20, bar.get_y()+bar.get_height()/2, f'{val:,.0f}', va='center', fontsize=9)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "02_occupation_analysis.png"), dpi=150, bbox_inches="tight")
    plt.show()

    highest_spend_occ = occ_stats['消费总额'].idxmax()
    highest_avg_occ = occ_stats['平均消费'].idxmax()
    lowest_avg_occ = occ_stats['平均消费'].idxmin()
    print(f"📝 职业结论：消费总额最高=职业{int(highest_spend_occ)}，"
          f"均消最高=职业{int(highest_avg_occ)}，均消最低=职业{int(lowest_avg_occ)}")

    results['occ_stats'] = occ_stats
    results['highest_spend_occ'] = highest_spend_occ
    results['highest_avg_occ'] = highest_avg_occ
    results['lowest_avg_occ'] = lowest_avg_occ

    # =========================================================================
    # 2.4 婚姻状况维度分析
    # =========================================================================
    print("\n" + "-" * 40)
    print("  2.4 婚姻状况维度分析")
    print("-" * 40)

    marital_counts = df['Marital_Status'].value_counts()
    marital_pct = df['Marital_Status'].value_counts(normalize=True) * 100
    label_map = {True: '已婚', False: '未婚'}

    marital_spend = df.groupby('Marital_Status', observed=False)['Purchase'].agg(
        ['sum', 'mean', 'count']).round(2)
    marital_spend.index = marital_spend.index.map(label_map)
    marital_spend.columns = ['消费总额', '平均消费', '交易次数']
    marital_spend['消费占比'] = (marital_spend['消费总额'] / marital_spend['消费总额'].sum() * 100).round(2)
    print(f"📊 婚姻状况消费统计：\n{marital_spend}")

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    axes[0].pie(marital_counts.values, labels=[label_map.get(k, str(k)) for k in marital_counts.index],
                autopct='%1.1f%%', colors=COLORS_MARITAL, explode=(0.02, 0.02),
                startangle=90, textprops={'fontsize': 11})
    axes[0].set_title('婚姻状况分布', fontsize=14, fontweight='bold')
    bars = axes[1].bar(marital_spend.index, marital_spend['消费总额'].values/1e6,
                        color=COLORS_MARITAL, edgecolor='white')
    axes[1].set_title('已婚/未婚消费总额对比', fontsize=14, fontweight='bold')
    axes[1].set_ylabel('消费总额（百万元）')
    for bar, val in zip(bars, marital_spend['消费总额'].values/1e6):
        axes[1].text(bar.get_x()+bar.get_width()/2, bar.get_height()+5, f'{val:.1f}M',
                     ha='center', fontsize=11, fontweight='bold')
    bars = axes[2].bar(marital_spend.index, marital_spend['平均消费'].values,
                        color=COLORS_MARITAL, edgecolor='white')
    axes[2].set_title('已婚/未婚平均消费对比', fontsize=14, fontweight='bold')
    axes[2].set_ylabel('平均消费（元）')
    for bar, val in zip(bars, marital_spend['平均消费'].values):
        axes[2].text(bar.get_x()+bar.get_width()/2, bar.get_height()+20,
                     f'{val:,.0f}', ha='center', fontsize=11, fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "02_marital_analysis.png"), dpi=150, bbox_inches="tight")
    plt.show()

    married_avg = marital_spend.loc['已婚', '平均消费']
    unmarried_avg = marital_spend.loc['未婚', '平均消费']
    print(f"📝 婚姻结论：已婚均消{married_avg:,.0f} vs 未婚均消{unmarried_avg:,.0f}")

    results['marital_counts'] = marital_counts
    results['marital_pct'] = marital_pct
    results['marital_spend'] = marital_spend
    results['married_avg'] = married_avg
    results['unmarried_avg'] = unmarried_avg

    # =========================================================================
    # 2.5 居住年限维度分析
    # =========================================================================
    print("\n" + "-" * 40)
    print("  2.5 居住年限维度分析")
    print("-" * 40)

    stay_stats = df.groupby('Stay_In_Current_City_Years').agg(
        用户数=('User_ID', 'nunique'),
        交易次数=('Purchase', 'count'),
        消费总额=('Purchase', 'sum'),
        平均消费=('Purchase', 'mean')
    ).round(2)
    stay_stats['消费占比'] = (stay_stats['消费总额'] / stay_stats['消费总额'].sum() * 100).round(2)
    print(f"📊 居住年限消费统计：\n{stay_stats}")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    x = np.arange(len(stay_stats))
    w = 0.35
    axes[0].bar(x - w/2, stay_stats['用户数'].values, w, label='用户数', color='steelblue', edgecolor='white')
    ax_twin = axes[0].twinx()
    ax_twin.bar(x + w/2, stay_stats['消费总额'].values/1e6, w, label='消费总额(百万)', color='coral', edgecolor='white')
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(stay_stats.index.astype(str))
    axes[0].set_title('居住年限—用户数与消费总额', fontsize=14, fontweight='bold')
    h1, l1 = axes[0].get_legend_handles_labels()
    h2, l2 = ax_twin.get_legend_handles_labels()
    axes[0].legend(h1+h2, l1+l2, loc='upper left')

    axes[1].plot(stay_stats.index.astype(str), stay_stats['平均消费'].values,
                  marker='s', linewidth=2, markersize=8, color='seagreen')
    axes[1].fill_between(range(len(stay_stats)), stay_stats['平均消费'].values, alpha=0.2, color='seagreen')
    axes[1].set_title('居住年限—平均消费趋势', fontsize=14, fontweight='bold')
    for i, (xi, y) in enumerate(zip(range(len(stay_stats)), stay_stats['平均消费'].values)):
        axes[1].annotate(f'{y:,.0f}', (xi, y), textcoords="offset points",
                          xytext=(0,12), ha='center', fontsize=9)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "02_stay_years_analysis.png"), dpi=150, bbox_inches="tight")
    plt.show()

    stay_corr = df['Stay_In_Current_City_Years'].corr(df['Purchase'])
    print(f"📝 居住年限结论：相关系数={stay_corr:.4f}，相关性极弱")

    results['stay_stats'] = stay_stats
    results['stay_corr'] = stay_corr

    print("\n✅ 用户画像分析完成！")
    return results


if __name__ == '__main__':
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from modules._01_data_loading import run_data_preprocessing
    df = run_data_preprocessing()
    results = run_user_profile_analysis(df)
    print("\n✅ 模块 _02_user_profile 独立运行完成")
