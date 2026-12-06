# Week 03: Pandas 数据处理与分组统计

## 项目简介
本项目是生信学习计划的第三周作业。使用 Pandas 库对细菌生长曲线数据 (OD600) 进行数据清洗、条件筛选、缺失值处理及分组聚合统计。

## 目录结构
- `data/`: 存放原始数据 `week03_pandas_growth_curve_data.csv`。
- `scripts/`: 存放 Python 脚本。
  - `pandas_basics.py`: Pandas 基础操作与 DataFrame 认识。
  - `pandas_read_check.py`: 读取 CSV 并检查数据概况。
  - `pandas_filter.py`: 条件筛选与切片。
  - `pandas_missing_data.py`: 缺失值处理与判断。
  - `pandas_calc_sort.py`: 新增列、排序与基础统计。
  - `pandas_groupby.py`: 分组聚合逻辑练习。
  - `pandas_pipeline.py`: **核心流程**，包含完整的数据读取、清理、统计与导出。
- `results/`: 存放生成的汇总表 `growth_summary_final.csv`。

## 核心分析步骤
1. 读取包含 30 个样本的生长曲线原始数据。
2. 发现 `T08_R2` 样本的 OD600 存在缺失 (`NaN`)。
3. 采用 `dropna(subset=['od600'])` 剔除该异常行，保留 29 个有效样本。
4. 按 `condition`（Control/Treatment）和 `time_h`（0-8小时）分组。
5. 计算各组的平均 OD600、标准差及有效样本数。

## 复现方式
确保已安装 `pandas`，在项目根目录下运行：
`python scripts/pandas_pipeline.py`