import os


# ===== 获取高潮状态 =====


def get_climax_state():

    if not os.path.exists("state/climax_state.txt"):
        with open("state/climax_state.txt", "w", encoding="utf-8") as f:
            f.write("平稳")

    with open("state/climax_state.txt", "r", encoding="utf-8") as f:
        return f.read()


# ===== 更新高潮节奏 =====


def update_climax(chapter_number):

    # ===== 大高潮 =====

    if chapter_number % 15 == 0:
        state = "大高潮"

    # ===== 中高潮 =====

    elif chapter_number % 7 == 0:
        state = "中高潮"

    # ===== 压抑章节 =====

    elif chapter_number % 5 == 0:
        state = "压抑"

    else:
        state = "平稳"

    with open("state/climax_state.txt", "w", encoding="utf-8") as f:
        f.write(state)

    return state
