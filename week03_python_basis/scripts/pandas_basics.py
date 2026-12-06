import pandas as pd
print('---1.创建 DataFrame---')
# 用字典来手动创建一张小表格
# 字典的键（Key）变成了表格的列名，字典的值（Value）变成了表格里的数据（列表）
data = {
    'sample_id':['A01', 'A02', 'A03'],
    'condition':['Control', 'Control', 'Treatment'],
    'od600':[0.18, 0.21, 0.35]
}
# 把字典转换成 DataFrame 对象
df = pd.DataFrame(data)

print('---2.查看整个DataFrame---')
print(df)

print('\n---3.查看前两行（head）---')
print(df.head(2))

print('\n---4.查看后两行（tail）---')
print(df.tail(2))

print('\n---5.查看表格形状---')
print(f'表格的行数和列数：{df.shape}')

print('\n---6.查看所有的列名---')
print(f'列名是:{df.columns}')
