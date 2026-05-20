from state.character_state import get_character_states


# ===== 检查角色黑化 =====


def check_darkness():

    states = get_character_states()

    result = []

    for name, data in states.items():
        sanity = data.get("sanity", 100)

        anger = data.get("anger", 0)

        hatred = data.get("hatred", {})

        empire_hatred = hatred.get("帝国", 0)

        # ===== 轻度黑化 =====

        if sanity < 70:
            result.append(f"{name}开始变得压抑。")

        # ===== 中度黑化 =====

        if sanity < 50:
            result.append(f"{name}开始失去对正义的信任。")

        # ===== 重度黑化 =====

        if sanity < 30:
            result.append(f"{name}开始逐渐黑化。")

        # ===== 暴走 =====

        if anger > 80:
            result.append(f"{name}情绪接近失控。")

        # ===== 极端仇恨 =====

        if empire_hatred > 90:
            result.append(f"{name}对帝国的仇恨已经达到极限。")

    return result
