# =============================================================================
# modules/__init__.py — 模块包初始化
# =============================================================================
from modules.config import *
from modules._01_data_loading import run_data_preprocessing
from modules._02_user_profile import run_user_profile_analysis
from modules._03_product_analysis import run_product_analysis
from modules._04_city_analysis import run_city_analysis
from modules._05_correlation import run_correlation_analysis
from modules._06_dashboard_report import run_dashboard_report

__all__ = [
    'run_data_preprocessing',
    'run_user_profile_analysis',
    'run_product_analysis',
    'run_city_analysis',
    'run_correlation_analysis',
    'run_dashboard_report',
]
