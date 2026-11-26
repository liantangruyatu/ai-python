import openai
from config import openai_config
import os
import sys

# 打印所有openai相关的环境变量
print("OpenAI-related environment variables:")
for key, value in os.environ.items():
    if 'openai' in key.lower() or 'proxy' in key.lower():
        print(f"  {key}: {value}")

# 检查是否有http_proxy或https_proxy环境变量
print(f"\nHTTPS_PROXY: {os.environ.get('HTTPS_PROXY')}")
print(f"HTTP_PROXY: {os.environ.get('HTTP_PROXY')}")
print(f"http_proxy: {os.environ.get('http_proxy')}")
print(f"https_proxy: {os.environ.get('https_proxy')}")

# 尝试直接使用openai库，不设置任何代理
print("\nAttempting to use openai library with explicit no proxy...")
try:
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
    client = openai.OpenAI(
        api_key=openai_config.OPENAI_API_KEY,
        base_url=openai_config.base_url,
        proxies=None  # 明确指定不使用代理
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
