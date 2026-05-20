import json
import os


STATE_FILE = "state/character_states.json"


# ===== 初始化角色状态 =====


def init_character_states():

    if not os.path.exists(STATE_FILE):
        states = {
            "{主角名}": {
                "sanity": 100,
                "anger": 0,
                "fatigue": 0,
                "trust": {"【配角】": 50},
                "hatred": {"帝国": 30},
            }
        }

        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(states, f, ensure_ascii=False, indent=4)


# ===== 获取角色状态 =====


def get_character_states():

    init_character_states()

    with open(STATE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# ===== 保存角色状态 =====


def save_character_states(states):

    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(states, f, ensure_ascii=False, indent=4)


# 下方为新增的 SQLite 数据库驱动模块
# ==========================================
import sqlite3


def update_character_stats(name, stat_changes):
    """
    【核心功能】：这是一个“翻译官兼门卫”。
    作用1：把 AI 分析出来的数值变化（比如字典形式），翻译成数据库能懂的 SQL 语言。
    作用2：防止 AI 胡说八道，把数值改出 bug（比如把理智扣成负数，或者修改不存在的属性）。
    """
    db_path = "database/world_state.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # 遍历 AI 给出的所有属性变化
    for stat_name, change_value in stat_changes.items():
        # 【安全门卫 1】：只允许修改我们设定好的核心属性，防止报错
        valid_stats = [
            "sanity",
            "anger",
            "fatigue",
            "hatred",
            "trust",
            "darkness_value",
        ]
        if stat_name in valid_stats:
            # 1. 核心数学计算：在原有数值上加减
            sql = f"UPDATE characters SET {stat_name} = {stat_name} + ? WHERE name = ?"
            cursor.execute(sql, (change_value, name))

            # 【安全门卫 2】：数值锁死在 0 到 100 之间，防止逻辑崩盘（比如理智变成 -50）
            bound_sql = f"""
                UPDATE characters 
                SET {stat_name} = MAX(0, MIN(100, {stat_name})) 
                WHERE name = ?
            """
            cursor.execute(bound_sql, (name,))

    conn.commit()
    conn.close()


# ===== 新增：为 AI 准备提示词数据的专属读取器 =====
def get_all_characters_for_prompt():
    """
    从 SQLite 数据库读取所有【存活】角色的状态，
    并自动打包成漂亮的 JSON 字符串，直接喂给 AI 的 Prompt。
    """
    import json

    db_path = "database/world_state.db"
    conn = sqlite3.connect(db_path)
    # 这个小技巧让数据库返回的数据带有列名，方便转换成字典
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # 细节：我们只把 is_alive = 1 (活着) 的角色喂给 AI，死人就不占用上下文了
    cursor.execute("""
        SELECT name, role_type, sanity, anger, fatigue, hatred, trust, darkness_value 
        FROM characters 
        WHERE is_alive = 1
    """)

    rows = cursor.fetchall()

    # 组装成像原来 characters.json 一样的字典结构
    character_data = {}
    for row in rows:
        # row["name"] 是键，剩下的是值
        character_data[row["name"]] = {
            "role_type": row["role_type"],
            "sanity": row["sanity"],
            "anger": row["anger"],
            "fatigue": row["fatigue"],
            "hatred": row["hatred"],
            "trust": row["trust"],
            "darkness_value": row["darkness_value"],
        }

    conn.close()

    # 转成排版美观的字符串，直接返回
    return json.dumps(character_data, ensure_ascii=False, indent=2)


def get_protagonist_name():
    """
    智能雷达：从数据库中自动寻找 role_type 为 '主角' 的角色名字。
    如果没找到，默认返回 '主角' 两个字防崩。
    """
    import sqlite3

    db_path = "database/world_state.db"

    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # 按照身份去查，不认名字
        cursor.execute("SELECT name FROM characters WHERE role_type = '主角' LIMIT 1")
        row = cursor.fetchone()
        conn.close()

        if row:
            return row["name"]
        else:
            return "主角"  # 兜底防护
    except Exception:
        return "主角"


def get_protagonist_name():
    """从数据库中自动寻找 role_type 为 '主角' 的角色名字"""
    import sqlite3

    db_path = "database/world_state.db"
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM characters WHERE role_type = '主角' LIMIT 1")
        row = cursor.fetchone()
        conn.close()
        return row["name"] if row else "主角"
    except Exception:
        return "主角"
