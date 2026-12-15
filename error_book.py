import json
import os
DATA_FILE = "error_list.json"

def load_data():
    """加载错题"""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(errors):
    """保存错题"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(errors, f, ensure_ascii=False, indent=2)

def add_error():
    """添加错题"""
    question = input("请输入题目：")
    answer = input("请输入答案：")
    analysis = input("请输入解析：")
    print("请选择难度：1-简单  2-中等  3-困难")
    diff_choice = input("输入序号：")
    diff_map = {"1": "简单", "2": "中等", "3": "困难"}
    difficulty = diff_map.get(diff_choice, "未标记")

    item = {
        "question": question,
        "answer": answer,
        "analysis": analysis,
        "difficulty": difficulty
    }
    errors = load_data()
    errors.append(item)
    save_data(errors)
    print("✅ 错题添加成功，难度：", difficulty)


def delete_error():
    """根据序号删除错题"""
    err_list = load_data()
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
            save_data(err_list)
            print(f"已删除题目：{removed['question']}")
        else:
            print("序号超出范围！")
    except ValueError:
        print("输入不是合法数字！")

def show_all():
    """展示全部错题"""
    data = load_data()
    if not data:
        print("📭 暂无错题")
        return
    for idx, item in enumerate(data, start=1):
        print(f"\n【序号 {idx}】")
        print(f"题目：{item['question']}")
        print(f"答案：{item['answer']}")
        print(f"解析：{item['analysis']}")

def edit_error():
    """编辑错题【新增功能】"""
    data = load_data()
    if not data:
        print("📭 暂无错题可以编辑")
        return
    try:
        num = int(input("输入要编辑的错题序号："))
        if not (1 <= num <= len(data)):
            print("❌ 序号超出范围")
            return
        target = data[num - 1]
        print("\n当前原有内容：")
        print(f"题目：{target['question']}")
        print(f"答案：{target['answer']}")
        print(f"解析：{target['analysis']}")
        print("提示：直接回车代表保留原来内容")
        new_q = input("新题目：")
        new_a = input("新答案：")
        new_ana = input("新解析：")
        if new_q.strip():
            target["question"] = new_q
        if new_a.strip():
            target["answer"] = new_a
        if new_ana.strip():
            target["analysis"] = new_ana
        save_data(data)
        print("✅ 错题编辑完成！")
    except ValueError:
        print("❌ 请输入数字")

def main():
    while True:
        print("\n===== 错题本 =====")
        print("1 添加错题")
        print("2 查看全部")
        print("3 删除错题")
        print("4 编辑错题")
        print("0 退出")
        choice = input("请输入功能编号：")
        if choice == "1":
            add_error()
        elif choice == "2":
            show_all()
        elif choice == "3":
            delete_error()
        elif choice == "4":
            edit_error()
        elif choice == "0":
            print("退出程序")
            break
        else:
            print("❌ 无效选项，请重新输入")

if __name__ == "__main__":
    main()
