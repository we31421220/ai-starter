import os
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

# 读取 GOOGLE_API_KEY
api_key = os.getenv("GOOGLE_API_KEY")

# 验证
if api_key and api_key.startswith("AIza"):
    print("✅ Google Gemini API Key 已成功加载！")
    print(f"密钥前8位: {api_key[:8]}...")
else:
    print("❌ 未找到有效的 GOOGLE_API_KEY，请检查 .env 文件")
    print("   - 确保 .env 在项目根目录")
    print("   - 确保变量名为 GOOGLE_API_KEY")
    print("   - 确保密钥以 'AIza' 开头")