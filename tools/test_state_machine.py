import sqlite3


# 1. 查询角色当前状态的函数
def get_character_state(name):
    conn = sqlite3.connect(
        "database/world_state.db"
    )  # 如果在database内运行，去掉 'database/'
    cursor = conn.cursor()

    # 用 SQL 语句精准抓取需要的数值
    cursor.execute(
        "SELECT name, sanity, hatred, darkness_value FROM characters WHERE name = ?",
        (name,),
    )
    result = cursor.fetchone()  # 获取第一条结果

    conn.close()
    return result


# 2. 模拟事件：更新角色状态的函数
def trigger_tragedy_event(name):
    conn = sqlite3.connect("database/world_state.db")
    cursor = conn.cursor()

    print(
        f"\n【世界线变动】事件触发：{name} 亲眼目睹了小队的惨烈覆灭，鲜血染红了帝都的街道...\n"
    )

    # 用 SQL 语句直接进行数学计算：扣除理智，增加仇恨和黑化值
    cursor.execute(
        """
        UPDATE characters 
        SET sanity = sanity - 30,
            hatred = hatred + 50,
            darkness_value = darkness_value + 25
        WHERE name = ?
    """,
        (name,),
    )

    conn.commit()
    conn.close()
    print("✅ 数据库状态已更新！")


if __name__ == "__main__":
    # --- 1. 查看事件发生前的状态 ---
    before = get_character_state("{主角名}")
    print("--- 悲剧发生前 ---")
    print(
        f"角色: {before[0]} | 理智(Sanity): {before[1]} | 仇恨(Hatred): {before[2]} | 黑化值(Darkness): {before[3]}"
    )

    # --- 2. 触发惨烈事件 ---
    trigger_tragedy_event("{主角名}")

    # --- 3. 查看事件发生后的状态 ---
    after = get_character_state("{主角名}")
    print("--- 悲剧发生后 ---")
    print(
        f"角色: {after[0]} | 理智(Sanity): {after[1]} | 仇恨(Hatred): {after[2]} | 黑化值(Darkness): {after[3]}"
    )
