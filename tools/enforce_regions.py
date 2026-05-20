import os
import shutil

# =======================================================
# 📑 核心定义：四大区域的铁律映射表 (系统自己记住，不用你记)
# =======================================================
# 键是【目标文件夹】，值是【属于该区域的文件名列表】
FOUR_REGIONS_MAP = {
    "config": [
        "arcs.txt",
        "PROJECT_CONTEXT.txt",
        "world.json",
        "characters.json",
        "relationships.json",
        "emotions.json",
    ],
    "state": ["current_arc.txt", "character_states.json", "climax_state.txt"],
    "logs": ["emotions_updates.txt", "relationship_updates.txt"],
}


# 自动生成代码重构所需的替换字典
def generate_replacements():
    replacements = {}
    for folder, files in FOUR_REGIONS_MAP.items():
        for file in files:
            # 无论代码里写的是单引号还是双引号，全部精准捕捉
            old_double = f'"{file}"'
            new_double = f'"{folder}/{file}"'
            old_single = f"'{file}'"
            new_single = f"'{folder}/{file}'"

            replacements[old_double] = new_double
            replacements[old_single] = new_single
    return replacements


def clear_and_organize():
    print("🌌 正在启动【四大区域铁腕管理器】...")

    # 1. 自动物理搬家：强行归位所有零散文件
    print("\n[步骤 1/2] 正在强制规范物理文件布局...")

    # 确保核心文件夹存在
    for folder in FOUR_REGIONS_MAP.keys():
        os.makedirs(folder, exist_ok=True)

    move_count = 0
    # 扫描根目录和当前所有角落，只要发现属于清单的文件没在对的地方，立刻抓回正确的文件夹
    for folder, files in FOUR_REGIONS_MAP.items():
        for file in files:
            target_path = os.path.join(folder, file)

            # 如果它散落在根目录，抓走！
            if os.path.exists(file):
                shutil.move(file, target_path)
                print(f"  📥 [归位] 发现散落文件，已移入 -> {target_path}")
                move_count += 1

    if move_count == 0:
        print("  ✨ 检查完毕：所有物理文件均已在四大区域的正确位置，无需移动。")

    # 2. 自动修复路径：全盘扫描 py 代码，强制对齐
    print("\n[步骤 2/2] 正在强行重构所有 Python 代码路径...")
    replacements = generate_replacements()

    exclude_dirs = {
        ".git",
        "__pycache__",
        "lib",
        "rag_database",
        "assets",
        "chapters",
        "summaries",
        "memory",
    }
    fix_count = 0

    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for file in files:
            if file.endswith(".py"):
                # 跳过管理器自身，防止套娃
                if "enforce_regions.py" in file:
                    continue

                file_path = os.path.join(root, file)
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()
                except:
                    continue

                updated = False
                # 拿代码内容和替换字典进行全量碰撞
                for old_str, new_str in replacements.items():
                    if old_str in content:
                        content = content.replace(old_str, new_str)
                        updated = True

                if updated:
                    with open(file_path, "w", encoding="utf-8") as f:
                        f.write(content)
                    print(f"  🔧 [重构] 已自动修复代码文件: {file_path}")
                    fix_count += 1

    print("\n" + "=" * 40)
    print(f"🎉 铁腕整顿完成！")
    print(f"  - 物理归位文件数: {move_count} 个")
    print(f"  - 自动重构代码数: {fix_count} 个")
    print("✨ 以后不管项目怎么乱，随时运行本脚本，一秒恢复企业级清爽架构！")


if __name__ == "__main__":
    clear_and_organize()
