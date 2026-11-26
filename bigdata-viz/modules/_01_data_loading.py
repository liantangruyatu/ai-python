# =============================================================================
# 01_data_loading.py — 任务一：数据加载与预处理
# 功能：数据加载、缺失值处理、数据类型优化、异常值检测、特征工程
# 调用方式：processed_df = run_data_preprocessing()
# =============================================================================

from modules.config import *


def run_data_preprocessing():
    """
    执行完整的数据加载与预处理流程
    返回：处理后的 DataFrame
    """
    print("\n" + "=" * 60)
    print("  任务一：数据加载与预处理")
    print("=" * 60)

    # =========================================================================
    # 1.1 数据加载
    # =========================================================================
    print("\n--- 1.1 数据加载 ---")

    try:
        df = pd.read_csv(DATA_PATH, encoding='utf-8')
        print("✅ 使用 utf-8 编码成功加载数据")
    except UnicodeDecodeError:
        df = pd.read_csv(DATA_PATH, encoding='latin-1')
        print("⚠️ utf-8 编码失败，使用 latin-1 编码加载数据")

    print(f"\n📊 数据形状（行数 × 列数）：{df.shape[0]:,} × {df.shape[1]}")
    print(f"   特征列：{list(df.columns)}")

    print("\n📋 数据预览（前5行）：")
    print(df.head().to_string())

    print("\n📌 各列数据类型：")
    print(df.dtypes)

    # =========================================================================
    # 1.2 缺失值与重复值处理
    # =========================================================================
    print("\n--- 1.2 缺失值与重复值处理 ---")

    missing = df.isnull().sum()
    missing_pct = (df.isnull().sum() / len(df) * 100).round(2)
    missing_df = pd.DataFrame({'缺失数量': missing, '缺失比例(%)': missing_pct})
    missing_info = missing_df[missing_df['缺失数量'] > 0]
    if len(missing_info) > 0:
        print(f"\n📌 缺失值统计：\n{missing_info}")

        # 可视化缺失值
        fig, ax = plt.subplots(figsize=(10, 4))
        bars = ax.bar(missing_info.index, missing_info['缺失数量'],
                       color='steelblue', edgecolor='white')
        for bar, val in zip(bars, missing_info['缺失数量']):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1000,
                    f'{val:,}\n({val/len(df)*100:.2f}%)', ha='center', fontsize=9)
        ax.set_title('各列缺失值分布', fontsize=14, fontweight='bold')
        ax.set_ylabel('缺失数量')
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, "01_missing_values.png"), dpi=150, bbox_inches="tight")
        plt.show()

    # 缺失值填充：子类别缺失=该商品无子类别，用0填充
    df['Product_Category_2'] = df['Product_Category_2'].fillna(0)
    df['Product_Category_3'] = df['Product_Category_3'].fillna(0)
    print("✅ 已将 Product_Category_2/3 缺失值填充为 0（表示无子类别）")

    # 重复值处理
    duplicates = df.duplicated().sum()
    print(f"\n📌 完全重复行数：{duplicates:,}")
    if duplicates > 0:
        df = df.drop_duplicates()
        print(f"✅ 已删除 {duplicates:,} 条完全重复记录")
    else:
        print("✅ 无完全重复记录")

    # =========================================================================
    # 1.3 数据类型优化
    # =========================================================================
    print("\n--- 1.3 数据类型优化 ---")

    mem_before = df.memory_usage(deep=True).sum() / (1024**2)
    print(f"📊 优化前内存占用：{mem_before:.2f} MB")

    # Stay_In_Current_City_Years：'4+' → 4，转为 int
    df['Stay_In_Current_City_Years'] = df['Stay_In_Current_City_Years'].replace('4+', '4').astype(int)

    df['Gender'] = df['Gender'].astype('category')
    df['Age'] = pd.Categorical(df['Age'], categories=AGE_ORDER, ordered=True)
    df['City_Category'] = df['City_Category'].astype('category')
    df['Marital_Status'] = df['Marital_Status'].astype(bool)
    df['Product_Category_1'] = df['Product_Category_1'].astype(int)
    df['Product_Category_2'] = df['Product_Category_2'].astype(int)
    df['Product_Category_3'] = df['Product_Category_3'].astype(int)

    mem_after = df.memory_usage(deep=True).sum() / (1024**2)
    print(f"📊 优化后内存占用：{mem_after:.2f} MB")
    print(f"📊 内存节省：{mem_before - mem_after:.2f} MB ({(1 - mem_after/mem_before)*100:.1f}%)")

    # =========================================================================
    # 1.4 异常值检测
    # =========================================================================
    print("\n--- 1.4 异常值检测（Purchase） ---")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # 箱线图
    axes[0].boxplot(df['Purchase'].dropna().values, vert=True, patch_artist=True,
                    boxprops=dict(facecolor='steelblue', alpha=0.6),
                    flierprops=dict(marker='o', markerfacecolor='red', markersize=3, alpha=0.3))
    axes[0].set_title('Purchase 箱线图（异常值检测）', fontsize=14, fontweight='bold')
    axes[0].set_ylabel('消费金额 (Purchase)')
    axes[0].set_xticklabels(['Purchase'])

    # 直方图+KDE
    axes[1].hist(df['Purchase'], bins=80, color='steelblue', edgecolor='white', alpha=0.7, density=True)
    kde = gaussian_kde(df['Purchase'].dropna())
    x_range = np.linspace(df['Purchase'].min(), df['Purchase'].max(), 500)
    axes[1].plot(x_range, kde(x_range), 'r-', linewidth=2, label='KDE')
    axes[1].set_title('Purchase 分布直方图', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('消费金额')
    axes[1].set_ylabel('密度')
    axes[1].legend()
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "01_purchase_outliers.png"), dpi=150, bbox_inches="tight")
    plt.show()

    # IQR 计算
    Q1 = df['Purchase'].quantile(0.25)
    Q3 = df['Purchase'].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    print(f"\n📊 Purchase 统计量：")
    print(f"   Q1={Q1:,.2f}  Q3={Q3:,.2f}  IQR={IQR:,.2f}")
    print(f"   下界={lower_bound:,.2f}  上界={upper_bound:,.2f}")

    outliers = df[(df['Purchase'] < lower_bound) | (df['Purchase'] > upper_bound)]
    outlier_count = len(outliers)
    outlier_pct = outlier_count / len(df) * 100
    print(f"\n📌 异常值数量：{outlier_count:,} 条（{outlier_pct:.2f}%）")

    print("\n💡 处理策略：保留异常值")
    print("   理由：1) 占比极低不影响整体分析")
    print("         2) 黑五期间大额购买是真实商业特征")
    print("         3) 剔除会损失高价值客户信息")

    # =========================================================================
    # 1.5 特征工程
    # =========================================================================
    print("\n--- 1.5 特征工程 ---")

    # 消费等级：按33%/67%分位分为低/中/高
    p33 = df['Purchase'].quantile(0.33)
    p67 = df['Purchase'].quantile(0.67)
    df['Purchase_Level'] = pd.cut(df['Purchase'],
                                   bins=[-np.inf, p33, p67, np.inf],
                                   labels=['低', '中', '高'])

    print(f"📊 消费等级划分（分位数法）：低≤{p33:,.0f} < 中≤{p67:,.0f} < 高")
    print(f"   各等级分布：\n{df['Purchase_Level'].value_counts().sort_index()}")

    # 用户消费总额
    user_total_spend = df.groupby('User_ID')['Purchase'].sum().reset_index()
    user_total_spend.columns = ['User_ID', 'Total_Spend']
    df = df.merge(user_total_spend, on='User_ID', how='left')

    print(f"\n📊 用户消费总额统计：")
    print(f"   唯一用户数：{user_total_spend['User_ID'].nunique():,}")
    print(f"   人均消费总额：{user_total_spend['Total_Spend'].mean():,.2f}")
    print(f"   中位数消费总额：{user_total_spend['Total_Spend'].median():,.2f}")

    print(f"\n✅ 数据预处理完成！最终形状：{df.shape[0]:,}行 × {df.shape[1]}列")
    return df


# =============================================================================
# 独立运行支持
# =============================================================================
if __name__ == '__main__':
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    # modules.config 已在顶部通过 from modules.config import * 导入
    df = run_data_preprocessing()
    print("\n✅ 模块 _01_data_loading 独立运行完成")
