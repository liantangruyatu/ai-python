import openai
from config import openai_config

# 直接使用openai库
print("Attempting to use openai library directly...")
try:
    # 配置openai
    openai.api_key = openai_config.OPENAI_API_KEY
    openai.base_url = openai_config.base_url
    
    # 尝试创建客户端
    client = openai.OpenAI(
        api_key=openai_config.OPENAI_API_KEY
    )
    print("OpenAI client created successfully!")
    
    # 尝试调用chat.completions.create
    response = client.chat.completions.create(
        model=openai_config.model,
        messages=[{"role": "user", "content": "Hello, world!"}]
    )
    print(f"Response: {response.choices[0].message.content}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
