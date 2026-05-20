from engine.llm_client import client, models
import os


def summarize_old_chapters(model_name):

    if not os.path.exists("chapters"):
        return

    files = sorted(os.listdir("chapters"))

    # ===== 超过20章开始压缩 =====

    if len(files) < 20:
        return

    old_files = files[:10]

    story_text = ""

    for file in old_files:
        path = f"chapters/{file}"

        with open(path, "r", encoding="utf-8") as f:
            story_text += f.read()
            story_text += "\n\n"

    prompt = f"""
请总结下面小说剧情。

要求：

1. 保留重要事件
2. 保留人物成长
3. 保留关系变化
4. 保留伏笔
5. 控制在2000字以内

小说内容：

{story_text}
"""

    response = client.chat.completions.create(
        model=model_name, messages=[{"role": "user", "content": prompt}]
    )

    summary = response.choices[0].message.content

    os.makedirs("memory_archive", exist_ok=True)

    archive_path = "memory_archive/archive_1.txt"

    with open(archive_path, "w", encoding="utf-8") as f:
        f.write(summary)

    # ===== 删除旧章节 =====

    for file in old_files:
        os.remove(f"chapters/{file}")

    print("旧章节已压缩归档")
