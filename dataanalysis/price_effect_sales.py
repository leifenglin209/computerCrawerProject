import pandas as pd
from dataanalysis.visualization_charts import bar_ps_chart
'''
分析价格对销量的影响
分析不同价格区间频数最高的三个价格区间的销量变化（使用柱形图）
由price_proportion_hist.html分析可知，0-5000、5000-10000、10000-15000三个价格区间频数最高
'''
data=pd.read_excel("purification_data.xlsx",sheet_name="computer_data")

x_axis=["0-5000","5000-10000","10000-15000"]
price5000_1,price5000_2,price5000_3,price5000_4=0,0,0,0
price10000_1,price10000_2,price10000_3,price10000_4=0,0,0,0
price15000_1,price15000_2,price15000_3,price15000_4=0,0,0,0
data_price=data["shop_price"]
data_sales=data["shop_sales"]
for price,sales in zip(data_price,data_sales):
    if (price>=0) & (price<5000):
            if sales=="生意差[0-10)":
                price5000_1+=1
            elif sales=="生意一般[10-300)":
                price5000_2+=1
            elif sales=="生意好[300-1000)":
                price5000_3+=1
            else:
                price5000_4+=1
    elif (price>5000) & (price<10000):
            if sales == "生意差[0-10)":
                price10000_1 += 1
            elif sales == "生意一般[10-300)":
                price10000_2 += 1
            elif sales == "生意好[300-1000)":
                price10000_3 += 1
            else:
                price10000_4 += 1
    elif (price>10000) & (price<15000):
            if sales == "生意差[0-10)":
                price15000_1 += 1
            elif sales == "生意一般[10-300)":
                price15000_2 += 1
            elif sales == "生意好[300-1000)":
                price15000_3 += 1
            else:
                price15000_4 += 1
sales_1=[price5000_1,price10000_1,price15000_1]
sales_2=[price5000_2,price10000_2,price15000_2]
sales_3=[price5000_3,price10000_3,price15000_3]
sales_4=[price5000_4,price10000_4,price15000_4]
yaxis_str=["生意差[0-10)","生意一般[10-300)","生意好[300-1000)","生意火爆[1000-5000)"]
yaxis_list=[sales_1,sales_2,sales_3,sales_4]

bar_ps_chart(x_axis,yaxis_str,yaxis_list,"价格区间对销量的影响","频数最高的三个价格区间销量的对比","./charts/price_effect_sales.html")