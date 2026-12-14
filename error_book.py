import json
import os

FILE_NAME = "error_list.json"

def load_errors():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return json.load(f)

def save_error(question, answer, analysis):
    err_list = load_errors()
    err_list.append({
        "question": question,
        "answer": answer,
        "analysis": analysis
    })
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(err_list, f, ensure_ascii=False, indent=2)
    print("✅ 错题保存成功！")

def show_all():
    err_list = load_errors()
    if not err_list:
        print("暂无错题")
        return
    for idx, item in enumerate(err_list, start=1):
        print(f"\n【第{idx}题】")
        print(f"题目：{item['question']}")
        print(f"参考答案：{item['answer']}")
        print(f"解析：{item['analysis']}")

if __name__ == "__main__":
    while True:
        print("\n===== 错题本 =====")
        print("1. 添加错题")
        print("2. 查看全部错题")
        print("0. 退出")
        choice = input("请输入选项：")
        if choice == "1":
            q = input("题目内容：")
            a = input("参考答案：")
            ana = input("错因解析：")
            save_error(q, a, ana)
        elif choice == "2":
            show_all()
        elif choice == "0":
            print("退出")
            break
        else:
            print("输入无效")