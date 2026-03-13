"""
路径配置文件
"""
from pathlib import Path

# 项目根目录
PROJECT_ROOT = Path(__file__).parent.parent

# 数据目录
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
FEATURES_DATA_DIR = DATA_DIR / "features"

# 模型目录
MODELS_DIR = PROJECT_ROOT / "models"
TRADITIONAL_MODELS_DIR = MODELS_DIR / "traditional"
LSTM_MODELS_DIR = MODELS_DIR / "lstm"
ENSEMBLE_MODELS_DIR = MODELS_DIR / "ensemble"

# 结果目录
RESULTS_DIR = PROJECT_ROOT / "results"
BACKTEST_RESULTS_DIR = RESULTS_DIR / "backtest"
FIGURES_DIR = RESULTS_DIR / "figures"
REPORTS_DIR = RESULTS_DIR / "reports"

# 日志目录
LOGS_DIR = PROJECT_ROOT / "logs"

# 创建所有目录（可选，可以在主程序中创建）
for directory in [
    DATA_DIR, RAW_DATA_DIR, PROCESSED_DATA_DIR, FEATURES_DATA_DIR,
    MODELS_DIR, TRADITIONAL_MODELS_DIR, LSTM_MODELS_DIR, ENSEMBLE_MODELS_DIR,
    RESULTS_DIR, BACKTEST_RESULTS_DIR, FIGURES_DIR, REPORTS_DIR,
    LOGS_DIR
]:
    directory.mkdir(parents=True, exist_ok=True)