# 答辩导向改造清单（按周拆解，基于 Python 3.7 / pytorch_gpu）

> 目标：在你现有 `pytorch_gpu`（Python 3.7）环境下，快速形成“可跑、可比、可解释、可答辩”的技术闭环。

---

## 总体交付物（答辩前必须具备）

1. **三层实验结果表**：
   - Baseline（等权 / 动量TopK / Markowitz）
   - 深度时序模型（MultiStockLSTM）
   - 关系增强模型（DynamicGNN / 对比学习嵌入 + 优化）
2. **统一指标报告**：年化收益、年化波动、Sharpe、最大回撤、换手率。
3. **核心图表 6 张**（最终答辩用）：
   - 组合净值对比图
   - 回撤曲线图
   - 滚动Sharpe图
   - 权重热力图
   - 预测值 vs 真实收益散点图
   - 消融实验柱状图（去掉图关系 / 去掉嵌入 / 去掉技术指标）

---

## 第1周：环境与可复现基线

**改动文件**
- `env_doctor.py`
- `docs/pytorch_gpu_setup.md`
- `experiments/defense_backtest.py`

**任务**
- 在 `pytorch_gpu` 环境跑通依赖检测与主程序基础导入。
- 跑 `experiments/defense_backtest.py` 生成 baseline 指标与 4 张基础图。

**实验**
- 使用 `stock_returns.csv`，资产数先限制到 120（便于快速迭代）。
- 比较 `equal_weight` / `momentum_topk` / `markowitz`。

**验收标准**
- 产出目录：`results/defense/<timestamp>/`。
- 生成 `metrics_summary.csv` + 4 张图。

---

## 第2周：数据质量与因子可靠性

**改动文件**
- `core/data_pipeline.py`
- `core/feature_engineer.py`
- `utils/technical_indicators.py`

**任务**
- 去除随机填充逻辑（缺失关键列时剔除并记录）。
- 技术指标扩展为“短中长窗口”并统一缺失值处理策略。
- 固化特征产出：`data/processed/features_v2.csv`。

**实验**
- 对比“原始特征 vs 扩展特征”对 baseline + LSTM 的影响。

**验收标准**
- 特征维度、缺失率、稳定性统计表（可做附录表1）。

---

## 第3周：时序模型增强（主线模型）

**改动文件**
- `models/multi_stock_predictor.py`
- `core/model_trainer.py`
- `config/config.yaml`

**任务**
- 移除样本硬截断（当前 `min(100)`），改为全样本窗口训练。
- 增加 early stopping、学习率调度、固定随机种子。
- 输出预测误差分解：MSE/MAE/RankIC。

**实验**
- 序列长度 {20, 40, 60}。
- 隐层维度 {32, 64, 128}。

**验收标准**
- 至少 1 组参数在验证集优于 baseline（Sharpe 或回撤至少一项显著提升）。

---

## 第4周：图关系建模强化（创新点）

**改动文件**
- `core/correlation_analyzer.py`
- `models/dynamic_gnn.py`
- `core/portfolio_optimizer.py`

**任务**
- 构建动态相关图（滚动窗口 + 阈值稀疏化）。
- 对比：静态相关图 / 动态相关图 / 无图关系。
- 将图嵌入引入协方差调整或收益打分。

**实验**
- 阈值 {0.2, 0.3, 0.4}。
- 图窗口 {20, 60, 120}。

**验收标准**
- 完成“图关系有效性”消融实验（答辩关键）。

---

## 第5周：组合层与交易约束（工程含金量）

**改动文件**
- `core/portfolio_optimizer.py`
- `utils/evaluator.py`
- `core/stock_selector.py`

**任务**
- 加入换手惩罚、权重平滑、单票上限、行业暴露约束（若行业数据可得）。
- 在评估中加入交易成本与滑点模拟。

**实验**
- 成本参数 {0, 10bp, 20bp}。
- 比较“有/无成本”策略稳定性。

**验收标准**
- 成本敏感性分析图（答辩常问）。

---

## 第6周：统一回测框架与显著性检验

**改动文件**
- `main.py`
- `utils/evaluator.py`
- `experiments/defense_backtest.py`

**任务**
- 统一 walk-forward 回测流程（训练窗/验证窗/测试窗）。
- 引入 bootstrap 置信区间或分段统计显著性检验。

**实验**
- 多阶段市场切片（震荡/下跌/上涨）表现对比。

**验收标准**
- 一张总表 + 一张区间表现热力图。

---

## 第7周：可视化与论文图表定稿

**改动文件**
- `utils/visualization.py`
- `docs/` 下图表说明文档

**任务**
- 全部图统一风格（配色、标题、注释、轴标签）。
- 每张图附“结论一句话”。

**最终图表应该长什么样**
1. **组合净值对比图**：3~5条线，同一时间轴，图例清晰；最优策略明显领先。
2. **回撤曲线图**：纵轴为负值区间，最优策略谷底更浅、恢复更快。
3. **滚动Sharpe图**：窗口60或120，最优策略长期位于零轴上方。
4. **权重热力图**：横轴时间、纵轴资产，颜色连续，能看出调仓规律。
5. **预测散点图**：横轴真实、纵轴预测，点云围绕45度线。
6. **消融柱状图**：Full Model 最高；去图关系/去嵌入/去技术指标逐级下降。

---

## 第8周：答辩排练包

**改动文件**
- `README.md`
- `docs/答辩讲稿提纲.md`（新增）
- `results/final_tables/`（整理输出）

**任务**
- 准备“3分钟技术路线 + 3分钟实验结论 + 2分钟问题应答”。
- 整理“可复现实验命令清单”。

**验收标准**
- 一键命令可复现主要表图。
- 答辩PPT中每张图都有明确结论句。

---

## 你现在就能运行的命令（Python 3.7）

```bash
conda activate pytorch_gpu
python env_doctor.py
python experiments/defense_backtest.py --max-assets 120
```

如果你时间非常紧：先完成 **第1周 + 第3周 + 第4周**，就足够形成一条“有创新点”的答辩主线。
