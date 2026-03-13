"""
参数配置
"""
from dataclasses import dataclass
from datetime import datetime
from typing import List, Dict, Any, Optional
import os

@dataclass
class DataParameters:
    """数据参数配置"""
    # 项目根目录
    PROJECT_ROOT: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # 数据路径配置
    RAW_DATA_PATH: str = "./data/raw"
    MERGED_DATA_PATH: str = "./data/raw/沪深300_历史数据_合并.csv"
    STOCK_DATA_PATH: str = "./data/raw/沪深300数据_baostock/历史数据"
    PROCESSED_DATA_PATH: str = "./data/processed"

    # 时间范围
    DATA_START_DATE: str = "2018-01-01"
    DATA_END_DATE: str = "2025-12-31"
    TRAIN_END_DATE: str = "2023-12-31"
    VALIDATION_END_DATE: str = "2024-12-31"
    TEST_START_DATE: str = "2024-12-31"

    # 设备配置
    DEVICE: str = "cuda"  # 可以改为"cpu"如果GPU有问题

    # 数据参数
    MIN_TRADING_DAYS: int = 200
    SEQUENCE_LENGTH: int = 20
    PREDICTION_WINDOW: int = 5
    BATCH_SIZE: int = 32

    # 股票相关
    INDEX_STOCKS: List[str] = None
    STOCKS: List[str] = None
    TEST_STOCKS: List[str] = None

    # 列名映射（根据你的实际数据）
    COLUMN_MAPPING: Dict[str, str] = None

    def __post_init__(self):
        """初始化后的处理"""
        if self.INDEX_STOCKS is None:
            self.INDEX_STOCKS = ["000300.SH"]  # 沪深300指数代码
        if self.STOCKS is None:
            self.STOCKS = []  # 将在此处填充
        if self.TEST_STOCKS is None:
            self.TEST_STOCKS = ["000001", "000002", "600036"]  # 使用你的股票代码

        # 列名映射 - 从你的数据列名映射到标准列名
        if self.COLUMN_MAPPING is None:
            self.COLUMN_MAPPING = {
                '交易日期': 'date',
                '股票代码': 'code',
                '开盘价': 'open',
                '最高价': 'high',
                '最低价': 'low',
                '收盘价': 'close',
                '昨收盘': 'prev_close',
                '成交量(手)': 'volume',
                '成交额(元)': 'amount',
                '复权状态': 'adjusted_status',
                '换手率(%)': 'turnover_rate',
                '交易状态': 'trade_status',
                '涨跌幅(%)': 'pct_change',
                '市盈率(TTM)': 'pe_ttm',
                '市净率(MRQ)': 'pb_mrq',
                '市销率(TTM)': 'ps_ttm',
                '市现率(TTM)': 'pcf_ttm',
                '是否ST': 'is_st',
                '涨跌额': 'change',
                '振幅(%)': 'amplitude'
            }

        # 确保目录存在
        os.makedirs(self.PROCESSED_DATA_PATH, exist_ok=True)
        os.makedirs(os.path.join(self.PROCESSED_DATA_PATH, "train"), exist_ok=True)
        os.makedirs(os.path.join(self.PROCESSED_DATA_PATH, "val"), exist_ok=True)
        os.makedirs(os.path.join(self.PROCESSED_DATA_PATH, "test"), exist_ok=True)

    def get_absolute_path(self, relative_path: str) -> str:
        """获取绝对路径"""
        if os.path.isabs(relative_path):
            return relative_path
        return os.path.join(self.PROJECT_ROOT, relative_path)

@dataclass
class ModelParameters:
    """模型参数配置"""
    # 模型架构
    INPUT_SIZE: int = 20
    HIDDEN_SIZE: int = 128
    NUM_LAYERS: int = 2
    NUM_HEADS: int = 8
    DROPOUT: float = 0.2

    # 训练参数
    LEARNING_RATE: float = 0.001
    WEIGHT_DECAY: float = 0.0001
    NUM_EPOCHS: int = 100
    PATIENCE: int = 10
    MIN_DELTA: float = 0.0001

    # 损失函数权重
    MSE_WEIGHT: float = 1.0
    CORRELATION_WEIGHT: float = 0.5
    SHARPE_WEIGHT: float = 0.2

@dataclass
class FeatureParameters:
    """特征工程参数"""
    # 价格特征
    USE_PRICE_FEATURES: bool = True
    USE_RETURNS: bool = True
    USE_LOG_RETURNS: bool = True

    # 技术指标
    USE_MOVING_AVERAGES: bool = True
    MA_WINDOWS: List[int] = (5, 10, 20, 60)
    USE_VOLATILITY: bool = True
    VOLATILITY_WINDOWS: List[int] = (5, 20, 60)

    # 统计特征
    USE_STATISTICAL_FEATURES: bool = True
    USE_SKEWNESS_KURTOSIS: bool = True

    # 财务指标
    USE_FINANCIAL_RATIOS: bool = True

    # 目标特征
    PREDICTION_HORIZONS: List[int] = (1, 5, 20)

    # 缺失值处理
    FILL_METHOD: str = "ffill"  # 前向填充
    DROP_NAN: bool = True
    DROP_THRESHOLD: float = 0.5  # 如果缺失值超过50%则删除

@dataclass
class StrategyParameters:
    """策略参数配置"""
    # 交易参数
    INITIAL_CAPITAL: float = 1000000.0
    TRANSACTION_COST: float = 0.001  # 交易成本
    POSITION_LIMIT: float = 0.1  # 单只股票仓位限制
    MAX_POSITION: float = 0.3  # 最大仓位

    # 风险参数
    STOP_LOSS: float = 0.1  # 止损线
    TAKE_PROFIT: float = 0.2  # 止盈线
    MAX_DRAWDOWN: float = 0.2  # 最大回撤

    # 策略参数
    REBALANCE_FREQ: str = "W"  # 调仓频率：W=周，M=月
    SIGNAL_THRESHOLD: float = 0.1  # 信号阈值
    MIN_HOLDING_DAYS: int = 5  # 最小持有天数

@dataclass
class BacktestParameters:
    """回测参数配置"""
    # 回测时间
    START_DATE: str = "2024-01-01"
    END_DATE: str = "2024-12-31"

    # 评估指标
    METRICS: List[str] = None

    # 基准
    BENCHMARK: str = "000300.SH"  # 沪深300

    def __post_init__(self):
        if self.METRICS is None:
            self.METRICS = [
                "total_return", "annual_return", "sharpe_ratio",
                "max_drawdown", "volatility", "win_rate"
            ]

# 创建实例
data_params = DataParameters()
model_params = ModelParameters()
feature_params = FeatureParameters()
strategy_params = StrategyParameters()
backtest_params = BacktestParameters()