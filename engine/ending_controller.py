import sqlite3
import os


def check_ending_conditions():
    """
    检查底层状态机，判断是否触发大结局。
    返回: (是否完结: bool, 结局类型: str, 结局提示词: str)
    """
    db_path = "database/world_state.db"

    # 如果数据库不存在，说明世界还没建立，继续写
    if not os.path.exists(db_path):
        return False, None, ""

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # 获取所有角色状态
    cursor.execute("SELECT * FROM characters")
    characters = cursor.fetchall()
    conn.close()

    # 初始化统计数据
    protagonist = None
    boss_alive = False
    teammates_alive_count = 0

    for char in characters:
        if char["name"] == "{主角名}":
            protagonist = char
        elif "反派" in char["role_type"] or char["name"] == "深渊统领":
            if char["is_alive"] == 1:
                boss_alive = True
        elif "队友" in char["role_type"]:
            if char["is_alive"] == 1:
                teammates_alive_count += 1

    # 如果连主角都没找到，说明数据有问题，暂时不触发结局
    if not protagonist:
        return False, None, ""

    # ==========================================
    # ⚖️ 终局条件判定 (优先级由高到低)
    # ==========================================

    # 结局 A：【深渊魔王】(主角彻底黑化，理智崩溃)
    if protagonist["darkness_value"] >= 100 and protagonist["sanity"] <= 10:
        prompt_override = """
        【最高指令：终局触发 - 深渊魔王结局】
        这是本小说的最终章。{主角名}的理智已经彻底崩溃，黑化值达到顶峰。
        他不再是革命的希望，而是变成了比帝国更恐怖的怪物。
        请描绘他如何亲手摧毁曾经珍视的一切，坐上尸骨垒成的王座。
        整个世界陷入永恒的黑暗。
        本章结尾必须写上：“全书完”。
        """
        return True, "DARK_LORD", prompt_override

    # 结局 B：【孤独挽歌】(队友全灭，主角独活)
    # 假设一开始有队友，现在全死了，且主角还活着
    if (
        teammates_alive_count == 0
        and protagonist["is_alive"] == 1
        and protagonist["sanity"] < 50
    ):
        prompt_override = """
        【最高指令：终局触发 - 孤独挽歌结局】
        这是本小说的最终章。所有的战友都已经牺牲，只剩下{主角名}一个人站在废墟中。
        虽然敌人可能被击退，但胜利的代价是失去一切。
        请描绘那种极致的孤独、疲惫与空虚。主角背起战友的残破武器，走向未知的荒野。
        不要有任何希望的曙光，只有无尽的苍凉。
        本章结尾必须写上：“全书完”。
        """
        return True, "LONE_SURVIVOR", prompt_override

    # 结局 C：【惨烈黎明】(大反派死亡)
    # 前提是数据库里有反派，但现在 is_alive 全变成了 0
    if not boss_alive:
        prompt_override = """
        【最高指令：终局触发 - 惨烈黎明结局】
        这是本小说的最终章。最大的敌人“深渊统领”终于倒下。
        帝国覆灭，革命军迎来了胜利，但这却是一场惨胜。
        请描绘战场上的硝烟、幸存者的眼泪，以及{主角名}看着满地尸体时，内心对战争的深刻反思。
        黎明虽然到来，但伤痕永远无法抹去。
        本章结尾必须写上：“全书完”。
        """
        return True, "TRAGIC_VICTORY", prompt_override

    # 如果没有任何条件触发，继续写下一章
    return False, None, ""


# ===== 测试代码 =====
if __name__ == "__main__":
    is_ending, ending_type, _ = check_ending_conditions()
    if is_ending:
        print(f"🚨 触发大结局！结局走向: {ending_type}")
    else:
        print("✅ 世界仍在运转，未触发结局。")
