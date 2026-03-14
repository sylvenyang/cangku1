import datetime

records = []

def get_amount():
    while True:
        try:
            amount = float(input("请输入金额: "))
            if amount <= 0:
                print("金额必须大于0，请重新输入")
                continue
            return amount
        except ValueError:
            print("输入无效，请输入数字")

def add_record(record_type):
    amount = get_amount()
    category = input("请输入类别(如餐饮、工资、交通等): ")
    note = input("请输入备注(可选，直接回车跳过): ")
    record = {
        "type": record_type,
        "amount": amount,
        "category": category,
        "note": note,
        "time": datetime.datetime.now()
    }
    records.append(record)
    print(f"{record_type}添加成功!")

def view_balance():
    income = sum(r["amount"] for r in records if r["type"] == "收入")
    expense = sum(r["amount"] for r in records if r["type"] == "支出")
    balance = income - expense
    print(f"\n当前余额: {balance:.2f}")
    print(f"总收入: {income:.2f}, 总支出: {expense:.2f}\n")

def view_records():
    if not records:
        print("\n暂无记录\n")
        return
    sorted_records = sorted(records, key=lambda x: x["time"])
    print("\n" + "=" * 50)
    print("所有收支记录:")
    print("=" * 50)
    for i, r in enumerate(sorted_records, 1):
        time_str = r["time"].strftime("%Y-%m-%d %H:%M:%S")
        note_str = f" 备注: {r['note']}" if r["note"] else ""
        print(f"{i}. [{time_str}] {r['type']}: {r['amount']:.2f} 类别: {r['category']}{note_str}")
    print("=" * 50 + "\n")

def main():
    while True:
        print("=" * 30)
        print("收支管理系统")
        print("=" * 30)
        print("1) 添加收入")
        print("2) 添加支出")
        print("3) 查看当前余额")
        print("4) 查看所有记录")
        print("5) 退出")
        print("=" * 30)
        
        choice = input("请选择操作(1-5): ")
        
        if choice == "1":
            add_record("收入")
        elif choice == "2":
            add_record("支出")
        elif choice == "3":
            view_balance()
        elif choice == "4":
            view_records()
        elif choice == "5":
            print("感谢使用，再见!")
            break
        else:
            print("无效选择，请输入1-5之间的数字")

if __name__ == "__main__":
    main()
