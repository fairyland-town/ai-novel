from state.character_state import get_protagonist_name
import json
from engine.llm_client import client, models

# 引入原有的获取状态函数，以及我们新写的数据库更新函数
from state.character_state import get_character_states, update_character_stats


# ===== AI更新角色状态 =====
def update_character_states(story, model_name):
    # ===== 动态获取真名 =====
    current_protagonist = get_protagonist_name()

    # 获取当前状态 (假设你原本有这行，如果没有请忽略)
    # states = ...

    prompt = f"""
你是《黑暗日漫》小说角色心理状态分析AI。

请根据下面最新章节的剧情，分析角色的【心理数值变化量】。
注意：你需要输出的是增减值（正数代表增加，负数代表减少），而不是最终绝对值！

当前角色状态参考：
{{states}}  

小说内容：
{story}

请直接返回纯净的JSON格式，绝不允许输出任何解释性文字或markdown代码块。
例如，如果{current_protagonist}经历了惨痛打击：
{{
    "{current_protagonist}": {{
        "sanity": -15,
        "anger": 20,
        "fatigue": 10,
        "hatred": 30,
        "darkness_value": 5
    }}
}}
"""

    # 下面是你原本的 try: response = ... 代码，保持不变

    try:
        response = client.chat.completions.create(
            model=model_name, messages=[{"role": "user", "content": prompt}]
        )

        result = response.choices[0].message.content

        # 【超级防御机制】：清理 AI 经常带有的 markdown 格式，防止解析报错
        result = result.replace("```json", "").replace("```", "").strip()

        # 解析 AI 输出的变化量
        state_changes = json.loads(result)

        # 遍历 AI 输出的每个角色，调用数据库安全更新
        for char_name, changes in state_changes.items():
            update_character_stats(char_name, changes)

        print("✅ 角色状态已成功更新到 SQLite 数据库！")

    except json.JSONDecodeError as e:
        # 现在，如果 AI 格式搞错了，我们会确切知道它输出了什么废话
        print(f"❌ AI输出的格式不是标准JSON，状态更新失败。AI输出原文:\n{result}")
    except Exception as e:
        print(f"❌ 角色状态更新发生未知错误: {e}")
