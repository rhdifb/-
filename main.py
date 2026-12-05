import ecom
import random

顾客列表=[]
今日价格 = float(input("请输入今日价格：(建议1~5)"))
yzrs = (int(input("请输入昨日购买量：")))
gks = int(input("请输入顾客数量:"))
mnts = int(input("请输入模拟天数:"))

for i in range(gks):
    顾客列表.append(ecom.顾客(心理价位=random.randint(2, 5),余额=random.randint(10, 100),工资=random.randint(10, 100)))

for i in range(mnts):
    zrs = 0
    if (i+1) % 30 == 0:
        for j in range(gks):
            顾客列表[j].领工资()  
        print("工资已发放")
        
    for j in range(gks):
            zrs += 顾客列表[j].购买(商品价格=今日价格)
    今日价格 = ecom.prc(今日价格, zrs, yzrs)
    yzrs = zrs
    print(f"第{i+1}天,",f"今日价格：{今日价格}",f"今日购买量：{zrs}")
input("\n模拟结束，请按回车键退出...")
