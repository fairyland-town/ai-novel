import plotly.express as px
import streamlit as st
import streamlit.components.v1 as components
from utils.graph_renderer import generate_relationship_graph

import sqlite3
import pandas as pd
from main import generate_next_chapter
from engine.ending_controller import check_ending_conditions  # 引入终局裁判所

# ===== 页面基础设置 =====
st.set_page_config(
    page_title="AI世界模拟器", layout="wide", initial_sidebar_state="expanded"
)

# ===== 侧边栏导航 =====
with st.sidebar:
    st.title("⚙️ 创世神控制台")
    st.markdown("---")
    page = st.radio("导航菜单", ["👁️‍🗨️ 世界监控室", "✍️ 命运织机 (生成器)"])
    st.markdown("---")
    st.caption("当前引擎: SambaNova 120B")


# ===== 通用函数：获取数据库数据 =====
def load_character_data():
    conn = sqlite3.connect("database/world_state.db")
    df = pd.read_sql_query("SELECT * FROM characters", conn)
    conn.close()

    column_mapping = {
        "id": "序号",
        "name": "姓名",
        "role_type": "角色定位",
        "sanity": "理智(Sanity)",
        "anger": "愤怒(Anger)",
        "fatigue": "疲劳(Fatigue)",
        "hatred": "仇恨(Hatred)",
        "trust": "信任(Trust)",
        "darkness_value": "黑化值(Darkness)",
        "is_alive": "存活状态",
        "last_updated": "最后更新时间",
    }
    df_chinese = df.rename(columns=column_mapping)
    if "存活状态" in df_chinese.columns:
        df_chinese["存活状态"] = df_chinese["存活状态"].apply(
            lambda x: "🟢 存活" if x == 1 else "💀 死亡"
        )
    return df_chinese


# ==========================================
# 页面 1：世界监控室
# ==========================================
if page == "👁️‍🗨️ 世界监控室":
    st.title("👁️‍🗨️ AI世界模拟器 - 状态监控")
    st.markdown("这里实时反映着角色们在黑暗世界中的心理防线。")

    try:
        df = load_character_data()
        st.subheader("📊 核心心理指标雷达")
        if not df.empty:
            # 使用更高级的 Plotly 绘制分组柱状图
            fig = px.bar(
                df,
                x="姓名",
                y=["理智(Sanity)", "仇恨(Hatred)", "黑化值(Darkness)"],
                barmode="group",  # 让三个数值并排显示，对比更清晰
                color_discrete_sequence=[
                    "#3b82f6",
                    "#ef4444",
                    "#10b981",
                ],  # 蓝、红、绿配色
            )
            # 关键指令：强行把 X 轴文字角度设为 0 (完全水平)
            fig.update_layout(xaxis_tickangle=0, legend_title_text="数值类型")

            # 在网页上展示
            st.plotly_chart(fig, use_container_width=True)

            # ===== 新增：动态人物关系网 =====
        st.markdown("---")
        st.subheader("🕸️ 势力与羁绊关系网")
        st.caption(
            "🔴 红线代表敌对与仇恨 | 🟢 绿线代表信任与羁绊 | 鼠标悬浮查看详细情感，支持拖拽节点"
        )

        # 调用我们刚写的画图工具
        graph_path = generate_relationship_graph()

        if graph_path:
            # 读取生成的 HTML 文件，并内嵌到 Streamlit 网页里
            with open(graph_path, "r", encoding="utf-8") as f:
                html_content = f.read()
            components.html(html_content, height=520)
        else:
            st.info(
                "尚未发现有效的人物关系数据 (config/relationships.json 缺失或为空)。"
            )

        st.subheader("👥 底层状态机数据")
        st.dataframe(df, use_container_width=True)
    except Exception:
        st.warning("⚠️ 无法读取数据库，请确认是否已运行建表和导入脚本。")

    if st.button("🔄 手动刷新世界状态"):
        st.rerun()

# ==========================================
# 页面 2：命运织机 (大结局封锁版)
# ==========================================
elif page == "✍️ 命运织机 (生成器)":
    st.title("✍️ 命运织机")

    # 每次打开这页，先问问裁判所，世界结束了没？
    is_ending, ending_type, _ = check_ending_conditions()

    if is_ending:
        # 如果已经触发了结局，展示金色封印！
        st.markdown("---")
        st.error(f"### 🌟 本纪元小说已达成史诗终局：【{ending_type}】")
        st.markdown("命运之轮已停止转动。世界状态已永久封印，无法继续干涉。")
        st.button("✨ 全书完 (生成器已锁死)", disabled=True, use_container_width=True)
        st.markdown("---")
        st.info(
            "💡 提示：如需开启新纪元，请在终端执行 `python tools/reset_world.py` 毁灭当前世界并重新导入初始数据。"
        )

    else:
        # 如果还没完结，正常显示生成按钮
        st.markdown("点击下方按钮，驱使 AI 引擎为你推演这个残酷世界的下一步走向。")
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            generate_btn = st.button(
                "⚡ 强制命运齿轮转动 (生成下一章)",
                use_container_width=True,
                type="primary",
            )

        st.markdown("---")

        if generate_btn:
            with st.spinner(
                "🔮 AI正在深渊中为你编织命运的纺线，请耐心等待 (约需 1-2 分钟)..."
            ):
                try:
                    new_story = generate_next_chapter()
                    st.success("✅ 新章节生成完毕！底层状态机已自动更新。")
                    st.markdown("### 📜 最新卷宗")
                    st.info(new_story)

                    # 生成完一章后，立刻再查一次是不是刚好这章触发了结局！
                    check_again, _, _ = check_ending_conditions()
                    if check_again:
                        st.rerun()  # 强制刷新网页，弹出金色封印！

                except Exception as e:
                    st.error(f"❌ 生成过程中世界线发生崩溃，报错信息：\n{e}")
