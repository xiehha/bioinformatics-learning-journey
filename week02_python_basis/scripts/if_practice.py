test_od_values = [0.05,0.1,0.2,0.3,0.35]

for od in test_od_values:
    print(f'正在测试OD600={od}……',end='') # end=''表示不换行
    if od < 0.1:
        print('等级：低')
    elif od <= 0.3:
        print('等级：中')
    else:
        print('等级：高')

OD = 0.49
if OD < 0.1:
        print('等级：低')
elif OD <= 0.3:
        print('等级：中')
else:
        print('等级：高')