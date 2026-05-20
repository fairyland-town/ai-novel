from state.character_state import get_character_states


# ===== 自动事件检测 =====


def detect_events():

    states = get_character_states()

    events = []

    for name, data in states.items():
        sanity = data.get("sanity", 100)

        anger = data.get("anger", 0)

        fatigue = data.get("fatigue", 0)

        # ===== 精神崩溃 =====

        if sanity < 20:
            events.append(f"{name}可能出现精神崩溃剧情。")

        # ===== 暴怒 =====

        if anger > 85:
            events.append(f"{name}可能出现失控暴走剧情。")

        # ===== 重伤 =====

        if fatigue > 90:
            events.append(f"{name}可能出现重伤剧情。")

    return events
