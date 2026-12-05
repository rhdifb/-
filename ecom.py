import random

class 顾客:
    def __init__(self,心理价位,余额,工资):
        self.心理价位 = 心理价位
        self.余额 = 余额
        self.工资 = 工资
    def 购买(self,商品价格):
        if (商品价格 <= self.心理价位 or 商品价格 <= self.心理价位*1.5) and 商品价格 <= self.余额:
            self.余额 -= 商品价格
            return 1
        else:
            return 0
    def 领工资(self):
        self.余额 += self.工资

class 商家:
    def __init__(self,弹性力度,商品价格,成本,有竞争对手=False):
        self.弹性力度 = 弹性力度
        self.商品价格 = 商品价格
        self.成本 = 成本
        self.有竞争对手 = 有竞争对手
    def 计算价格(self, 今日价格, 今日购买量, 昨天购买量):
        if self.有竞争对手:
            最低底线 = self.成本 * 0.9
            if 昨天购买量 > 今日购买量:
                今日价格 = round(今日价格*(1-self.弹性力度*1.1), 2)
            elif 昨天购买量 < 今日购买量:
                今日价格 = round(今日价格*(1+self.弹性力度*0.9), 2)
            else:
                今日价格 = 今日价格
        else:
            最低底线 = self.成本 * 1.1
            if 昨天购买量 > 今日购买量:
                今日价格=round(今日价格*(1-self.弹性力度), 2)
            elif 昨天购买量 < 今日购买量:
                今日价格 = round(今日价格*(1+self.弹性力度), 2)
            else:
                今日价格 = 今日价格
        
        if 今日价格 < 最低底线:
            今日价格 = 最低底线
        return 今日价格