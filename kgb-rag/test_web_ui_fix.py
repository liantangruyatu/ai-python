import api

# 测试领域切换功能
print("测试领域切换功能：")

# 初始领域应该是general
print("初始领域：general")

# 切换到军事医学领域
api.change_domain("military_medicine")
print("切换到军事医学领域")

# 切换回通用领域
api.change_domain("general")
print("切换回通用领域")

# 测试模型切换
print("\n测试模型切换功能：")
api.change_model("gpt-4o")
print("切换到gpt-4o模型")

# 测试聊天功能
print("\n测试聊天功能：")
result = api.chat("你好")
print("聊天结果：", result)

print("\n所有测试完成！")
