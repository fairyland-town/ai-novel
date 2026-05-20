import sqlite3
import os


def init_database():
    # 确保 database 文件夹存在
    os.makedirs("database", exist_ok=True)
    db_path = "database/world_state.db"

    print(f"正在连接/创建数据库: {db_path}...")
    # 连接数据库（如果不存在会自动创建）
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # ==========================================
    # 创建 角色核心表 (Characters)
    # 结合了你的 characters 和 character_state
    # ==========================================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS characters (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,      -- 角色名（如：{主角名}）
        role_type TEXT,                 -- 角色定位（如：主角、反派）
        
        -- 核心心理状态（状态机驱动基础）
        sanity INTEGER DEFAULT 100,     -- 理智值 (0-100)
        anger INTEGER DEFAULT 0,        -- 愤怒值 (0-100)
        fatigue INTEGER DEFAULT 0,      -- 疲劳值 (0-100)
        hatred INTEGER DEFAULT 0,       -- 仇恨值 (0-100)
        trust INTEGER DEFAULT 50,       -- 信任基础值 (0-100)
        darkness_value INTEGER DEFAULT 0, -- 黑化值 (0-100)
        
        -- 角色生死状态
        is_alive BOOLEAN DEFAULT 1,     -- 1为存活，0为死亡
        
        last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # 提交修改并关闭连接
    conn.commit()
    conn.close()
    print("✅ 角色数据库表初始化成功！你再也不用担心 JSON 被清空了。")


if __name__ == "__main__":
    init_database()
