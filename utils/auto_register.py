import sqlite3
import json
import re


def scan_and_register_new_characters(story_text, client, model_name):
    """
    扫描最新章节，提取新人物并自动注册到数据库
    """
    # 1. 查出现有户口本，避免 AI 把老演员当成新面孔
    try:
        conn = sqlite3.connect("database/world_state.db")
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM characters")
        existing_chars = [row[0] for row in cursor.fetchall()]
        conn.close()
    except Exception:
        existing_chars = []

    prompt = f"""
    你是一个无情的沙盒世界数据提取机器。请阅读下面的小说最新章节。
    你的任务是：找出章节中【新登场的、有具体名字的角色】（路人甲不算），并为他们生成初始属性。
    
    注意：以下角色已经在数据库中，【绝对不要】提取他们：
    {existing_chars}
    
    小说内容：
    {story_text}
    
    请直接返回纯净的JSON格式数组，绝不允许输出任何解释性文字或markdown代码块。
    如果没有新角色，请直接返回空数组 []。
    
    格式示例：
    [
        {{
            "name": "灰塔",
            "role_type": "帝国底层拾荒者",
            "sanity": 90,
            "darkness_value": 10
        }}
    ]
    """

    try:
        # 呼叫大模型进行数据提取
        response = client.chat.completions.create(
            model=model_name, messages=[{"role": "user", "content": prompt}]
        )

        result_text = response.choices[0].message.content

        # 提取 JSON 数组部分
        json_match = re.search(r"\[.*\]", result_text, re.DOTALL)
        if not json_match:
            return

        new_chars = json.loads(json_match.group())

        if not new_chars:
            return  # 没有发现新角色，静默退出

        # 3. 自动办理入库落户手续
        conn = sqlite3.connect("database/world_state.db")
        cursor = conn.cursor()
        added_names = []

        for char in new_chars:
            name = char.get("name")
            role = char.get("role_type", "未知角色")
            sanity = char.get("sanity", 80)  # 默认理智较高
            dark = char.get("darkness_value", 10)  # 默认黑化较低

            if name and name not in existing_chars:
                cursor.execute(
                    """
                    INSERT INTO characters (name, role_type, sanity, darkness_value, is_alive)
                    VALUES (?, ?, ?, ?, 1)
                """,
                    (name, role, sanity, dark),
                )
                added_names.append(name)

        conn.commit()
        conn.close()

        # 如果真的抓到了人，在终端打印炫酷的广播
        if added_names:
            print(
                f"\n🌟 [世界通告] 命运之网捕获到新灵魂：【{', '.join(added_names)}】！已自动分配初始属性并录入数据库！"
            )

    except Exception as e:
        print(f"\n⚠️ 自动招募系统扫描出现波动 (这不会影响小说生成): {e}")
