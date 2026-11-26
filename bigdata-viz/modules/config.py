# =============================================================================
# config.py — 全局配置模块
# 功能：导入所有依赖库、设置matplotlib中文显示、seaborn风格、pandas显示选项
# =============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
from scipy import stats
from scipy.stats import gaussian_kde

warnings.filterwarnings('ignore')

# --- 中文显示配置 ---
import matplotlib.font_manager as fm
import os as _os

# 1. 删除旧字体缓存，强制重新扫描
import matplotlib as _mpl
_cache_dir = _mpl.get_cachedir()
for _fname in _os.listdir(_cache_dir) if _os.path.exists(_cache_dir) else []:
    if _fname.startswith('fontlist'):
        _os.remove(_os.path.join(_cache_dir, _fname))

# 2. 显式注册 SimHei 字体文件
_simhei_path = 'C:/Windows/Fonts/simhei.ttf'
if _os.path.exists(_simhei_path):
    fm.fontManager.addfont(_simhei_path)

# 3. 强制重建字体管理器
fm._load_fontmanager(try_read_cache=False)

# 4. 先设置 seaborn 风格（它会重置字体，所以必须在字体配置之前）
sns.set_style('whitegrid')

# 5. 再设置中文字体（必须在 sns.set_style 之后，否则会被覆盖！）
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Noto Sans SC',
                                    'STXihei', 'Heiti SC', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# 6. 验证：如果 SimHei 不可用则打印警告
_available = {f.name for f in fm.fontManager.ttflist}
if 'SimHei' not in _available:
    print("WARNING: SimHei not found! Available sans-serif:", end=" ")
    print([f.name for f in fm.fontManager.ttflist if 'sans' in f.name.lower() or 'hei' in f.name.lower()][:5])

# --- 显示配置 ---
pd.set_option('display.max_columns', 50)
pd.set_option('display.width', 200)
pd.set_option('display.float_format', lambda x: '%.2f' % x)

# 路径常量
import os
DATA_PATH = "E:/大数据分析与可视化/archive/train.csv"
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 年龄排序（全局常量）
AGE_ORDER = ['0-17', '18-25', '26-35', '36-45', '46-50', '51-55', '55+']

# 配色方案（全局常量）
COLORS_GENDER = ['#FF9999', '#66B2FF']          # 女=粉，男=蓝
COLORS_CITY = ['#FF6B6B', '#4ECDC4', '#45B7D1'] # A=红，B=青，C=蓝
COLORS_MARITAL = ['#FFB347', '#87CEEB']          # 已婚=橙，未婚=蓝

print("✅ config.py 加载完成 — 所有库和全局配置已就绪")
