import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. 强行让系统读取根目录下的 .env 文件
load_dotenv()

# 2. 从环境变量中安全提取通用的配置
api_key = os.getenv("ACTIVE_LLM_API_KEY")
base_url = os.getenv("ACTIVE_LLM_BASE_URL")
models_raw = os.getenv("ACTIVE_LLM_MODELS", "")

# 防呆机制：如果有人忘记配 .env，直接亮红灯报错
if not api_key or not base_url:
    raise ValueError(
        "⚠️ 🔴 致命错误：未在根目录的 .env 文件中检测到有效的 ACTIVE_LLM_API_KEY 或 ACTIVE_LLM_BASE_URL！"
    )

# 3. 自动化解析：把 .env 里的逗号字符串自动切成 Python 数组
# 比如 "deepseek-chat,deepseek-reasoner" -> ["deepseek-chat", "deepseek-reasoner"]
models = [m.strip() for m in models_raw.split(",") if m.strip()]

# 4. 初始化全剧组唯一的、安全的客户端
client = OpenAI(api_key=api_key, base_url=base_url)

# =======================================================
# 🛡️ 全局拦截器：强行给所有大模型请求加装“物理刹车”
# =======================================================

# 1. 把原装的发射按钮先存起来
original_create = client.chat.completions.create


# 2. 造一个带刹车的新按钮
def create_with_limit(*args, **kwargs):
    # 如果别的代码里没有设置 max_tokens，我们就强制给它塞进去 4000！
    if "max_tokens" not in kwargs:
        kwargs["max_tokens"] = 4000

    # 带着刹车参数，按下原装的发射按钮
    return original_create(*args, **kwargs)


# 3. 狸猫换太子：把全系统所有的发射按钮，偷偷替换成我们这个带刹车的！
client.chat.completions.create = create_with_limit
