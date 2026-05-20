from engine.llm_client import client, models

# ===== 导演AI =====


def director_review(story, model_name):

    prompt = f"""
你是一位顶级的哥特蒸汽朋克小说白金作家。请根据导演和角色的评价，对下面的小说草稿进行最终定稿润色。
    
    【🔴 最高死命令】
    1. 必须有标题：在正文的第一行，必须生成一个符合本章内容的霸气标题，格式为：【第X章：标题名称】。
    2. 纯净输出：你必须直接输出小说正文！绝不允许包含任何解释、点评、汇报工作、或是“好的，以下是优化版本”等任何废话！
    3. 严禁出现占位符：确保正文中所有的人物都是真实名字（如罗文、席恩），绝对不能出现“{{主角名}}”或“【配角】”。
    【🔴 节奏与字数死命令】
    本章的内容必须极其紧凑！严格控制在 2500 到 3000 字之间。不要过度展开无关的景物描写，推进核心剧情即可。
    草稿内容：
    {story}
"""

    response = client.chat.completions.create(
        model=model_name, messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


# ===== 角色AI =====


def character_review(story, model_name):

    prompt = f"""
你是角色监督。

请检查：

1. 是否人物OOC
2. 人物情绪是否合理
3. 人物互动是否自然

剧情：

{story}
"""

    response = client.chat.completions.create(
        model=model_name, messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


# ===== 润色AI =====


def editor_review(story, model_name):

    prompt = f"""
请优化下面小说文笔。

要求：

1. 字数严格限制：最终输出的正文必须控制在 2500字 到 3000字 左右！严禁无意义的啰嗦、重复描写和空洞的排比句。如果剧情已经写完，立刻干脆利落地结束本章！
2. 增强画面感
3. 增强情绪描写
4. 保持原剧情

小说内容：

{story}
"""

    response = client.chat.completions.create(
        model=model_name, messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


# ===== 多版本生成 =====


def generate_variants(prompt, model_name):

    variants = []

    styles = ["黑暗压抑风格", "强烈战斗演出风格", "强化人物情绪风格"]

    for style in styles:
        full_prompt = f"""
请使用{style}创作。

{prompt}
"""

        response = client.chat.completions.create(
            model=model_name, messages=[{"role": "user", "content": full_prompt}]
        )

        story = response.choices[0].message.content

        variants.append(story)

    return variants


# ===== AI选择最佳版本 =====


def choose_best_variant(variants, model_name):

    combined = ""

    for i, text in enumerate(variants):
        combined += f"\n\n===== 版本{i + 1} =====\n\n"

        combined += text

        prompt = f"""
    你是专业动漫小说总导演。

    请从下面多个版本中。

    选择质量最高的版本。

    评判标准：

    1. 剧情质量
    2. 人物表现
    3. 情绪感染力
    4. 动漫感
    5. 战斗演出
    6. 文笔

    最后只输出：

    最佳版本编号

    例如：

    1
    """

    prompt += combined

    response = client.chat.completions.create(
        model=model_name, messages=[{"role": "user", "content": prompt}]
    )

    result = response.choices[0].message.content.strip()

    try:
        index = int(result) - 1

        return variants[index]

    except:
        return variants[0]


# ===== AI融合多个版本 =====


def merge_variants(variants, model_name):

    combined = ""

    for i, text in enumerate(variants):
        combined += f"\n\n===== 版本{i + 1} =====\n\n"

        combined += text

    prompt = f"""
你是顶级动漫小说总编辑。

请融合下面多个版本的优点。

要求：

1. 保留最佳剧情
2. 保留最佳战斗
3. 保留最佳情绪描写
4. 保留最佳对白
5. 保持逻辑流畅
6. 保持统一文风
7. 生成最终完整版章节

多个版本：

{combined}
"""

    response = client.chat.completions.create(
        model=model_name, messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
