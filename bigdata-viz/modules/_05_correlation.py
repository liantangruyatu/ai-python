# =============================================================================
# 05_correlation.py — 任务五：相关性分析与综合建模
# 功能：相关系数矩阵+热力图、分组聚合深度分析、高价值用户群体识别
# 调用方式：results = run_correlation_analysis(df)
# =============================================================================

from modules.config import *


def run_correlation_analysis(df):
    """
    相关性分析与分组聚合深度分析
    参数：df — 预处理后的 DataFrame
    返回：results — 包含 corr_matrix, top3_segments 等
    """
    results = {}

    print("\n" + "=" * 60)
    print("  任务五：相关性分析与综合建模")
    print("=" * 60)

    # =========================================================================
    # 5.1 相关性分析
    # =========================================================================
    print("\n" + "-" * 40)
    print("  5.1 相关性分析")
    print("-" * 40)

    numeric_cols = ['Purchase', 'Occupation', 'Stay_In_Current_City_Years',
                    'Marital_Status', 'Product_Category_1']
    corr_df = df[numeric_cols].copy()
    corr_df['Marital_Status'] = corr_df['Marital_Status'].astype(int)

    corr_matrix = corr_df.corr()
    print(f"📊 相关系数矩阵：\n{corr_matrix.round(4)}")

    # 热力图
    fig, ax = plt.subplots(figsize=(10, 8))
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)
    sns.heatmap(corr_matrix, annot=True, fmt='.4f', cmap='RdBu_r',
                center=0, square=True, mask=mask,
                linewidths=0.5, cbar_kws={'shrink': 0.8},
                annot_kws={'fontsize': 11}, ax=ax)
    ax.set_title('特征相关性热力图', fontsize=16, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "05_correlation_heatmap.png"), dpi=150, bbox_inches="tight")
    plt.show()

    # 与Purchase相关性最强的因素
    purchase_corr = corr_matrix['Purchase'].drop('Purchase').abs()
    strongest_factor = purchase_corr.idxmax()
    strongest_corr = corr_matrix.loc['Purchase', strongest_factor]

    print(f"📝 消费金额核心驱动因素：")
    print(f"   最强相关：{strongest_factor}（r={strongest_corr:.4f}）")
    for col in purchase_corr.sort_values(ascending=False).index:
        val = corr_matrix.loc['Purchase', col]
        direction = '正' if val > 0 else '负'
        strength = '强' if abs(val) > 0.3 else ('中等' if abs(val) > 0.1 else '弱')
        print(f"   Purchase ↔ {col}：{val:+.4f}（{direction}相关，{strength}）")
    print(f"   综合：单一特征相关性均较弱（|r|<0.3），消费受多重因素共同影响")

    # =========================================================================
    # 5.2 分组聚合深度分析
    # =========================================================================
    print("\n" + "-" * 40)
    print("  5.2 分组聚合深度分析")
    print("-" * 40)

    # 性别 × 年龄段
    gender_age_pivot = df.pivot_table(values='Purchase', index='Age',
                                       columns='Gender', aggfunc='mean',
                                       observed=False).round(2)
    print(f"📊 性别×年龄段 平均消费：\n{gender_age_pivot}")

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # 子图1：性别×年龄段热力图
    sns.heatmap(gender_age_pivot, annot=True, fmt='.0f', cmap='YlOrRd',
                linewidths=0.5, cbar_kws={'label': '平均消费（元）'}, ax=axes[0])
    axes[0].set_title('性别 × 年龄段 平均消费热力图', fontsize=13, fontweight='bold')

    # 子图2：城市×性别
    city_gender_pivot = df.pivot_table(values='Purchase', index='City_Category',
                                        columns='Gender', aggfunc='mean',
                                        observed=False).round(2)
    city_gender_pivot.index = ['城市A', '城市B', '城市C']
    city_gender_pivot.plot(kind='bar', ax=axes[1], color=COLORS_GENDER, edgecolor='white')
    axes[1].set_title('城市 × 性别 平均消费', fontsize=13, fontweight='bold')
    axes[1].set_ylabel('平均消费（元）')
    axes[1].set_xticklabels(axes[1].get_xticklabels(), rotation=0)
    axes[1].legend(['女性(F)', '男性(M)'])
    for c in axes[1].containers:
        axes[1].bar_label(c, fmt='%.0f', fontsize=8)

    # 子图3：年龄×婚姻状况
    age_marital_pivot = df.pivot_table(values='Purchase', index='Age',
                                        columns='Marital_Status', aggfunc='mean',
                                        observed=False).round(2)
    age_marital_pivot.columns = ['未婚', '已婚']
    age_marital_pivot.plot(kind='bar', ax=axes[2], color=['#87CEEB', '#FFB347'], edgecolor='white')
    axes[2].set_title('年龄 × 婚姻状况 平均消费', fontsize=13, fontweight='bold')
    axes[2].set_ylabel('平均消费（元）')
    axes[2].set_xticklabels(axes[2].get_xticklabels(), rotation=45)
    axes[2].legend(['未婚', '已婚'])
    for c in axes[2].containers:
        axes[2].bar_label(c, fmt='%.0f', fontsize=7)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "05_group_aggregation.png"), dpi=150, bbox_inches="tight")
    plt.show()

    # --- 高价值用户群体 TOP3 ---
    user_segments = df.groupby(['Age', 'Gender', 'City_Category'], observed=False).agg(
        平均消费=('Purchase', 'mean'),
        用户数=('User_ID', 'nunique'),
        消费总额=('Purchase', 'sum')
    ).round(2)

    user_segments_filtered = user_segments[user_segments['用户数'] > 100]
    top3_segments = user_segments_filtered.nlargest(3, '平均消费')

    print("📊 高价值用户群体 TOP3：")
    for i, (idx, row) in enumerate(top3_segments.iterrows()):
        age, gender, city = idx
        gender_label = '男' if gender == 'M' else '女'
        print(f"   {i+1}. {age}岁 + {gender_label}性 + 城市{city} | "
              f"均消{row['平均消费']:,.0f}元 | 用户{row['用户数']:,}人 | "
              f"总额{row['消费总额']:,.0f}元")

    print("📝 高价值群体特征：中年男性(26-50岁)消费金额最高，城市C高消费用户集中")

    # 保存结果
    results['corr_matrix'] = corr_matrix
    results['strongest_factor'] = strongest_factor
    results['strongest_corr'] = strongest_corr
    results['top3_segments'] = top3_segments
    results['gender_age_pivot'] = gender_age_pivot
    results['city_gender_pivot'] = city_gender_pivot
    results['age_marital_pivot'] = age_marital_pivot

    print("\n✅ 相关性分析完成！")
    return results


if __name__ == '__main__':
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from modules._01_data_loading import run_data_preprocessing
    df = run_data_preprocessing()
    results = run_correlation_analysis(df)
    print("\n✅ 模块 _05_correlation 独立运行完成")
