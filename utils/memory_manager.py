import os


def load_file(path):

    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    return ""


def build_memory(chapter_type="normal"):

    memory = ""

    # ===== 永久核心 =====

    memory += load_file("prompts/style.txt")
    memory += "\n\n"

    memory += load_file("prompts/rules.txt")
    memory += "\n\n"

    memory += load_file("prompts/director.txt")
    memory += "\n\n"

    # ===== 根据章节类型动态加载 =====

    if chapter_type == "battle":
        memory += load_file("prompts/battle_rules.txt")
        memory += "\n\n"

        memory += load_file("prompts/cinematic.txt")
        memory += "\n\n"

    elif chapter_type == "emotion":
        memory += load_file("prompts/pacing.txt")
        memory += "\n\n"

    elif chapter_type == "world":
        memory += load_file("config/world.json")
        memory += "\n\n"

        memory += load_file("timeline/timeline.txt")
        memory += "\n\n"

    # ===== 永久角色记忆 =====

    memory += load_file("config/characters.json")
    memory += "\n\n"

    memory += load_file("config/relationships.json")
    memory += "\n\n"

    memory += load_file("config/emotions.json")
    memory += "\n\n"

    # ===== 最近章节 =====

    if os.path.exists("chapters"):
        files = sorted(os.listdir("chapters"))

        recent_files = files[-3:]

        for file in recent_files:
            path = f"chapters/{file}"

            memory += load_file(path)
            memory += "\n\n"

    return memory
