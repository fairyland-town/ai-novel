import os
import shutil
import json


def destroy_and_rebuild():
    print("☢️ 警告：正在发动灭世洪荒，清除所有世界记忆...")

    # 1. 连根拔起：产物文件夹
    folders_to_clear = ["chapters", "summaries", "memory", "rag_database"]
    for folder in folders_to_clear:
        if os.path.exists(folder):
            shutil.rmtree(folder)
        os.makedirs(folder, exist_ok=True)

    # 2. 格式化为空白的文本（注意这里加上了你根目录下的各种 update 日志）
    files_to_empty = [
        "timeline/timeline.txt",
        "logs/emotions_updates.txt",
        "logs/relationship_updates.txt",
        "state/climax_state.txt",
    ]
    for file_path in files_to_empty:
        if os.path.exists(file_path):
            with open(file_path, "w", encoding="utf-8") as f:
                f.write("")

    # 3. 拨回原点：章节进度计数器
    if os.path.exists("state/current_arc.txt"):
        with open("state/current_arc.txt", "w", encoding="utf-8") as f:
            f.write("0")  # 或 1，看你的逻辑

    # 4. 物理超度：动态记忆 JSON（注意这里加上了你根目录的 character_states）
    json_files_to_format = [
        "config/relationships.json",
        "config/emotions.json",
        "state/character_states.json",
    ]
    for j_file in json_files_to_format:
        if os.path.exists(j_file):
            with open(j_file, "w", encoding="utf-8") as f:
                json.dump({}, f, ensure_ascii=False, indent=2)

    # 5. 顺手删掉生成的 HTML 关系图
    if os.path.exists("relationship_graph.html"):
        os.remove("relationship_graph.html")

    print("-" * 40)
    print("✨ 溯光引擎已重置，纯净度 100%！")


if __name__ == "__main__":
    confirm = input("❗ 确定要毁灭世界吗？(输入 yes 确认): ")
    if confirm.lower() == "yes":
        destroy_and_rebuild()
