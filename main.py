import ecom
import random

顾客列表=[]
今日价格 = float(input("请输入今日价格："))
print(f"今日价格：{今日价格}")
yzrs = int(input("请输入昨日购买量："))
gks = int(input("请输入顾客数量:"))
mnts=int(input("请输入模拟天数:"))
days = 0

for i in range(gks):
    人 = ecom.顾客(心理价位=random.uniform(2, 5), 余额=random.uniform(30, 100),工资=random.uniform(30, 100))
    顾客列表.append(人)

for i in range(mnts):
    if days == 30:
        for j in range(gks):
            顾客列表[j].领工资()
        days = 0
    zrs = 0
    for j in range(gks):
        zrs += 顾客列表[j].购买(商品价格=今日价格)
    今日价格= ecom.prc(今日价格,今日购买量=zrs,昨天购买量=yzrs)
    print(f"第{i+1}天,",f"今日价格：{今日价格}",f"今日购买量：{zrs}")
    yzrs = zrs
    days += 1