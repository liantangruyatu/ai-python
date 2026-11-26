from langchain_openai.chat_models import ChatOpenAI
from config import openai_config

# 尝试直接初始化ChatOpenAI
print("Attempting to initialize ChatOpenAI...")
try:
    # 只传递必要的参数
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
