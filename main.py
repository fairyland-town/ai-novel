import time
from engine.llm_client import client, models
from state.character_state import get_all_characters_for_prompt, get_protagonist_name
from state.darkness_system import check_darkness
from utils.auto_register import scan_and_register_new_characters
from engine.event_engine import detect_events
from rag.vector_store import add_memory, search_memory
from engine.climax_manager import update_climax
from engine.arc_manager import get_current_arc, update_arc
from engine.consistency_checker import check_consistency
from ai.ai_team import (
    director_review,
    character_review,
    editor_review,
    generate_variants,
    choose_best_variant,
    merge_variants,
)
from utils.memory_summarizer import summarize_old_chapters
from utils.auto_update import (
    update_timeline,
    update_emotions,
    update_relationships,
    merge_relationships,
)
from utils.chapter_classifier import classify_chapter
from utils.memory_manager import build_memory
import os
import re
import json


# ===== OpenRouter 配置 =====


# ==========================================
# 🚀 封装生成引擎 (专供网页调用)
# ==========================================
def generate_next_chapter():
    print("\n🚀 命运织机已启动，开始生成进程...")

    os.makedirs("chapters", exist_ok=True)
    os.makedirs("summaries", exist_ok=True)

    chapter_numbers = []
    files = os.listdir("chapters")
    for file in files:
        match = re.match(r"chapter(\d+)\.txt$", file)
        if match:
            number = int(match.group(1))
            chapter_numbers.append(number)

    if chapter_numbers:
        latest_chapter = max(chapter_numbers)
    else:
        latest_chapter = 0

    print(f"当前最新章节: {latest_chapter}")
    next_chapter = latest_chapter + 1
    print(f"准备生成第 {next_chapter} 章")

    current_arc = update_arc(next_chapter)
    print(f"当前剧情阶段: {current_arc}")
    climax_state = update_climax(next_chapter)
    print(f"当前高潮状态: {climax_state}")

    recent_story = ""
    start_chapter = max(1, latest_chapter - 2)
    for i in range(start_chapter, latest_chapter + 1):
        file_path = f"chapters/chapter{i}.txt"
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                recent_story += f.read() + "\n\n"

    character_info = get_all_characters_for_prompt()

    with open("config/relationships.json", "r", encoding="utf-8") as f:
        relationship_data = json.load(f)
    relationship_info = json.dumps(relationship_data, ensure_ascii=False, indent=2)

    with open("config/emotions.json", "r", encoding="utf-8") as f:
        emotion_data = json.load(f)
    emotion_info = json.dumps(emotion_data, ensure_ascii=False, indent=2)

    with open("prompts/director.txt", "r", encoding="utf-8") as f:
        director_text = f.read()

    with open("config/world.json", "r", encoding="utf-8") as f:
        world_data = json.load(f)
    world_info = json.dumps(world_data, ensure_ascii=False, indent=2)

    os.makedirs("timeline", exist_ok=True)
    if not os.path.exists("timeline/timeline.txt"):
        open("timeline/timeline.txt", "w", encoding="utf-8").close()

    with open("timeline/timeline.txt", "r", encoding="utf-8") as f:
        timeline_text = f.read()

    with open("prompts/rules.txt", "r", encoding="utf-8") as f:
        rules_text = f.read()

    with open("prompts/foreshadowing.txt", "r", encoding="utf-8") as f:
        foreshadowing_text = f.read()

    with open("config/arcs.txt", "r", encoding="utf-8") as f:
        arc_text = f.read()

    with open("prompts/pacing.txt", "r", encoding="utf-8") as f:
        pacing_text = f.read()

    with open("prompts/cinematic.txt", "r", encoding="utf-8") as f:
        cinematic_text = f.read()

    with open("prompts/battle_rules.txt", "r", encoding="utf-8") as f:
        battle_rules_text = f.read()

    with open("prompts/style.txt", "r", encoding="utf-8") as f:
        style_text = f.read()

    summary_memory = ""
    summary_files = []
    for file in os.listdir("summaries"):
        match = re.match(r"summary(\d+)\.txt$", file)
        if match:
            number = int(match.group(1))
            summary_files.append(number)

    summary_files.sort()
    recent_summaries = summary_files[-10:]
    for num in recent_summaries:
        summary_path = f"summaries/summary{num}.txt"
        with open(summary_path, "r", encoding="utf-8") as f:
            summary_memory += f.read() + "\n\n"

    chapter_type = classify_chapter(recent_story)
    print(f"当前章节类型: {chapter_type}")
    memory_text = build_memory(chapter_type)

    rag_memories = search_memory(recent_story, top_k=3)
    rag_text = "\n\n".join(rag_memories)
    print("已检索RAG长期记忆")

    darkness_info = check_darkness()
    darkness_text = "\n".join(darkness_info)

    events = detect_events()
    event_text = "\n".join(events)

    # ===== 🔑 核心更新：动态获取当前世界的主角名 =====
    current_protagonist = get_protagonist_name()

    prompt = f"""
下面是小说记忆系统：

{memory_text}

RAG长期记忆：

{rag_text}

角色黑化状态：

{darkness_text}

自动事件：

{event_text}

当前剧情阶段：

{current_arc}

当前高潮状态：

{climax_state}

请继续创作下一章。

要求：

1. 使用第三人称
2. 保持日漫黑暗风格
3. 本章字数2000字左右
4. 标题格式：
【第X章：标题】
"""
    # ===== 💥 创世神动态注入：瞬间把所有设定文件里的占位符换成真名！ =====
    prompt = prompt.replace("{主角名}", current_protagonist)

    # ===== 🛑 终局审判：每次生成前检查是否触发大结局 =====
    from engine.ending_controller import check_ending_conditions

    is_ending, ending_type, ending_prompt = check_ending_conditions()

    if is_ending:
        print(f"\n🚨 警告：检测到世界线已触发生死终局: {ending_type}！")
        print("🚨 正在剥夺常规生成权限，强制注入大结局最高指令...")
        # 用大结局的指令覆盖掉原来的 Prompt，并且也把里面的主角名替换成真名
        prompt = ending_prompt.replace("{主角名}", current_protagonist)

    success = False
    final_story = ""

    for model_name in models:
        try:
            print(f"\n正在尝试模型: {model_name}")

            # 1. 生成正文
            response = client.chat.completions.create(
                model=model_name, messages=[{"role": "user", "content": prompt}]
            )
            story = response.choices[0].message.content
            print("⏳ 核心正文生成完毕，系统冷却 8 秒，防止 API 限流...")
            time.sleep(8)  # 强行暂停 8 秒

            # 2. 导演评价
            director_result = director_review(story, model_name)
            print("\n===== 导演评价 =====\n")
            print(director_result)
            time.sleep(5)  # 暂停 5 秒

            # 3. 角色评价
            character_result = character_review(story, model_name)
            print("\n===== 角色评价 =====\n")
            print(character_result)
            time.sleep(5)  # 暂停 5 秒

            # 4. AI 润色
            story = editor_review(story, model_name)
            print("\n===== AI润色完成 =====\n")
            time.sleep(5)  # 暂停 5 秒

            final_story = f"第 {next_chapter} 章\n\n{story}"

            save_file = f"chapters/chapter{next_chapter}.txt"
            with open(save_file, "w", encoding="utf-8") as f:
                f.write(final_story)

            add_memory(final_story, f"chapter_{next_chapter}")
            print("已写入RAG记忆库")
            print(f"\n章节已保存到 {save_file}")

            summarize_old_chapters(model_name)
            update_timeline(final_story, model_name)
            print("时间线已自动更新")
            update_emotions(final_story, model_name)
            print("心理状态已自动更新")
            update_relationships(final_story, model_name)
            print("人物关系已自动更新")
            merge_relationships()
            print("人物关系已合并")
            update_timeline(final_story, model_name)
            print("时间线已自动更新")

            # 5. 招募雷达
            print("🔍 正在扫描本章是否存在新登场的灵魂...")
            scan_and_register_new_characters(final_story, client, model_name)
            time.sleep(5)  # 收尾暂停
            # =====================================

            summary_prompt = f"""
请总结下面章节的重要内容。
要求：
- 提取关键剧情
- 提取人物变化
- 提取重要事件
- 提取伏笔
- 简洁清晰

小说内容：
{final_story}
"""
            summary_response = client.chat.completions.create(
                model=model_name, messages=[{"role": "user", "content": summary_prompt}]
            )
            summary_text = summary_response.choices[0].message.content

            character_update_prompt = f"""
            请分析下面小说章节中的人物变化。
            要求：
            - 新增人物
            - 人物死亡
            - 人物关系变化
            - 武器变化
            - 阵营变化
            使用简洁格式输出。

            小说内容：
            {final_story}
            """
            character_update_response = client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": character_update_prompt}],
            )
            character_update_text = character_update_response.choices[0].message.content

            update_file = f"memory/character_update_{next_chapter}.txt"
            os.makedirs("memory", exist_ok=True)
            with open(update_file, "w", encoding="utf-8") as f:
                f.write(character_update_text)
            print(f"人物更新建议已保存到 {update_file}")

            summary_file = f"summaries/summary{next_chapter}.txt"
            with open(summary_file, "w", encoding="utf-8") as f:
                f.write(summary_text)
            print(f"摘要已保存到 {summary_file}")

            success = True
            break

        except Exception as e:
            print(f"\n模型 {model_name} 失败")
            print("错误:", e)

    if not success:
        print("\n所有模型都无法使用")
        raise Exception("所有大模型连接均失败，请检查网络或API额度！")

    return final_story


if __name__ == "__main__":
    generate_next_chapter()
