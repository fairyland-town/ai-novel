from engine.llm_client import client, models
import os


def check_consistency(story, model_name):

    memory = ""

    files = [
        "prompts/rules.txt",
        "prompts/foreshadowing.txt",
        "prompts/director.txt",
        "prompts/battle_rules.txt",
        "config/relationships.json",
        "config/emotions.json",
    ]

    for file in files:
        if os.path.exists(file):
            with open(file, "r", encoding="utf-8") as f:
                memory += f.read()
                memory += "\n\n"

    prompt = f"""
你是世界观一致性审查AI。

请检查下面小说内容：

1. 是否人物OOC
2. 是否违反世界规则
3. 是否战力崩坏
4. 是否时间线冲突
5. 是否伏笔冲突
6. 是否逻辑崩坏

如果没有问题：

只输出：

正常

小说内容：

{story}

世界设定：

{memory}
"""

    response = client.chat.completions.create(
        model=model_name, messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
