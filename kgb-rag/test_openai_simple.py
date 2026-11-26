import openai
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

# 配置openai
print("Attempting to use openai library with minimal configuration...")
try:
    # 只传递必要的参数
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
