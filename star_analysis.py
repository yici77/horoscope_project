import json
import openai
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("openai_api_key")
client = openai.OpenAI(api_key = api_key)

def classify_star_sign(post):
    """利用 AI 生成直接符合输出要求的结果"""
    prompt =f"""
    以下會附上星座運勢的文章，
    請將文章內容分析出十二星座的五種運勢:"愛情""事業""財運""健康""綜合"，
    並分析出運勢分別為"好""一般""差"，
    分析完用以下字典格式返回：
    {{
        "星座": {{
            "愛情": "好",
            "事業": "差",
            "財運": "差",
            "健康": "好",
            "綜合": "一般"
            }},
        ...
    }}
    其中"星座"替換成"摩羯座""金牛座"等12星座，
    字典的key只能出現"愛情""事業""財運""健康""綜合"，不能出現其他字，
    字典的value只能出現："好""一般""差"三個評級，
    以下是文章：
    {post}
    """
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=950,
        temperature=0.3
    )
    return response.choices[0].message.content.strip()

def process_and_save(posts, output_file):
    results = []
    for i, post in enumerate(posts):
        if post.strip():  #跳空白内容
            try:
                #AI
                result = classify_star_sign(post)
                #字典
                result = result.replace("白羊座","牡羊座").replace("魔羯座","摩羯座").replace("天平座","天秤座")
                dic_result = json.loads(result)
                results.append(dic_result)
                print(f"成功處理第 {i + 1} 篇貼文")
            except json.JSONDecodeError:
                print(f"第 {i + 1} 篇貼文的 AI 返回結果無法解析為字典格式：", result)
            except Exception as e:
                print(f"第 {i + 1} 篇貼文處理失敗：{e}")

    #保存结果到指定文件
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=4)
    print(f"所有結果已保存至 {output_file}")

def read_and_analysis(filename, output_file):
    with open(filename, "rt", encoding="utf-8") as f:
        text = f.read()
    list_text = text.split("：D")
    process_and_save(list_text, output_file)

def call_analysis():
    path = os.path.dirname(os.path.abspath(__file__))
    file_paths = {
        "day": (os.path.join(path,"day","star_day_text.txt"), os.path.join(path,"day","star_results_day.json")),
        "week": (os.path.join(path,"week","star_week_text.txt"), os.path.join(path,"week","star_results_week.json")),
        "month": (os.path.join(path,"month","star_month_text.txt"), os.path.join(path,"month","star_results_month.json"))
    }

    for key, (input_file, output_file) in file_paths.items():
        print(f"Processing {key} data...")
        read_and_analysis(input_file, output_file)


if __name__ == "__main__":
    call_analysis()