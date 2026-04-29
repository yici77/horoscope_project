import matplotlib.pyplot as plt
import numpy as np
import json
from matplotlib import font_manager
from matplotlib import rcParams
import os

def plot_statistics(file_paths, output_folder):

    with open(file_paths, "rt", encoding="utf-8") as f:
        data = json.load(f)

    # 設定顯示中文
    zh_font = font_manager.FontProperties(fname='C:/Windows/Fonts/msyh.ttc')
    rcParams['font.family'] = zh_font.get_name()
    rcParams['axes.titlesize'] = 15
    rcParams['legend.fontsize'] = 12

    # 定義分項（包括新增的「健康」）
    categories = ['愛情', '事業', '財運', '健康', '綜合']

    # 定義顏色
    colors = ['#91D4C2', '#45BB89', '#3D82AB']

    # 繪製每個星座的堆疊直條圖
    for zodiac, aspects in data.items():
        # 直接使用 proportion 資料
        good = []
        average = []
        bad = []

        for category in categories:
            good.append(float(aspects[category]["proportion"]["好"].strip('%')))
            average.append(float(aspects[category]["proportion"]["一般"].strip('%')))
            bad.append(float(aspects[category]["proportion"]["差"].strip('%')))

        # 繪製堆疊直條圖
        fig, ax = plt.subplots(figsize=(10, 6))
        width = 0.6  # 調整柱狀圖寬度

        # 繪製堆疊柱狀圖
        good_bars = ax.bar(categories, good, width, label='好', color=colors[0])  # 好在最底層
        average_bars = ax.bar(categories, average, width, bottom=good, label='一般', color=colors[1])  # 一般在中間
        bad_bars = ax.bar(categories, bad, width, bottom=np.array(good) + np.array(average), label='差', color=colors[2])  # 差在最上層

        # 在每個堆疊區域顯示百分比數字
        for i, bar in enumerate(good_bars):
            yval = bar.get_height()
            if yval > 0:  # 僅在 yval > 0 時顯示
                ax.text(bar.get_x() + bar.get_width() / 2, yval / 2, f'{yval:.1f}%', ha='center', va='center', fontsize=10, color='white')

        for i, bar in enumerate(average_bars):
            yval = bar.get_height()
            if yval > 0:  # 僅在 yval > 0 時顯示
                ax.text(bar.get_x() + bar.get_width() / 2, good[i] + yval / 2, f'{yval:.1f}%', ha='center', va='center', fontsize=10, color='white')

        for i, bar in enumerate(bad_bars):
            yval = bar.get_height()
            if yval > 0:  # 僅在 yval > 0 時顯示
                ax.text(bar.get_x() + bar.get_width() / 2, good[i] + average[i] + yval / 2, f'{yval:.1f}%', ha='center', va='center', fontsize=10, color='white')

        # 設定圖表標題和標籤
        title_font = font_manager.FontProperties(fname='C:/Windows/Fonts/msyh.ttc', size=15)
        ax.set_title(f'{zodiac}', fontproperties=title_font)  # 星座標題字體加大

        ax.set_xticks(np.arange(len(categories)))
        ax.set_xticklabels(categories, fontproperties=zh_font, fontsize=15)

        ax.set_ylabel('百分比 (%)', fontsize=12, fontproperties=zh_font)
        ax.set_ylim(0, 100)
        ax.set_yticks(np.arange(0, 110, 10))  # 每 10% 一個刻度

        # 設定圖例
        legend_font = font_manager.FontProperties(fname='C:/Windows/Fonts/msyh.ttc', size=12)
        ax.legend(
        handles=[bad_bars, average_bars, good_bars],  # 確保圖例順序正確
        labels=['差', '一般', '好'],  # 圖例從左到右順序
        prop=legend_font, 
        loc='upper center', 
        bbox_to_anchor=(0.5, -0.1), 
        ncol=3
        )

        # 儲存圖表
        plt.tight_layout()
        plt.savefig(f'{output_folder}/{zodiac}.png', dpi=300, bbox_inches='tight')
        plt.close()

    print("所有圖表已完成並儲存！")

def call_plot():
    path = os.path.dirname(os.path.abspath(__file__))
    file_paths = {
        "day": (os.path.join(path,"day","star_statistic_day.json"), os.path.join(path,"day")),
        "week": (os.path.join(path,"week","star_statistic_week.json"), os.path.join(path,"week")),
        "month": (os.path.join(path,"month","star_statistic_month.json"), os.path.join(path,"month"))
    }

    for key, (input_file, output_folder) in file_paths.items():
        print(f"Processing {key} data...")
        plot_statistics(input_file, output_folder)

if __name__ == "__main__":
    call_plot()

