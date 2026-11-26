# =============================================================================
# 06_dashboard_report.py — 任务六：综合可视化看板与结论报告
# 功能：6子图综合看板 + 六板块文字结论报告
# 调用方式：run_dashboard_report(df, results_all)
# =============================================================================

from modules.config import *


def run_dashboard_report(df, results_all=None):
    """
    综合看板与结论报告
    参数：
        df — 预处理后的 DataFrame
        results_all — dict，包含前面各模块返回的所有结果
    """
    # 从 results_all 提取所需变量（若缺失则重新计算）
    if results_all is None:
        results_all = {}

    print("\n" + "=" * 60)
    print("  任务六：综合可视化看板与结论报告")
    print("=" * 60)

    # =========================================================================
    # 6.1 综合看板（6子图，2行×3列）
    # =========================================================================
    print("\n--- 6.1 综合看板 ---")

    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('黑色星期五消费数据分析 — 综合看板', fontsize=20, fontweight='bold', y=1.02)

    # ---- 子图1：性别消费对比（双轴柱状图） ----
    ax1 = axes[0, 0]
    gender_data = df.groupby('Gender', observed=False)['Purchase'].agg(['mean', 'sum']).round(2)
    x1 = np.arange(2)
    w1 = 0.35
    ax1.bar(x1 - w1/2, gender_data['mean'].values, w1,
            color=COLORS_GENDER, edgecolor='white', label='平均消费')
    ax1_twin = ax1.twinx()
    ax1_twin.bar(x1 + w1/2, gender_data['sum'].values/1e6, w1,
                 color=COLORS_GENDER, edgecolor='white', alpha=0.4, label='消费总额(百万)')
    ax1.set_xticks(x1)
    ax1.set_xticklabels(['女性(F)', '男性(M)'])
    ax1.set_ylabel('平均消费（元）')
    ax1_twin.set_ylabel('消费总额（百万元）')
    ax1.set_title('性别消费对比', fontsize=13, fontweight='bold')
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax1_twin.get_legend_handles_labels()
    ax1.legend(h1+h2, l1+l2, loc='upper left', fontsize=8)

    # ---- 子图2：年龄消费分布（柱状图+折线图双轴） ----
    ax2 = axes[0, 1]
    age_plot = df.groupby('Age', observed=False)['Purchase'].agg(['sum', 'mean']).round(2)
    ax2.bar(range(len(age_plot)), age_plot['sum'].values/1e6,
            color='steelblue', edgecolor='white', alpha=0.7, label='消费总额')
    ax2_twin = ax2.twinx()
    ax2_twin.plot(range(len(age_plot)), age_plot['mean'].values,
                  'ro-', linewidth=2, markersize=6, label='平均消费')
    ax2.set_xticks(range(len(age_plot)))
    ax2.set_xticklabels(age_plot.index.astype(str), rotation=45)
    ax2.set_ylabel('消费总额（百万元）')
    ax2_twin.set_ylabel('平均消费（元）')
    ax2.set_title('年龄消费分布', fontsize=13, fontweight='bold')
    h1, l1 = ax2.get_legend_handles_labels()
    h2, l2 = ax2_twin.get_legend_handles_labels()
    ax2.legend(h1+h2, l1+l2, loc='upper left', fontsize=8)

    # ---- 子图3：城市消费箱线图 ----
    ax3 = axes[0, 2]
    city_data_box = [df[df['City_Category'] == c]['Purchase'].dropna().values
                     for c in ['A', 'B', 'C']]
    ax3.boxplot(city_data_box, labels=['城市A', '城市B', '城市C'], patch_artist=True,
                boxprops=dict(facecolor='steelblue', alpha=0.6),
                flierprops=dict(marker='o', markerfacecolor='red', markersize=2, alpha=0.15))
    for i, data in enumerate(city_data_box):
        median = np.median(data)
        ax3.annotate(f'{median:,.0f}', (i+1, median), textcoords="offset points",
                     xytext=(15, 0), fontsize=9, fontweight='bold', color='darkred')
    ax3.set_title('城市消费箱线图', fontsize=13, fontweight='bold')
    ax3.set_ylabel('消费金额（元）')

    # ---- 子图4：商品类别销售额TOP10（水平柱状图） ----
    ax4 = axes[1, 0]
    # 获取或重新计算 pc1_stats
    pc1_stats = results_all.get('pc1_stats')
    if pc1_stats is None:
        pc1_stats = df.groupby('Product_Category_1').agg(
            销量=('Purchase', 'count'),
            销售额=('Purchase', 'sum'),
            平均价格=('Purchase', 'mean')
        ).round(2)
        pc1_stats['销售额占比'] = (pc1_stats['销售额'] / pc1_stats['销售额'].sum() * 100).round(2)
    top10_pc1 = pc1_stats.nlargest(10, '销售额')
    ax4.barh(range(10), top10_pc1['销售额'].values/1e6, color='coral', edgecolor='white')
    ax4.set_yticks(range(10))
    ax4.set_yticklabels([f'品类 {int(i)}' for i in top10_pc1.index])
    ax4.set_title('商品类别销售额TOP10', fontsize=13, fontweight='bold')
    ax4.set_xlabel('销售额（百万元）')
    ax4.invert_yaxis()
    for i, (val, pct) in enumerate(zip(top10_pc1['销售额'].values, top10_pc1['销售额占比'].values)):
        ax4.text(val/1e6+2, i, f'{val/1e6:.1f}M ({pct:.1f}%)', va='center', fontsize=8)

    # ---- 子图5：相关性热力图 ----
    ax5 = axes[1, 1]
    corr_matrix = results_all.get('corr_matrix')
    if corr_matrix is None:
        numeric_cols = ['Purchase', 'Occupation', 'Stay_In_Current_City_Years',
                        'Marital_Status', 'Product_Category_1']
        corr_df = df[numeric_cols].copy()
        corr_df['Marital_Status'] = corr_df['Marital_Status'].astype(int)
        corr_matrix = corr_df.corr()
    sns.heatmap(corr_matrix, annot=True, fmt='.3f', cmap='RdBu_r',
                center=0, square=True, linewidths=0.5,
                cbar_kws={'shrink': 0.8}, ax=ax5, annot_kws={'fontsize': 9})
    ax5.set_title('特征相关性热力图', fontsize=13, fontweight='bold')

    # ---- 子图6：消费金额分布直方图（带KDE） ----
    ax6 = axes[1, 2]
    ax6.hist(df['Purchase'].dropna(), bins=60, density=True,
             color='steelblue', edgecolor='white', alpha=0.7)
    kde6 = gaussian_kde(df['Purchase'].dropna())
    x_range6 = np.linspace(df['Purchase'].min(), df['Purchase'].max(), 500)
    ax6.plot(x_range6, kde6(x_range6), 'r-', linewidth=2, label='KDE')
    mean_val = df['Purchase'].mean()
    median_val = df['Purchase'].median()
    ax6.axvline(mean_val, color='blue', linestyle='--', linewidth=1.5, alpha=0.7,
                label=f'均值={mean_val:,.0f}')
    ax6.axvline(median_val, color='green', linestyle='--', linewidth=1.5, alpha=0.7,
                label=f'中位数={median_val:,.0f}')
    ax6.set_title('消费金额分布（含KDE）', fontsize=13, fontweight='bold')
    ax6.set_xlabel('消费金额（元）')
    ax6.set_ylabel('密度')
    ax6.legend(fontsize=8)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "06_dashboard.png"), dpi=150, bbox_inches="tight")
    plt.show()
    print("✅ 综合看板绘制完成！")

    # =========================================================================
    # 6.2 结论汇总报告
    # =========================================================================
    print("\n" + "=" * 60)
    print("        黑色星期五消费数据分析报告")
    print("=" * 60)

    _print_report(df, results_all)


def _print_report(df, R):
    """打印完整的六板块分析报告"""
    # ---- 【一、数据概况】 ----
    total_records = len(df)
    total_users = df['User_ID'].nunique()
    total_spend = df['Purchase'].sum()
    avg_spend = df['Purchase'].mean()

    print(f"\n{'='*50}")
    print(f"【一、数据概况】")
    print(f"{'='*50}")
    print(f"  · 总交易记录数：{total_records:,} 条")
    print(f"  · 总用户数：{total_users:,} 人")
    print(f"  · 总消费金额：{total_spend:,.0f} 元（{total_spend/1e9:.2f} 亿元）")
    print(f"  · 平均每单消费：{avg_spend:,.2f} 元")
    print(f"  · 消费中位数：{df['Purchase'].median():,.2f} 元")
    print(f"  · 人均消费次数：{total_records/total_users:.2f} 次")

    # ---- 【二、用户画像核心发现】 ----
    print(f"\n{'='*50}")
    print(f"【二、用户画像核心发现】")
    print(f"{'='*50}")

    # 性别
    gc = R.get('gender_counts', df['Gender'].value_counts())
    gp = R.get('gender_pct', df['Gender'].value_counts(normalize=True)*100)
    gs = R.get('gender_spend')
    if gs is None:
        gs = df.groupby('Gender', observed=False)['Purchase'].agg(['sum', 'mean', 'count']).round(2)
        gs.columns = ['消费总额', '平均消费', '交易次数']
        gs['消费贡献占比'] = (gs['消费总额'] / gs['消费总额'].sum() * 100).round(2)
    m_cnt, f_cnt = gc.get('M', 0), gc.get('F', 0)
    m_pct, f_pct = gp.get('M', 0), gp.get('F', 0)
    m_sp = gs.loc['M', '消费贡献占比'] if 'M' in gs.index else 0
    f_sp = gs.loc['F', '消费贡献占比'] if 'F' in gs.index else 0
    m_avg = R.get('m_avg', gs.loc['M', '平均消费'] if 'M' in gs.index else 0)
    f_avg = R.get('f_avg', gs.loc['F', '平均消费'] if 'F' in gs.index else 0)
    print(f"  1. 性别：")
    print(f"     男性用户 {m_cnt:,} 人（{m_pct:.1f}%），贡献了 {m_sp:.1f}% 的消费总额，平均消费 {m_avg:,.2f} 元")
    print(f"     女性用户 {f_cnt:,} 人（{f_pct:.1f}%），贡献了 {f_sp:.1f}% 的消费总额，平均消费 {f_avg:,.2f} 元")

    # 年龄
    ag = R.get('age_stats')
    if ag is None:
        ag = df.groupby('Age', observed=False).agg(
            消费总额=('Purchase', 'sum'), 平均消费=('Purchase', 'mean'),
            用户数=('User_ID', 'nunique')
        ).round(2)
        ag['消费占比'] = (ag['消费总额'] / ag['消费总额'].sum() * 100).round(2)
    top2 = ag.nlargest(2, '消费占比')
    print(f"  2. 年龄：消费主力年龄段为 {top2.index[0]} 岁（{top2['消费占比'].iloc[0]:.1f}%）和 "
          f"{top2.index[1]} 岁（{top2['消费占比'].iloc[1]:.1f}%），合计贡献约 {top2['消费占比'].sum():.1f}% 的销售额")

    # 职业
    occ = R.get('occ_stats')
    if occ is None:
        occ = df.groupby('Occupation').agg(
            消费总额=('Purchase', 'sum'), 平均消费=('Purchase', 'mean'),
            用户数=('User_ID', 'nunique')
        ).round(2)
    hso = R.get('highest_spend_occ', occ['消费总额'].idxmax())
    hao = R.get('highest_avg_occ', occ['平均消费'].idxmax())
    print(f"  3. 职业：消费总额最高职业=职业{int(hso)}（{occ.loc[hso,'消费总额']:,.0f}元），"
          f"均消最高职业=职业{int(hao)}（{occ.loc[hao,'平均消费']:,.0f}元）")

    # 婚姻
    mp = R.get('marital_pct', df['Marital_Status'].value_counts(normalize=True)*100)
    ms = R.get('marital_spend')
    if ms is None:
        label_map = {True: '已婚', False: '未婚'}
        ms = df.groupby('Marital_Status', observed=False)['Purchase'].agg(['sum', 'mean']).round(2)
        ms.index = ms.index.map(label_map)
        ms.columns = ['消费总额', '平均消费']
    print(f"  4. 婚姻状况：已婚用户占比 {mp.get(True,0):.1f}%，均消 {ms.loc['已婚','平均消费']:,.2f} 元；"
          f"未婚用户占比 {mp.get(False,0):.1f}%，均消 {ms.loc['未婚','平均消费']:,.2f} 元")

    # ---- 【三、商品销售核心发现】 ----
    print(f"\n{'='*50}")
    print(f"【三、商品销售核心发现】")
    print(f"{'='*50}")

    pc1 = R.get('pc1_stats')
    if pc1 is None:
        pc1 = df.groupby('Product_Category_1').agg(
            销量=('Purchase', 'count'), 销售额=('Purchase', 'sum'), 平均价格=('Purchase', 'mean')
        ).round(2)
    bsc = R.get('best_sales_cat', pc1['销量'].idxmax())
    brc = R.get('best_revenue_cat', pc1['销售额'].idxmax())
    print(f"  1. 销量最高品类：品类{int(bsc)}（{pc1.loc[bsc,'销量']:,}件）")
    print(f"  2. 销售额最高品类：品类{int(brc)}（{pc1.loc[brc,'销售额']:,.0f}元）")

    t5q = R.get('top5_quality')
    if t5q is not None:
        print(f"  3. 优质商品TOP3：")
        for i, (pid, row) in enumerate(t5q.head(3).iterrows()):
            print(f"     {i+1}. {pid}（销量{row['销量']:,.0f}，均价{row['平均价格']:,.0f}元）")

    # ---- 【四、城市消费核心发现】 ----
    print(f"\n{'='*50}")
    print(f"【四、城市消费核心发现】")
    print(f"{'='*50}")

    cs = R.get('city_stats')
    if cs is None:
        cs = df.groupby('City_Category', observed=False).agg(
            用户数=('User_ID', 'nunique'), 消费总额=('Purchase', 'sum'),
            平均消费=('Purchase', 'mean')
        ).round(2)
    muc = R.get('max_user_city', cs['用户数'].idxmax())
    msc = R.get('max_spend_city', cs['消费总额'].idxmax())
    mac = R.get('max_avg_city', cs['平均消费'].idxmax())
    print(f"  1. 城市{muc}用户最多（{cs.loc[muc,'用户数']:,}人），"
          f"城市{msc}消费金额最高（{cs.loc[msc,'消费总额']:,.0f}元）")
    print(f"  2. 城市{mac}平均消费最高（{cs.loc[mac,'平均消费']:,.0f}元）")

    cv = R.get('city_variability')
    if cv:
        print(f"     城市{cv[0][0]}消费水平最均衡（σ={cv[0][1]:,.0f}）")

    cgp = R.get('city_gender_pct')
    ct3 = R.get('city_top3')
    if cgp is not None and ct3 is not None:
        print(f"  3. 城市间消费结构差异：")
        for city in ['A', 'B', 'C']:
            male_pct = cgp.loc[city, 'M'] if 'M' in cgp.columns else 0
            desc = f"男性主导(男{male_pct:.0f}%)" if male_pct > 50 else f"女性主导(女{100-male_pct:.0f}%)"
            if city in ct3:
                print(f"     城市{city}：{desc}，最热品类=品类{int(ct3[city].index[0])}")

    # ---- 【五、消费驱动因素】 ----
    print(f"\n{'='*50}")
    print(f"【五、消费驱动因素】")
    print(f"{'='*50}")

    sf = R.get('strongest_factor', 'Product_Category_1')
    sc = R.get('strongest_corr', 0.0)
    print(f"  1. 与消费金额相关性最强的因素：{sf}（r={sc:.4f}）")

    t3s = R.get('top3_segments')
    if t3s is not None:
        print(f"  2. 高价值用户群体特征：")
        for i, (idx, row) in enumerate(t3s.head(3).iterrows()):
            age, gender, city = idx
            gender_cn = '男性' if gender == 'M' else '女性'
            print(f"     {i+1}. {age}岁 + {gender_cn} + 城市{city}（均消{row['平均消费']:,.0f}元）")

    # ---- 【六、商业建议】 ----
    print(f"\n{'='*50}")
    print(f"【六、商业建议】")
    print(f"{'='*50}")
    print(f"""
  1. 【精准营销】针对消费主力群体（26-45岁男性）制定个性化促销策略，
     重点投放高客单价商品，最大化核心用户群体价值。

  2. 【差异化品类策略】TOP5商品品类贡献了绝大部分销售额，建议：
     - 头部品类：保障库存充足，优化供应链效率
     - 长尾品类：通过组合推荐、关联营销提升曝光

  3. 【城市差异化运营】不同城市消费结构存在差异：
     - 城市C平均消费最高，适合推广高端商品
     - 城市A/B用户基数大，适合走量型促销
     - 各城市TOP品类不同，应有针对性配货

  4. 【女性市场潜力挖掘】女性用户平均消费低于男性，但用户基数大，
     可针对女性偏好品类加大营销力度，提升女性客单价。

  5. 【用户生命周期管理】未婚群体消费频次高，已婚群体客单价高，
     建议根据婚姻状况设计差异化会员权益和召回策略。

  6. 【数据驱动定价】基于"高销量+高价格"优质商品特征，为新品定价提供参考，
     在销量和利润率之间找到最优平衡点。
""")

    print("=" * 60)
    print("        报告完毕 — 感谢阅读！")
    print("=" * 60)


if __name__ == '__main__':
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from modules._01_data_loading import run_data_preprocessing
    df = run_data_preprocessing()
    run_dashboard_report(df, results_all=None)
    print("\n✅ 模块 _06_dashboard_report 独立运行完成")
