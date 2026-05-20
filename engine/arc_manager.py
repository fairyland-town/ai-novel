import os


# ===== 获取当前剧情阶段 =====


def get_current_arc():

    if not os.path.exists("state/current_arc.txt"):
        with open("state/current_arc.txt", "w", encoding="utf-8") as f:
            f.write("第一阶段：压抑与铺垫")

    with open("state/current_arc.txt", "r", encoding="utf-8") as f:
        return f.read()


# ===== 自动推进剧情阶段 =====


def update_arc(chapter_count):

    if chapter_count >= 50:
        arc = "第六阶段：最终高潮"

    elif chapter_count >= 40:
        arc = "第五阶段：战争全面爆发"

    elif chapter_count >= 30:
        arc = "第四阶段：主角崩坏"

    elif chapter_count >= 20:
        arc = "第三阶段：帝都黑暗暴露"

    elif chapter_count >= 10:
        arc = "第二阶段：革命军登场"

    else:
        arc = "第一阶段：压抑与铺垫"

    with open("state/current_arc.txt", "w", encoding="utf-8") as f:
        f.write(arc)

    return arc
