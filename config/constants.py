"""
常量定义
"""

# 股票代码
HS300_INDEX = '000300.SH'

# 行业分类
INDUSTRIES = [
    '金融', '消费', '医药', '科技', '工业',
    '材料', '能源', '公用事业', '房地产', '其他'
]

# 市场状态
MARKET_STATUS = {
    'bull': '牛市',
    'bear': '熊市',
    'shock': '震荡市'
}

# 交易信号
TRADE_SIGNAL = {
    'BUY': 1,
    'SELL': -1,
    'HOLD': 0
}

# 评估指标阈值
METRIC_THRESHOLDS = {
    'good_r2': 0.7,
    'good_sharpe': 1.0,
    'good_accuracy': 0.6,
    'max_drawdown_limit': 0.3
}