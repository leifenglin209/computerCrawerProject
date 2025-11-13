import pandas as  pd
from dataanalysis.visualization_charts import map_chart

data=pd.read_excel("purification_data.xlsx",sheet_name="computer_data")
data_location=data["shop_location"].value_counts()

provinces_list=[list(i) for i in zip(data_location.index.tolist(),data_location.values.tolist())]
for province in provinces_list:
    if province[0] in ("重庆","北京","天津","上海"):
        province[0]+='市'
    elif province[0] in ("香港","澳门"):
        province[0]+="特别行政区"
    elif province[0] in ("日本","美国"):
        province=province
    elif province[0]=="新疆":
        province[0]+="维吾尔自治区"
    elif province[0]=="宁夏":
        province[0]+="回族自治区"
    elif province[0]=="广西":
        province[0]+="壮族自治区"
    elif province[0] in ("西藏","内蒙古"):
        province[0]+="自治区"
    else:
        province[0]+="省"
    # if province[0] in ("新疆维吾尔自治区","西藏自治区","宁夏回族自治区","广西壮族自治区","内蒙古自治区")
print(provinces_list)
map_chart("店铺数量","店铺地理分布","分析不同地区的店铺数量",provinces_list,"china","./charts/location_proportion_map.html")