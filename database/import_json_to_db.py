import json
import sqlite3
import os


def auto_import_characters():
    json_path = "config/characters.json"
    db_path = "database/world_state.db"

    # 1. 检查文件是否存在
    if not os.path.exists(json_path):
        print(f"❌ 找不到文件: {json_path}，请确保你在项目根目录下运行此脚本。")
        return

    # 2. 读取 JSON 文件
    print("⏳ 正在读取你的 characters.json...")
    with open(json_path, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            print("❌ JSON 文件损坏或格式不正确，请先修复它！")
            return

    # 3. 智能解析 JSON 格式
    char_list = []
    # 情况A：如果是字典格式 (如 {"{主角名}": {"sanity": 90}, "星火": {...}})
    if isinstance(data, dict):
        for name, stats in data.items():
            stats["name"] = name  # 把键名作为角色名塞进去
            char_list.append(stats)
    # 情况B：如果是列表格式 (如 [{"name": "{主角名}", "sanity": 90}, {...}])
    elif isinstance(data, list):
        char_list = data
    else:
        print("❌ 无法识别的 JSON 结构。")
        return

    # 4. 连接数据库并开始搬家
    print(f"🚀 发现 {len(char_list)} 个角色，准备开始数据跃迁！")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    success_count = 0
    skip_count = 0

    for char in char_list:
        # 获取名字，如果没有名字就跳过
        name = char.get("name")
        if not name:
            continue

        try:
            # 提取数据，如果 JSON 里没写某项数值，就用后半部分的默认值
            cursor.execute(
                """
            INSERT INTO characters 
            (name, role_type, sanity, anger, fatigue, hatred, trust, darkness_value)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    name,
                    char.get("role_type", "配角"),  # 默认定位：配角
                    char.get("sanity", 100),  # 默认理智：100 (满状态)
                    char.get("anger", 0),  # 默认愤怒：0
                    char.get("fatigue", 0),  # 默认疲劳：0
                    char.get("hatred", 0),  # 默认仇恨：0
                    char.get("trust", 50),  # 默认信任：50 (路人水平)
                    char.get("darkness_value", 0),  # 默认黑化：0
                ),
            )
            success_count += 1
            print(f"  ↳ 成功导入: {name}")
        except sqlite3.IntegrityError:
            # 因为我们在建表时设置了 name 必须 UNIQUE (唯一)，所以遇到同名会自动报错走到这里
            skip_count += 1
            print(f"  ↳ 跳过重复: {name} (数据库中已存在)")

    conn.commit()
    conn.close()
    print("-" * 30)
    print(
        f"✅ 搬家圆满完成！成功导入 {success_count} 位新角色，跳过了 {skip_count} 位老住户。"
    )


if __name__ == "__main__":
    auto_import_characters()
