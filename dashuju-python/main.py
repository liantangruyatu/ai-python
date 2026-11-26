# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。


rows = range(1,10)
for row in rows:
    for column in range(1,row+1):
        print("%d*%d=%d\t"%(row,column,row*column))

    print("")
# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
