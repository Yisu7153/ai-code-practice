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

# 新增：批量保存整个错题列表，给删除功能使用
def save_errors(err_list):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(err_list, f, ensure_ascii=False, indent=2)

# 新增 add_error 函数
def add_error():
    q = input("题目：")
    a = input("参考答案：")
    ana = input("解析：")
    save_error(q, a, ana)

def delete_error():
    """根据序号删除错题"""
    err_list = load_errors()
    if not err_list:
        print("暂无错题，无法删除！")
        return
    show_all()
    try:
        idx_input = int(input("\n请输入要删除错题的序号："))
        # 列表下标从0开始，展示序号从1开始
        pos = idx_input - 1
        if 0 <= pos < len(err_list):
            removed = err_list.pop(pos)
            save_errors(err_list)
            print(f"已删除题目：{removed['question']}")
        else:
            print("序号超出范围！")
    except ValueError:
        print("输入不是合法数字！")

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
        print("3. 删除错题")
        print("0. 退出")
        choice = input("请输入选项：")
        if choice == "1":
            add_error()
        elif choice == "2":
            show_all()
        elif choice == "3":
            delete_error()
        elif choice == "0":
            print("退出程序")
            break
        else:
            print("无效选项，请重新输入")
