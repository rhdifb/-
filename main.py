import ecom
import random

顾客列表=[]
商家列表=[]
今日价格=[]
今日价格.append(float(input("请输入今日价格：")))
print(f"今日价格：{今日价格}")
yzrs = []
yzrs.append(int(input("请输入昨日购买量：")))
gks = int(input("请输入顾客数量:"))
mnts=int(input("请输入模拟天数:"))
sjs = int(input("请输入商家数量:"))
days = 0

for i in range(gks):
    人 = ecom.顾客(心理价位=random.uniform(2, 5), 余额=random.uniform(30, 100),工资=random.uniform(30, 100))
    顾客列表.append(人)
if(sjs==1):
    商家 = ecom.商家(弹性力度=random.uniform(0.1, 0.3), 商品价格=今日价格, 成本=random.uniform(1, 2), 有竞争对手=False)
    商家列表.append(商家)
elif(sjs>1):
    for i in range(sjs):
        商家 = ecom.商家(弹性力度=random.uniform(0.1, 0.3), 商品价格=今日价格, 成本=random.uniform(1, 2), 有竞争对手=True)
        商家列表.append(商家)
else:
    print("商家的数量小于1,模拟会很神奇哦!")

for i in range(mnts):
    if days == 30:
        for j in range(gks):
            顾客列表[j].领工资()
        days = 0    
        print("工资已发放")
    for 商家 in 商家列表:
        zrs = 0
        for k in range(gks):
            zrs += 顾客列表[k].购买(商品价格=今日价格)
        yzrs.append(zrs)
        今日价格.append(商家.计算价格(今日价格[-1], zrs, yzrs[-1]))
    print(f"第{i+1}天,",f"今日价格：{今日价格[-1]}",f"今日购买量：{zrs}")

    days += 1