# Day1
条件判断（if/elif/else）
```bash
if od600 < 0.1:
    print("低")
elif od600 <= 0.3:  # 如果上面的 if 没满足，就检查这个 elif
    print("中")
else:               # 如果上面都不满足，就执行这个
    print("高")
```
>if、elif、else 行末尾的冒号 : 千万不能漏掉。

冒号下面的代码，必须缩进 4 个空格。这就表示“这段代码属于上面的条件”。
程序是从上往下判断的。一旦某个条件满足了，执行完它下面的代码后，就会直接跳过后面所有的 elif 和 else。

>逻辑运算符：
and：必须两边都为真（如 od > 0.1 and od < 0.3）。
or：只要一边为真（如 od < 0.1 or od > 0.3）。
not：取反（如 not od < 0.1，等价于 od >= 0.1）。

# Day2
for循环和累加器
遍历列表
```bash
for value in my_list:
    # 只要在缩进里，就会对列表里的每一个元素执行一遍
    print(value) 
```

range()函数
当你想让循环跑固定次数，或者生成一串数字时用它。
range(5)：生成 0, 1, 2, 3, 4
（注意，不到 5，这是 Python 的**左闭右开**规则）。
range(1, 6)：生成 1, 2, 3, 4, 5。

累加器与计数器
```bash
total = 0           # 准备空盒子
for od in my_list:
    total = total + od  # 把当前od的值加到盒子里，再放回盒子
```

>Python f-string 格式化大全 (Format Specifiers)
基础语法结构： f"{变量名:格式控制符}"

1. 浮点数处理 (Float)
保留小数位数 f：四舍五入。
{3.14159:.2f} → 3.14 （保留2位）
{0.2:.3f} → 0.200 （不足的位会自动补0）
科学计数法 e：处理极小或极大的数值（比如统计检验的 p 值）。
{0.00001234:.2e} → 1.23e-04 （保留2位小数的科学计数法）

2. 百分比处理 (%)
自动转百分比 %：不需要手动乘 100，它会自动把数字乘以 100 并加上 % 号。
{0.456:.1%} → 45.6% （保留1位小数，常用于表示突变丰度 VAF）
{0.1234:.2%} → 12.34%

3. 整数处理 (Integer)
补零 0 和宽度 d：常用于生成对齐的样本编号（如 A01, A02）。
{5:03d} → 005 （3位数字，前面补0）
{12:02d} → 12 （2位数字，前面不够补0）
千位分隔符 ,：
{1234567:,} → 1,234,567 （常用于展示测序总 reads 数）

4. 字符串对齐与宽度
经常用于在终端打印漂亮的表格。
{变量:<10}：左对齐，占 10 个字符宽度。
{变量:>10}：右对齐，占 10 个字符宽度。
{变量:^10}：居中对齐，占 10 个字符宽度。
代码示例： print(f"基因名: {'EGFR':<10} VAF: {0.45:>6.2%}")

5. 组合使用 (宽度 + 小数 + 类型)
语法顺序是：[填充/对齐][宽度][.精度][类型]
{3.14159:>8.2f} → 3.14 （右对齐占8位，保留2位小数）

# Day3
在生信分析里，for 循环用来遍历已知长度的列表或文件（比如遍历几万个基因）。而 while 循环的核心是**条件满足就一直做，直到条件不满足才停**。它特别适合用来等待用户的输入，或者处理那种“不知道要跑多少次才能达到目的”的算法。

while的基本结构
```bash
count = 1
while count <= 5:
    print(count)
    count = count + 1  # 必须有这行，否则 count 永远是 1，陷入死循环！
```
死循环：如果 while 后面的条件永远为 True，程序就会卡死。所以在循环体内部，必须要有代码能改变条件（比如上面的 count = count + 1）

>break:彻底打破，只要执行到 break，不管条件满不满足，立刻强行跳出整个循环。
>continue:跳过本次，执行到 continue，立刻终止当前这一轮剩下的代码，直接跳回 while 顶部开始下一轮。

在生信工具开发中，经常用 while True: 配合 break，表示“如果没有触发退出条件，就一直运行”。

>常用的简写语法总结如下：
>简写语法	完整写法	作用
x += 1	x = x + 1	累加（自增1）
x -= 1	x = x - 1	累减（自减1）
x *= 2	x = x * 2	乘以2
x /= 2	x = x / 2	除以2（结果变成浮点数）
x //= 2	x = x // 2	整除2（舍去小数部分）
x %= 2	x = x % 2	取余数（常用于判断奇偶数）
x **= 2	x = x ** 2	求平方

字符串.lower()字符串所有字母小写
字符串.upper()字符串所有字母大写
字符串.strip()字符串去掉首尾空格

# Day4
```bash
def 函数名（参数1，参数2）:
    #函数体（缩进）
    结果 = 参数1 + 参数2
    return 结果
```
def:英文define的缩写，告诉python要开始造工具了
参数：这个工具需要的原材料
return:工具加工完的成品，把结果返回给调用者

print()：是把结果给人看的，打印完就没了。
return：是把结果给代码用的。返回之后，你可以把它赋值给变量，或者进行下一步计算。如果只 print 不 return，函数默认返回 None（空值）。

局部变量（作用域）
函数内部定义的变量（比如上面的 结果），只在函数内部活着。一旦函数运行结束，这个变量就销毁了。这就像实验室里的临时试管，出了实验室就找不到了。

>疑问：定义函数的时候，怎么确定参数是数字还是数组
```bash
def calculate_mean(data_list: list) -> float:
    return sum(data_list) / len(data_list)

def calculate_corrected_od(raw_od: float, factor: float) -> float:
    return raw_od * factor
```
data_list: list 明确告诉看代码的人（和 VS Code）：这里必须传一个列表（数组）。
raw_od: float 明确表示这里要传一个小数或整数。
-> float 表示这个函数一定会吐出一个浮点数。

```bash
def calculate_mean(data_list):
    if not isinstance(data_list, list):
      raise TypeError(f"参数必须是列表，你传入的是: {type(data_list)}")

    if len(data_list) == 0:
        return 0.0
        
    return sum(data_list) / len(data_list)
```
isinstance(变量, 类型) 是 Python 的内置函数，用来判断“这个变量是不是某种类型”，返回值是布尔值
前面的not是反转布尔值

raise 用于主动抛出（触发）一个异常，强制中断程序的运行，并向控制台输出错误信息。
基本语法：raise 异常类型("自定义的错误提示信息")
常见异常类型：
ValueError (值错误)、TypeError (类型错误)、IndexError (索引越界)、KeyError (键错误)、ZeroDivisionError (除零错误)、FileNotFoundError (文件未找到)、ModuleNotFoundError (模块未找到)、NameError (命名错误)、IndentationError (缩进错误)、SyntaxError (语法错误)

# Day5
with open(...) as f:
with 语法是 Python 的“上下文管理器”，它保证只要缩进结束，文件就会自动安全关闭，不用你手动写 f.close()。

newline='' 和 encoding='utf-8-sig'：这是处理 CSV 的固定防坑套件。newline='' 防止 Windows 系统自动多加空行；utf-8-sig 专门用来处理带中文或 Excel 导出时自带的隐藏字符（BOM）。

csv.DictReader读文件
它会把 CSV 的每一行变成一个字典（Dictionary）。第一行表头变成了字典的 Key，下面的数据变成了 Value。这样你就能通过 row['sample_id'] 来精准抓取数据，不用数第几列了。

csv.writer写文件
模式用 'w' (write)。
先写表头 writer.writerow(['sample_id', 'od600'])。
再把每一行数据用 writerow() 塞进去

用 csv.writer 写入（传列表）—— 推荐日常使用
```bash
with open('output.csv', mode='w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerow(['sample_id', 'od600'])  # 传一个列表
    writer.writerow(['A01', 0.18])           # 传一个列表
```
用 csv.DictWriter 写入（传字典）—— 适合数据本来就是字典的情况
```bash
with open('output.csv', mode='w', newline='', encoding='utf-8-sig') as f:
    # 必须先告诉 DictWriter 表头是什么（字段名）
    fieldnames = ['sample_id', 'od600']
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    
    writer.writeheader()  # 自动写入表头
    # 传一个字典进去，它会自动根据 fieldnames 去寻找对应的值
    writer.writerow({'sample_id': 'A01', 'od600': 0.18}) 
```

CSV：Comma-Separated Values（逗号分隔值）
它是一种纯文本格式。你可以用记事本打开它，里面没有任何粗体、颜色或表格线，只有用逗号（,）隔开的数据，以及用换行符隔开的行。

utf-8-sig：是编码，将文字翻译成0和1存进硬盘
UTF-8是国际通用的密码本，是一套编码规则
sig是signature的缩写，在编码前面加个前缀（BOM），意思是告诉 Windows 系统和 Excel：“我是 UTF-8 编码，请用正确的方式读我，别乱码！”
如果不加 -sig，用 Excel 打开带中文字符的 UTF-8 CSV 时，往往会变成乱码（问号或方块）。

newline是换行符
在计算机世界里，Windows 系统和 Linux 系统的“换行”指令是不一样的（Windows 是 \r\n，Linux 是 \n）。
当你用 csv.writer 写入数据时，它默认会在每行末尾写一个 \r\n。
但 Windows 系统在保存文本时，又会自动把 \n 转换成 \r\n。
这样一来，就变成了双重换行（写一行 -> 多出一个空行 -> 再写一行）。也就是\r\r\n,文本编辑器（比如 Excel 或 VS Code）读到 \r 觉得是换行，读到 \r\n 又觉得是换行，于是空行就出现了。
加上 newline=''，就是告诉 Python：“原封不动地接收 csv 模块写的东西，不要自作主张在 Windows 下帮我额外加换行符。”

字典（Dictionary）是 Python 中的一种数据结构。它用大括号 {} 表示。它里面存储的是“键值对（Key-Value Pair）”，也就是 {键: 值, 键: 值}。
比如gene_info = {"gene": "EGFR", "vaf": 0.45, "mutation": "L858R"}
想提取突变名，直接写 gene_info["mutation"]，结果就是 "L858R"。

CSV的DictReader用字典的原因：
如果用普通的列表，你读取一行数据是 ['C_0_R1', 'Control', '0', '1', '0.08']。你每次提取 OD600，都要数一数它是第几个（索引 4），即 row[4]。
用 DictReader，它会自动把 CSV 的第一行表头当作字典的 Key。你只需要写 row['od600']，代码不仅可读性极强，而且哪怕以后表格调换了列的顺序，你的代码也完全不用改！

>遇到的问题：不明白读取和保存的文件会在哪里
VS Code 的终端，默认会以你“打开的文件夹”作为它的“工作目录，比如现在是D:\Bioinformatics\projects\week2_python_basis>
你在 VS Code 里点的是“文件 -> 打开文件夹 -> week2_python_basis”。所以 VS Code 启动终端时，它的起点自然就定在了这个根目录。
这其实是一件极其方便的事，因为它让你的代码更加可移植。如果你写死了绝对路径（D:\...），那你的代码发给同事，他们电脑上没有 D 盘，代码直接报错。用相对路径，就不存在这个问题。

相对路径：从现在的位置怎么走到目的地”。它不写盘符，不写前面那一大串，只写相对于当前目录的位置。

./表示当前目录
比如 ./data/week2.csv 和 data/week2.csv 是一模一样的。（通常省略不写）。
../上一级目录（退一步）
假设你现在在 scripts 文件夹里写代码，你要找 data 里的文件。因为 scripts 和 data 是平级的兄弟文件夹。你就要先“退出来”（../），再进 data。
代码就是：../data/week2_growth_curve_practice_data.csv。

>注意事项：从字典里读出来是字符串，需要用float转化成小数
utf-8-sig需要加引号
writerow是函数，后面是圆括号
边读边写文件时，循环读取时整行row，所以已知OD600，用row['sample_id']就可以提取出id来

踩坑记录：
坑 1：把方法当成了列表
- **错误代码**：`writer.writerow['sample_id', 'od600']`
- **报错信息**：`TypeError: 'builtin_function_or_method' object is not subscriptable`
- **原因**：`writerow` 是一个函数（方法），调用它必须用圆括号 `()`。用中括号 `[]` 会被 Python 误以为是切片操作。
- **解决**：外层用圆括号，内层用列表，即 `writer.writerow([...])`。

坑 2：遍历了错误的文件对象
- **错误代码**：`for row in f_in:`
- **报错信息**：`TypeError: string indices must be integers`
- **原因**：`f_in` 是文件对象，直接遍历它拿到的是纯字符串。而我们需要的是字典格式，才能用 `row['od600']` 取值。
- **解决**：遍历被 `csv.DictReader` 包装后的对象，即 `for row in reader:`。

坑 3：字符串与数字直接比较大小
- **错误代码**：`if row['od600'] > 0.2:`
- **报错信息**：`TypeError: '>' not supported between instances of 'str' and 'float'`
- **原因**：从 CSV 读出来的数据，无论长得多像数字，在 Python 眼里全是字符串（str）。
- **解决**：必须用 `float()` 强制转换，即 `if float(row['od600']) > 0.2:`。

坑 4：缩进错误导致文件提前关闭
- **错误代码**：`for row in reader:` 没有缩进在 `with open(..., 'w') as f_out:` 内部。
- **报错信息**：`ValueError: I/O operation on closed file.`
- **原因**：Python 靠缩进判断代码块。循环跑到了 `with` 外面，导致每次循环时，目标文件已经被自动关闭了，无法写入。
- **解决**：确保写入数据的循环和写入器的定义，都严格缩进在写文件的 `with` 代码块内部。

# Day6
把散落的数据聚合在一起:生信里最经典的解法是：用“字典”做“桶”。

拼接组装：f"{condition}_{time_h}"
这是 Python 的 f-string。在 f-string 中，大括号 {} 外面的普通字符（比如这里的下划线 _）会被原样保留，大括号里的变量会被替换成实际的值。

❗在 Python 中，如果你想同时拿到字典的键（Key）和值（Value），必须调用 .items() 方法。
如果你只写 for x in data_buckets:，你只能拿到键（"Control_0"）。

用了 .items()，它就会每次吐出两个东西：键和值。所以前面要写两个变量来接：for group_key, od_list in ...。

给字典排序：
1、直接对键排序
假设你的字典长这样：
data_buckets = {'Control_4': [...], 'Treatment_0': [...], 'Control_0': [...]}

1. 基础排序：直接对键（Key）排序
如果你直接写 sorted(data_buckets)，Python 会按照字母表顺序（ASCII 码）给所有的“键”排序。
因为你的键是 "Control_0" 这种字符串，字母 C 在 T 前面，数字 0 在 4 前面，所以直接排序刚好是：
['Control_0', 'Control_2', 'Control_4', 'Control_6', 'Treatment_0', ...]
```bash
for group_key, od_list in sorted(data_buckets.items()):
    # ...
```
2、按自定义规则排序
 字符串排序有个致命弱点。如果时间点有 10 小时，字符串 "Control_10" 会排在 "Control_2" 前面（因为字符 1 小于 2）。

为了解决这个问题，sorted() 提供了一个超级强大的参数：key。
key 接收一个函数，告诉 Python：“不要按默认的字符串排，按我给你的逻辑排”。

比如，我们要先按“实验条件”排，再按“时间（整数）”排：
```bash
# 这个 lambda 函数的意思是：把键拆开，先比第0个元素（条件），再比第1个元素（转成整数的时间）
for group_key, od_list in sorted(
    data_buckets.items(), 
    key=lambda item: (item[0].split('_')[0], int(item[0].split('_')[1]))
):
    # ...
```
踩坑记录：
缩进导致的“数据丢失”
错误现象
在按条件和时间点分组计算平均 OD600 时，生成的 `growth_summary.csv` 中，所有平均值都等于该组第一个重复（R1）的原始值（例如 Control 4h 的平均值是 0.25，而不是正确的 0.26）。

错误代码还原
```python
# 如果组别不存在，就初始化一个空列表
if group_key not in data_buckets:
    data_buckets[group_key] = []
    
    # 将当前od值塞进对应的桶里（ 缩进错误！）
    data_buckets[group_key].append(od) 