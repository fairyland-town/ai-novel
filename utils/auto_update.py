import os
from engine.llm_client import client, models


# ===== 自动更新时间线 =====


def update_timeline(story, model_name):

    prompt = f"""
请根据下面小说内容。

提取新的时间线事件。

要求：

1. 简洁
2. 按事件列出
3. 不要重复旧事件

小说内容：

{story}
"""

    response = client.chat.completions.create(
        model=model_name, messages=[{"role": "user", "content": prompt}]
    )

    timeline_update = response.choices[0].message.content

    os.makedirs("timeline", exist_ok=True)

    with open("timeline/timeline.txt", "a", encoding="utf-8") as f:
        f.write("\n")
        f.write(timeline_update)


# ===== 自动更新心理状态 =====


def update_emotions(story, model_name):

    prompt = f"""
请分析下面小说内容。

更新角色心理状态。

要求：

1. 分析情绪变化
2. 分析心理创伤
3. 分析精神状态
4. 简洁输出
5. 不要重复旧内容

小说内容：

{story}
"""

    response = client.chat.completions.create(
        model=model_name, messages=[{"role": "user", "content": prompt}]
    )

    emotion_update = response.choices[0].message.content

    with open("logs/emotions_updates.txt", "a", encoding="utf-8") as f:
        f.write("\n")
        f.write(emotion_update)


# ===== 自动更新人物关系 =====


def update_relationships(story, model_name):

    prompt = f"""
请分析下面小说内容中的人物关系变化。

要求：

1. 分析信任变化
2. 分析敌意变化
3. 分析感情变化
4. 使用简洁格式
5. 不要重复旧内容

小说内容：

{story}
"""

    response = client.chat.completions.create(
        model=model_name, messages=[{"role": "user", "content": prompt}]
    )

    relationship_update = response.choices[0].message.content

    with open("logs/relationship_updates.txt", "a", encoding="utf-8") as f:
        f.write("\n")
        f.write(relationship_update)


# ===== 合并人物关系状态 =====


def merge_relationships():

    if not os.path.exists("logs/relationship_updates.txt"):
        return

    with open("config/relationships.json", "r", encoding="utf-8") as f:
        old_data = f.read()

    with open("logs/relationship_updates.txt", "r", encoding="utf-8") as f:
        updates = f.read()

    prompt = f"""
下面是旧的人物关系：

{old_data}

下面是新的关系变化：

{updates}

请生成最新完整人物关系JSON。

要求：

1. 保持JSON格式
2. 合并变化
3. 删除重复内容
4. 保持结构清晰
"""

    response = client.chat.completions.create(
        model="gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
    )

    new_relationships = response.choices[0].message.content

    with open("config/relationships.json", "w", encoding="utf-8") as f:
        f.write(new_relationships)

    # ===== 清空更新记录 =====

    with open("logs/relationship_updates.txt", "w", encoding="utf-8") as f:
        f.write("")
