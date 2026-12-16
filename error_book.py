import json
import os
import shutil

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "error_list.json")
DIFF_MAP = {"1": "简单", "2": "中等", "3": "困难"}


def load_data():
    """加载错题"""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        backup = DATA_FILE + ".bak"
        shutil.copy2(DATA_FILE, backup)
        print(f"⚠️ 数据文件损坏，已备份到 {backup}，本次按空数据加载")
        return []
    if not isinstance(data, list):
        print("⚠️ 数据文件格式不正确，本次按空数据加载")
        return []
    return data


def save_data(errors):
    """保存错题"""
    tmp_file = DATA_FILE + ".tmp"
    with open(tmp_file, "w", encoding="utf-8") as f:
        json.dump(errors, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp_file, DATA_FILE)


def add_error():
    """添加错题"""
    question = input("请输入题目：")
    answer = input("请输入答案：")
    analysis = input("请输入解析：")
    print("请选择难度：1-简单  2-中等  3-困难")
    diff_choice = input("输入序号：").strip()
    difficulty = DIFF_MAP.get(diff_choice, "未标记")

    item = {
        "question": question,
        "answer": answer,
        "analysis": analysis,
        "difficulty": difficulty
    }
    errors = load_data()
    errors.append(item)
    save_data(errors)
    print(f"✅ 错题添加成功，难度：{difficulty}")


def delete_error():
    """根据序号删除错题"""
    err_list = load_data()
    if not err_list:
        print("暂无错题，无法删除！")
        return
    show_all(err_list)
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


def show_all(data=None):
    """展示全部错题"""
    if data is None:
        data = load_data()
    if not data:
        print("📭 暂无错题")
        return
    for idx, item in enumerate(data, start=1):
        print(f"\n【序号 {idx}】")
        print(f"题目：{item['question']}")
        print(f"答案：{item['answer']}")
        print(f"解析：{item['analysis']}")
        print(f"难度：{item.get('difficulty', '未标记')}")


def filter_by_difficulty():
    """按难度筛选查看错题"""
    data = load_data()
    if not data:
        print("📭 暂无错题")
        return
    print("请选择要筛选的难度：1-简单  2-中等  3-困难  4-未标记（直接回车查看全部）")
    choice = input("输入序号：").strip()
    if not choice:
        show_all(data)
        return
    if choice == "4":
        target = "未标记"
    elif choice in DIFF_MAP:
        target = DIFF_MAP[choice]
    else:
        print("❌ 无效选项")
        return
    filtered = [item for item in data if item.get("difficulty", "未标记") == target]
    if not filtered:
        print(f"📭 该难度（{target}）下暂无错题")
        return
    show_all(filtered)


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
        print(f"难度：{target.get('difficulty', '未标记')}")
        print("提示：直接回车代表保留原来内容")
        new_q = input("新题目：")
        new_a = input("新答案：")
        new_ana = input("新解析：")
        new_diff = input("新难度（1-简单 2-中等 3-困难）：").strip()
        if new_q.strip():
            target["question"] = new_q
        if new_a.strip():
            target["answer"] = new_a
        if new_ana.strip():
            target["analysis"] = new_ana
        if new_diff:
            if new_diff in DIFF_MAP:
                target["difficulty"] = DIFF_MAP[new_diff]
            else:
                print("❌ 无效难度，保留原难度")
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
        print("5 按难度筛选查看")
        print("0 退出")
        choice = input("请输入功能编号：").strip()
        if choice == "1":
            add_error()
        elif choice == "2":
            show_all()
        elif choice == "3":
            delete_error()
        elif choice == "4":
            edit_error()
        elif choice == "5":
            filter_by_difficulty()
        elif choice == "0":
            print("退出程序")
            break
        else:
            print("❌ 无效选项，请重新输入")


if __name__ == "__main__":
    main()
