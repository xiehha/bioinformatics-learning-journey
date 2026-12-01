print('---练习A：计算1到100的和---')
num = 1
total_sum = 0

while num <= 100:
 total_sum = total_sum + num
 num += 1
print(f'1到100的总和是：{total_sum}')

print('---练习B：计算1到100的偶数和---')
num = 2
even_sum = 0

while num <= 100:
 even_sum = even_sum + num
 num += 2

print(f'1到100的偶数和是：{even_sum}')

print('---练习C：录入OD600数据---')
od_list = []

while True: #开始无限循环
  user_input = input('请输入OD600读数（输入负数退出)')

  #转换类型
  od_value = float(user_input)

  if od_value < 0:
   print('检测到负数，退出录入')
   break

  od_list.append(od_value)
  print(f'已录入：{od_value},当前共录入{len(od_list)}个数据')

print(f'\n最终录入的数据为：{od_list}')
if len(od_list) > 0:
 print(f'平均OD600为：{sum(od_list) / len(od_list):.3f}')

print('---验收任务---')
gene_name = []

while True:
 user_input = input('请输入基因名称（输入quit退出)')
 if user_input.lower() == 'quit':
  print('检测到quit,退出录入')
  break
 gene_name.append(user_input)

print(f'用户一共输入了：{len(gene_name)}个基因名称，分别是：{gene_name}')