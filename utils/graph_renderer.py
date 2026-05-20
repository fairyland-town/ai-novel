import json
import os
from pyvis.network import Network


def generate_relationship_graph():
    """
    读取 relationships.json，生成一个酷炫的 3D 动态关系网 HTML 文件。
    返回生成的文件路径。
    """
    json_path = "config/relationships.json"
    html_path = "relationship_graph.html"

    # 如果还没有关系文件，就先不画
    if not os.path.exists(json_path):
        return None

    try:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        return None

    # 初始化一张纯黑科技风的画布
    net = Network(
        height="500px",
        width="100%",
        bgcolor="#0e1117",
        font_color="white",
        directed=True,
    )

    nodes = set()
    # 遍历你的 JSON，把人和关系塞进去
    for source, targets in data.items():
        if source not in nodes:
            net.add_node(source, label=source, title=source, color="#3b82f6", size=25)
            nodes.add(source)

        for target, details in targets.items():
            if target not in nodes:
                net.add_node(
                    target, label=target, title=target, color="#3b82f6", size=25
                )
                nodes.add(target)

            # 解析关系数据
            rel_text = details.get("关系", "未知")
            hatred = details.get("仇恨", 0)
            trust = details.get("信任度", 0)

            # 智能配色系统：仇恨高是红线，信任高是绿线，普通是灰线
            edge_color = "#4b5563"
            if hatred >= 50:
                edge_color = "#ef4444"  # 红色：敌对/仇恨
            elif trust >= 50:
                edge_color = "#10b981"  # 绿色：信任/羁绊

            # 鼠标悬浮时显示的详细信息卡片
            hover_title = f"关系: {rel_text}"
            if hatred > 0:
                hover_title += f"\n仇恨: {hatred}"
            if trust > 0:
                hover_title += f"\n信任: {trust}"
            if "情感" in details:
                hover_title += f"\n情感: {details['情感']}"

            # 画出这根线
            net.add_edge(
                source, target, title=hover_title, color=edge_color, label=rel_text
            )

    # 开启物理引擎，让节点互相排斥，像真的蜘蛛网一样有弹性
    net.repulsion(node_distance=200, spring_length=200)

    # 存为网页文件
    net.save_graph(html_path)
    return html_path
