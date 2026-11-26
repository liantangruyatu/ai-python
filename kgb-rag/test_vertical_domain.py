# -*- coding: utf-8 -*-
"""
测试垂直领域功能的脚本
"""

from KGB_RAG import KGB_RAG

def main():
    # 初始化KGB_RAG实例，默认使用通用领域
    kgb_rag = KGB_RAG(domain='general')
    print("=== 通用领域测试 ===")
    print(f"当前领域: {kgb_rag.domain}")
    
    # 测试通用领域的问答功能
    try:
        query = "什么是人工智能？"
        print(f"\n用户提问: {query}")
        response = kgb_rag.chat(query, stream='no')
        print(f"AI回答: {response}")
    except Exception as e:
        print(f"通用领域问答测试失败: {e}")
    
    # 切换到军事医学领域
    print("\n=== 切换到军事医学领域 ===")
    try:
        kgb_rag.change_domain('military_medicine')
        print(f"当前领域: {kgb_rag.domain}")
    except Exception as e:
        print(f"领域切换失败: {e}")
    
    # 测试军事医学领域的问答功能
    print("\n=== 军事医学领域测试 ===")
    try:
        query = "什么是战伤？"
        print(f"\n用户提问: {query}")
        response = kgb_rag.chat(query, stream='no')
        print(f"AI回答: {response}")
        
        # 测试军事医学领域的上下文理解
        query = "它有哪些类型？"
        print(f"\n用户提问: {query}")
        response = kgb_rag.chat(query, stream='no')
        print(f"AI回答: {response}")
    except Exception as e:
        print(f"军事医学领域问答测试失败: {e}")
    
    # 再次切换到通用领域，验证切换功能的正确性
    print("\n=== 再次切换到通用领域 ===")
    try:
        kgb_rag.change_domain('general')
        print(f"当前领域: {kgb_rag.domain}")
        
        # 测试通用领域的问答功能
        query = "什么是机器学习？"
        print(f"\n用户提问: {query}")
        response = kgb_rag.chat(query, stream='no')
        print(f"AI回答: {response}")
    except Exception as e:
        print(f"通用领域问答测试失败: {e}")

if __name__ == "__main__":
    main()