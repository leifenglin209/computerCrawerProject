from pyecharts.charts import Pie, WordCloud, Bar,Map
from pyecharts import options as opts

#绘制饼图
'''
参数：
data_list:传入二维数组【类别，数量】, 
title：饼图标题, 
subtitle：设置饼图副标题，
chart_html：饼图保存位置（html文件）
'''
def pie_chart(data_list, title,subtitle ,chart_html):
    pie = (
        Pie()
        .add('', data_list)  # 传入一个二维数组【类别，数量】
        .set_global_opts(
            # 设置标题样式
            title_opts=opts.TitleOpts(
                title=title,
                subtitle=subtitle,
                pos_left="left",  # 设置标题居中显示
                pos_top="0%",
                subtitle_textstyle_opts=opts.TextStyleOpts(
                    font_size=14,
                ),
                item_gap=10 # 设置标题与副标题之间的间距
            ),
            legend_opts=opts.LegendOpts(
                is_show=True,
                pos_right="0%",
                pos_top="0%",
                orient="vertical"
            ),
            tooltip_opts=opts.TooltipOpts(
                is_show=True,
                formatter="{b}:{c}%",
            ),
            toolbox_opts=opts.ToolboxOpts(
                is_show=True,  # 显示工具箱配置
                feature={
                    "saveAsImage": {},  # 显示保存图片的指标
                    "restore": {},  # 显示还原图标
                    "dataView": {}  # 显示数据视图
                },
                pos_left="left",
                pos_bottom="bottom"
            )

        )
    )
    pie.render(chart_html)



#绘制柱形图
'''
参数：
x_label_list：x轴标签类别列表,
y_label_str：y轴标签商品名称列表,
y_label_num_list：对应x轴标签类别的数量二维列表,
title：图像标题,
subtitle：图像副标题,
chart_html：图像存储的位置及文件类型（html）
'''
def bar_chart(x_label_list,y_label_str,y_label_num_list,title,subtitle,chart_html):
    bar=(
        # 初始化配置
        Bar(
            init_opts=opts.InitOpts(
                width='800px',
                height='600px',
            )
        )
        .add_xaxis(x_label_list)
        # 橙色
        .add_yaxis(y_label_str[0],y_label_num_list[0])
        .set_global_opts(
            title_opts=opts.TitleOpts(
                title=title,
                subtitle=subtitle,
                pos_left="center",
                pos_top="0%",
                # 设置副标题样式
                subtitle_textstyle_opts=opts.TextStyleOpts(
                    font_size=14
                )
            ),
            legend_opts=opts.LegendOpts(
                is_show=True,
                pos_right="0%",
                pos_top="0%",
                orient="vertical"
            ),
            toolbox_opts=opts.ToolboxOpts(
                is_show=True,  # 显示工具箱配置
                feature={
                    "saveAsImage": {},  # 显示保存图片的指标
                    "restore": {},  # 显示还原图标
                    "dataView": {}  # 显示数据视图
                },
                pos_left="right",
                pos_bottom="bottom"
            ),
            # 设置x轴标签倾斜度为20度
            xaxis_opts=opts.AxisOpts(
                axislabel_opts=opts.LabelOpts(rotate=28)
            )
        )

    )
    bar.render(chart_html)

#绘制柱形图
'''
参数：
x_label_list：x轴标签类别列表,
y_label_str：y轴标签商品名称列表,
y_label_num_list：对应x轴标签类别的数量二维列表,
title：图像标题,
subtitle：图像副标题,
chart_html：图像存储的位置及文件类型（html）
'''
def bar_ps_chart(x_label_list,y_label_str,y_label_num_list,title,subtitle,chart_html):
    bar=(
        # 初始化配置
        Bar(
            init_opts=opts.InitOpts(
                width='800px',
                height='600px',
            )
        )
        .add_xaxis(x_label_list)
        # 橙色
        .add_yaxis(y_label_str[0],y_label_num_list[0],gap=0)
        .add_yaxis(y_label_str[1],y_label_num_list[1],gap=0)
        .add_yaxis(y_label_str[2],y_label_num_list[2],gap=0)
        .add_yaxis(y_label_str[3],y_label_num_list[3],gap=0)
        .set_global_opts(
            title_opts=opts.TitleOpts(
                title=title,
                subtitle=subtitle,
                pos_left="center",
                pos_top="0%",
                # 设置副标题样式
                subtitle_textstyle_opts=opts.TextStyleOpts(
                    font_size=14
                )
            ),
            legend_opts=opts.LegendOpts(
                is_show=True,
                pos_right="0%",
                pos_top="0%",
                orient="vertical"
            ),
            toolbox_opts=opts.ToolboxOpts(
                is_show=True,  # 显示工具箱配置
                feature={
                    "saveAsImage": {},  # 显示保存图片的指标
                    "restore": {},  # 显示还原图标
                    "dataView": {}  # 显示数据视图
                },
                pos_left="right",
                pos_bottom="bottom"
            ),
            # 设置x轴标签倾斜度为20度
            xaxis_opts=opts.AxisOpts(
                axislabel_opts=opts.LabelOpts(rotate=28)
            )
        )

    )
    bar.render(chart_html)

#直方图
'''
参数：
x_label_list：x轴标签分组列表,
y_label_str：y轴标签商品名称,
y_label_num_list：对应x轴标签类别的数量列表,
title：图像标题,
subtitle：图像副标题,
chart_html：图像存储的位置及文件类型（html）
'''
def hist_chart(x_label_list,y_label_str,y_label_num_list,title,subtitle,chart_html):
    bar=(
        Bar()
        .add_xaxis(x_label_list)
        .add_yaxis(y_label_str,y_label_num_list,
                   itemstyle_opts=opts.ItemStyleOpts(color="#1E90FF"),category_gap=0)# 设置柱形元素间隔为0
        .set_global_opts(
            title_opts=opts.TitleOpts(
                title=title,
                subtitle=subtitle,
                pos_left="center",
                pos_top="0%",
                # 设置副标题样式
                subtitle_textstyle_opts=opts.TextStyleOpts(
                    font_size=14
                )
            ),
            xaxis_opts=opts.AxisOpts(
              name="数值区间",
              axislabel_opts=opts.LabelOpts(rotate=20)
            ),
            yaxis_opts=opts.AxisOpts(
                name="频数"
            ),
            legend_opts=opts.LegendOpts(
                is_show=True,
                pos_right="0%",
                pos_top="0%",
                orient="vertical",

            ),
            toolbox_opts=opts.ToolboxOpts(
                is_show=True,  # 显示工具箱配置
                feature={
                    "saveAsImage": {},  # 显示保存图片的指标
                    "restore": {},  # 显示还原图标
                    "dataView": {}  # 显示数据视图
                },
                pos_left="center",
                pos_bottom="bottom"
            )
        )

    )
    bar.render(chart_html)
# 地图
'''
参数：
title：图像标题,
subtitle：图像副标题,
provinces_list：省份及其对应数量的二维列表,
map_type：地图类型,
chart_html：图像存储的位置及文件类型（html）
'''
def map_chart(series_name,title,subtitle,provinces_list,map_type,chart_html):
    china_map=(
        Map(
            init_opts=opts.InitOpts(
                width='1200px',
                height='700px',
            )
        )
        .add(
            f'{series_name}',
            provinces_list,
            # 地图类型
            map_type
        )
        .set_global_opts(
            title_opts=opts.TitleOpts(
                title=title,
                subtitle=subtitle,
                pos_left="20%",
                pos_top="0%",
                # 设置副标题样式
                subtitle_textstyle_opts=opts.TextStyleOpts(
                    font_size=14
                )
            ),
            # 视觉映射
            visualmap_opts=opts.VisualMapOpts(
                is_show=True,
                max_=2000,
                is_piecewise=True,
                pos_top="30%",
                pos_left="20%"
            ),
            toolbox_opts=opts.ToolboxOpts(
                is_show=True,  # 显示工具箱配置
                feature={
                    "saveAsImage": {},  # 显示保存图片的指标
                    "restore": {},  # 显示还原图标
                    "dataView": {}  # 显示数据视图
                },
                pos_left="20%",
                pos_top="60%"
            )
        )
    )
    china_map.render(chart_html)

# 绘制词云图
'''
title：图像标题,
subtitle：图像副标题,
brand_series_name：品牌系列名,
shop_brand_data：商品品牌数据，以列表中存储元组的形式传入，元组内第一个元素为类别、第二个元素为其类别对应的权重,
chart_html：图像存储的位置及文件类型（html）
'''
def wordcloud_chart(title,subtitle,brand_series_name,shop_brand_data,chart_html):
    wordcloud=(
        WordCloud()
        .add(
            series_name=brand_series_name,
            data_pair=shop_brand_data,
            word_size_range=[15,60] # 设置字体大小范围
        )
        .set_global_opts(
            title_opts=opts.TitleOpts(
                title=title,
                subtitle=subtitle,
                pos_left="center",
                pos_top="0%",
                # 设置副标题样式
                subtitle_textstyle_opts=opts.TextStyleOpts(
                    font_size=14
                )
            ),
            toolbox_opts=opts.ToolboxOpts(
                is_show=True,  # 显示工具箱配置
                feature={
                    "saveAsImage": {},  # 显示保存图片的指标
                    "restore": {},  # 显示还原图标
                    "dataView": {}  # 显示数据视图
                },
                pos_left="center",
                pos_bottom="bottom"
            )
        )

    )
    wordcloud.render(chart_html)