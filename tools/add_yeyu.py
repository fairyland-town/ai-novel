import sqlite3


def add_main_character():
    # 连接到我们刚才创建的数据库
    db_path = "world_state.db"  # 如果你在 database 目录下运行，直接写文件名；如果在根目录运行，写 database/world_state.db
    conn = sqlite3.connect("database/world_state.db")
    cursor = conn.cursor()

    # 主角：{主角名} 的初始状态
    yeyu_data = (
        "{主角名}",  # name
        "主角",  # role_type
        90,  # sanity (初始理智值较高)
        20,  # anger (初始有一些对帝国的不满)
        10,  # fatigue (初始疲劳)
        30,  # hatred (初始仇恨)
        60,  # trust (对同伴的信任)
        0,  # darkness_value (还没开始黑化)
    )

    try:
        # 使用 SQL 语句插入数据
        cursor.execute(
            """
        INSERT INTO characters 
        (name, role_type, sanity, anger, fatigue, hatred, trust, darkness_value)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
            yeyu_data,
        )

        conn.commit()
        print("✅ 成功将主角【{主角名}】的初始状态写入数据库！")

    except sqlite3.IntegrityError:
        print("⚠️ 数据库里已经有【{主角名}】了，不能重复添加哦。")
    finally:
        conn.close()


if __name__ == "__main__":
    add_main_character()
