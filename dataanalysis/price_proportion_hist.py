import pandas as pd
from dataanalysis.visualization_charts import hist_chart

data=pd.read_excel("purification_data.xlsx",sheet_name="computer_data")
x_axis=["0-5000","5000-10000","10000-15000","15000-20000","20000-25000",
        "25000-30000","30000-35000","35000-40000","40000-45000","45000-50000",
        "50000-55000","55000-60000"]
# 定义不同价格区间的计数变量
(price5000,price10000,price15000,price20000,price25000,
 price30000,price35000,price40000,price45000,price50000,
 price55000,price60000)=0,0,0,0,0,0,0,0,0,0,0,0
data_price=data["shop_price"]
for price in data_price:
    if (price>=0) & (price<5000):
        price5000+=1
    elif (price>5000) & (price<10000):
        price10000+=1
    elif (price>10000) & (price<15000):
        price15000+=1
    elif (price>15000) & (price<20000):
        price20000+=1
    elif (price>20000) & (price<25000):
        price25000+=1
    elif (price>25000) & (price<30000):
        price30000+=1
    elif (price>30000) & (price<45000):
        price45000+=1
    elif (price>45000) & (price<50000):
        price50000+=1
    elif (price>50000) & (price<60000):
        price60000+=1
computer_counts=[price5000,price10000,price15000,price20000,price25000,
                 price30000,price35000,price40000,price45000,price50000,
                 price55000,price60000]
print({"x_axis":x_axis,"computer_counts":computer_counts})
hist_chart(x_axis,"频数",computer_counts,"笔记本电脑价格区间分布","统计不同价格区间下笔记本电脑的数量","./charts/price_proportion_hist.html")