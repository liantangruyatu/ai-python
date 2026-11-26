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

# 配置openai使用DMXapi
print("Testing DMXapi connection...")
try:
    # 尝试使用完整的API端点格式
    client = openai.OpenAI(
        api_key=openai_config.OPENAI_API_KEY,
        base_url=openai_config.base_url + "/v1"  # 添加/v1后缀
    )
    
    print("OpenAI client created successfully!")
    print(f"Using API key: {openai_config.OPENAI_API_KEY}")
    print(f"Using base URL: {openai_config.base_url}")
    
    # 尝试调用chat.completions.create
    print("\nAttempting API call...")
    response = client.chat.completions.create(
        model=openai_config.model,
        messages=[{"role": "user", "content": "Hello, world!"}],
        timeout=10  # 设置10秒超时
    )
    
    print(f"API call successful!")
    print(f"Response type: {type(response)}")
    print(f"Response content: {response}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
