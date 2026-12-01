# Week 02: Python Control Flow & File I/O

## 📖 项目简介
这是我在生物信息学实践计划中的第二周项目。本周的核心目标是掌握 Python 的控制流（条件判断、循环）以及文件读写，并将其应用于实验数据的分组与汇总分析。

## 📁 文件夹结构
- `data/`: 存放原始生长曲线数据 (CSV)。
- `results/`: 存放脚本生成的筛选结果和汇总报告。
- `scripts/`: 存放本周所有的 Python 脚本。
- `notes.md`: 包含了本周遇到的核心坑点与排查记录。

## 💻 核心脚本说明
- `if_practice.py`: 基于阈值判断 OD600 等级。
- `functions.py`: 封装了计算平均值和稀释倍数的函数。
- `read_write_csv.py`: 筛选 OD600 > 0.2 的样本并导出。
- `summarize_growth_data.py`: **核心脚本**。读取原始数据，按实验条件和时间点分组，计算平均 OD600，并输出 `growth_summary.csv`。

## 🚀 运行环境
- 依赖库: Python 标准库 (`csv`)
- 环境: conda `bioenv`