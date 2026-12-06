# Day1
Pandas 是 Python 的一个第三方库，专门用来处理表格型数据。
Series：一维数据（相当于表格里的一列）。
DataFrame：二维数据（相当于一张完整的 Excel 表格，有行和列）。这是 Pandas 中最核心的概念。
import pandas as pd
按照行业惯例，导入 Pandas 时都会简写成 pd，这样每次调用时就不用写全拼了。

查看当前 Python 路径：python -c "import sys; print(sys.executable)"
查看 Conda 环境：conda info --envs
查看 VS Code 选择的 Python
按键盘 Ctrl + Shift + P。
输入 Python: Select Interpreter。

# Day2
回顾CSV
1. CSV 的本质是什么？
纯文本：它没有单元格格式、没有颜色、没有合并居中，只有逗号分隔的值和换行符。

桥梁：它是连接 Excel（给肉眼看）和 Python/R（给机器算）最通用的桥梁。

编码：Excel 默认存为 GBK，导致中文乱码。必须用 utf-8-sig 保存和读取。
换行符：Windows 系统瞎捣乱，加 newline='' 防止多出空行。
数据类型：读进来全是字符串（str），做数学运算前必须用 float() 或 int() 转换。

2. 处理 CSV 的两次技术迭代
第一代：原生 csv 模块（第二周学的）
适用于：逐行流式处理，或者文件大到（比如几十GB）内存根本装不下。
```bash
import csv

with open('data.csv', mode='r', newline='', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    for row in reader:                      # 必须写循环
        od = float(row['od600'])            # 必须手动转类型
        if od > 0.2:                        # 必须自己写条件判断
            print(row['sample_id'])
```
第二代：Pandas（第三周正在学的）
适用于：绝大多数实验数据表、基因表达矩阵。一次性读入内存，速度快如闪电，自带极强数学计算能力。
```bash
import pandas as pd

df = pd.read_csv('data.csv')                # 一行直接变表格
# 自动把 od600 识别为 float64，把空值识别为 NaN
# 想做筛选或计算，直接调用 Pandas 的内置函数
```
3. Pandas 究竟做了什么？
敲下 pd.read_csv(file_path) 时，Pandas 在底层处理了文件打开、关闭（不会发生内存泄漏）、用第一行作为表头（列名）、进行了数据类型推断（Type Inference）：看到 0.08 自动存为浮点数（float64）；看到 0 自动存为整数（int64）；看到空着的地方自动存为 NaN；看到文字存为 object（字符串）、把数据按行和列对齐，分配了索引（0 到 29）。

疑问：为什么最后的dtpye和shape不加（）
在 Python（以及 Pandas 这种面向对象的库）中，加不加括号，取决于它究竟是“属性（Attribute）”还是“方法（Method）”。
1. 不加括号的：属性（Attribute）
属性代表这个对象“拥有什么”，它就是一个静态的值、一个结果。你直接叫它的名字，它就把数据递给你。
df.shape：它返回的是一个元组 (30, 5)。它代表“表格的形状”这个特征。
df.columns：它返回的是列名列表。
df.dtypes：它返回的是每一列的数据类型。
2. 加括号的：方法（Method）
方法代表这个对象“能做什么动作”。它本质上是函数，加了括号代表“执行这个动作”。括号里还可以传参数。
df.head()：执行“查看前几行”的动作。括号里可以填 (5) 或 (10) 来控制显示几行。
df.info()：执行“打印内存和数据类型信息”的动作。
df.describe()：执行“计算统计量”的动作。

# Day3
1. 选择列（Select Columns）
选择单列：用一重方括号。例如 df['od600']，返回的是一个 Series（一维数据）。
选择多列：用两重方括号（里面是一个列表）。例如 df[['sample_id', 'od600']]。

2. 条件筛选（Filter Rows）
Pandas 的灵魂操作叫布尔索引（Boolean Indexing）。
比如 df['condition'] == 'Treatment'，它会生成一列全是 True 和 False 的数据。
然后把这一列放进 df[...] 里，Pandas 就会把所有 True 的行留下来，False 的行扔掉。代码长这样：df[df['condition'] == 'Treatment']。

3. 多条件筛选
在 Pandas 里，不能用 and / or，必须用 &（与）和 |（或）。

坑点：每一个条件必须用括号括起来。例如：df[(df['condition'] == 'Treatment') & (df['time_h'] >= 4)]。

4. 黄金搭档：.loc 精确定位
语法：df.loc[行的条件, 列的名单]
它是我们在生信分析里最常用的切片工具，可以精准抠出你想要的特定行和特定列。

遇到缺失值的时候，算平均值，会直接跳过缺失值

df.isna()：判断哪里是缺失值，返回全是 True/False 的表。

df.isna().sum()：一键统计每一列有几个缺失值。

df.dropna()：把含有缺失值的整行直接删掉。

df.fillna(值)：把缺失值填补成指定的数值。

duplicated() 的用法
作用：检查 DataFrame 中是否有完全一样的行，返回一个全是 True 或 False 的 Series（True 表示该行是重复的）。
三大核心参数（keep）：
keep='first'（默认）：如果有重复，保留第一条，把后面的标记为 True（重复）。
keep='last'：保留最后一条，把前面的标记为 True。
keep=False：只要有重复，全部标记为 True（最严格，适合找出所有重复项）。
比如df.duplicated(keep=False)，出现了两次，两行都会变成 True，配合布尔索引直接查看重复的行，print(df[df.duplicated(keep=False)])

```bash
# 删除重复行（默认保留第一条）
df_clean = df.drop_duplicates()
print(df_clean)
```

# Day4
.map() 是 Pandas 中 Series（一列数据） 自带的一个极其强大的方法。它的核心作用是：根据你提供的规则（字典或函数），把这一列里的每一个元素“翻译”成另一个东西。
```bash
df['quality_status'] = df['od600'].isna().map({True: '缺失', False: '正常'})
```
你传给 .map 一个字典。.map 会拿着这个字典，去上面那列 True/False 里逐个“查表”：

踩坑：
```bash
print(f'最大 OD600: {df['od600'].max()}')
```
报错：f-string 引号嵌套冲突。外层你用了单引号 '，大括号 {} 里面的字典取值 ['od600'] 你又用了单引号。Python 解析器在读取时会“晕头转向”，不知道哪个单引号才是字符串的结尾。
```bash
print(f"最大 OD600: {df['od600'].max()}")
```
