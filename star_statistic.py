import json
import os
#from collections import defaultdict

# 十二星座清單
STAR_SIGNS = [
    "牡羊座", "金牛座", "雙子座", "巨蟹座", "獅子座",
    "處女座", "天秤座", "天蠍座", "射手座", "摩羯座",
    "水瓶座", "雙魚座"
]

# 合法的評價值
VALID_VALUES = {"好", "一般", "差"}

# 五個面向
CATEGORIES = ["愛情", "事業", "財運", "健康", "綜合"]

# 定義輸入與輸出檔案名稱
path = os.path.dirname(os.path.abspath(__file__))
files = {
    "day": {
        "input": os.path.join(path,"day","star_results_day.json"),
        "output": os.path.join(path,"day","star_statistic_day.json")
    },
    "week": {
        "input":os.path.join(path,"week","star_results_week.json"),
        "output": os.path.join(path,"week","star_statistic_week.json")
    },
    "month": {
        "input": os.path.join(path,"month","star_results_month.json"),
        "output": os.path.join(path,"month","star_statistic_month.json")
    }
}

def process_file(input_file, output_file):

    result = {
        sign: {category: {"好": 0, "一般": 0, "差": 0} for category in CATEGORIES}
        for sign in STAR_SIGNS
    }

    # 讀取資料
    with open(input_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    # 處理資料
    for daily_data in data:
        for sign, evaluations in daily_data.items():
            if sign not in STAR_SIGNS:
                print(f"警告：無效的星座名稱 {sign}，略過。")
                continue

            for category in CATEGORIES:
                value = evaluations.get(category, "未提及")

                # 確保值為合法評價，若不合法則跳過該值
                if value not in VALID_VALUES:
                    continue

                # 累加評價
                result[sign][category][value] += 1

    # 計算每個星座和面向的比例
    for sign, categories in result.items():
        for category, counts in categories.items():
            total = sum(counts.values())
            # 計算比例並格式化為百分比
            result[sign][category]["proportion"] = {
                key: f"{round((value / total) * 100, 2)}%" if total > 0 else "0.0%"
                for key, value in counts.items()
            }

    # 將結果寫入 JSON 檔案
    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=4)

    print(f"統計結果已寫入至 {output_file}。")

# 處理三個檔案
def call_statistic():
    for period, paths in files.items():
        print(f"正在處理 {period} 資料檔案...")
        process_file(paths["input"], paths["output"])

if __name__ == "__main__":
    call_statistic()