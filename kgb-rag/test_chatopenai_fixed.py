from langchain_openai.chat_models import ChatOpenAI
from config import openai_config
import os

# 清除所有代理环境变量
if 'HTTPS_PROXY' in os.environ:
    del os.environ['HTTPS_PROXY']
if 'HTTP_PROXY' in os.environ:
    del os.environ['HTTP_PROXY']
if 'http_proxy' in os.environ:
    del os.environ['http_proxy']
if 'https_proxy' in os.environ:
    del os.environ['https_proxy']

# 尝试初始化ChatOpenAI
print("Attempting to initialize ChatOpenAI...")
try:
    llm = ChatOpenAI(
        api_key=openai_config.OPENAI_API_KEY,
        model=openai_config.model
    )
    print("ChatOpenAI initialized successfully!")
    
    # 尝试调用invoke方法
    result = llm.invoke("Hello, world!")
    print(f"Invoke result: {result}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
