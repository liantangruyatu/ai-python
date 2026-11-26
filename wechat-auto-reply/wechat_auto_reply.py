import itchat
import time

# 监控的群名称
group_name = '楼士排班群'

# 注册群消息处理函数
@itchat.msg_register(itchat.content.TEXT, isGroupChat=True)
def group_msg_handler(msg):
    try:
        # 获取群名称
        chat_room_name = msg['User']['NickName']
        
        # 检查是否是目标群
        if chat_room_name == group_name:
            # 获取消息内容
            content = msg['Content']
            
            # 检查消息是否包含@所有人 明天中午或@所有人 晚上
            if ('@所有人 明天中午' in content) or ('@所有人 晚上' in content):
                # 发送数字3
                itchat.send('3', toUserName=msg['FromUserName'])
                print(f"已发送回复: 3 到群: {group_name}")
    except Exception as e:
        print(f"处理消息时出错: {e}")

if __name__ == '__main__':
    print("微信消息监控已启动...")
    print(f"正在监控群: {group_name}")
    
    # 尝试登录微信，添加重试机制
    max_attempts = 3
    attempts = 0
    
    while attempts < max_attempts:
        try:
            print(f"尝试登录微信 ({attempts+1}/{max_attempts})...")
            # 登录微信，使用命令行二维码
            itchat.auto_login(hotReload=True, enableCmdQR=2, loginCallback=lambda:
                print("\n======================================\n" +
                      "登录成功！微信消息监控已启动\n" +
                      "======================================\n" +
                      f"正在监控群: {group_name}\n" +
                      "当检测到 '@所有人 明天中午' 或 '@所有人 晚上' 时，会自动发送数字 '3'\n" +
                      "======================================\n"))
            break
        except Exception as e:
            print(f"登录失败: {e}")
            attempts += 1
            if attempts < max_attempts:
                print("5秒后重试...")
                time.sleep(5)
            else:
                print("登录失败，已达到最大重试次数")
                exit(1)
    
    # 开始运行
    print("开始监控群消息...")
    try:
        itchat.run()
    except KeyboardInterrupt:
        print("脚本已手动停止")
    except Exception as e:
        print(f"运行时出错: {e}")
