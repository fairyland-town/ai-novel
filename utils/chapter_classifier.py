def classify_chapter(recent_story):

    text = recent_story.lower()

    # ===== 战斗章节 =====

    battle_keywords = ["战斗", "鲜血", "杀", "斩", "帝具", "爆炸"]

    # ===== 情感章节 =====

    emotion_keywords = ["沉默", "眼神", "回忆", "悲伤", "拥抱", "哭"]

    # ===== 世界观章节 =====

    world_keywords = ["帝国", "历史", "贵族", "革命军", "边境"]

    # ===== 统计 =====

    battle_score = sum(word in text for word in battle_keywords)

    emotion_score = sum(word in text for word in emotion_keywords)

    world_score = sum(word in text for word in world_keywords)

    # ===== 判断 =====

    if battle_score >= 2:
        return "battle"

    elif emotion_score >= 2:
        return "emotion"

    elif world_score >= 2:
        return "world"

    else:
        return "normal"
