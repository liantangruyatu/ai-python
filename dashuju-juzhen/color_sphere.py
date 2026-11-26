import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.font_manager as fm

# 设置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

def create_color_sphere():
    # 创建球体的参数化坐标
    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(0, np.pi, 100)
    
    # 球体参数方程
    x = np.outer(np.cos(u), np.sin(v))
    y = np.outer(np.sin(u), np.sin(v))
    z = np.outer(np.ones(np.size(u)), np.cos(v))
    
    # 创建颜色映射（基于球体表面的位置）
    colors = np.sqrt(x**2 + y**2 + z**2)
    
    # 创建图形
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # 绘制彩色球体
    ax.plot_surface(x, y, z, facecolors=cm.viridis(colors), alpha=0.8)
    
    # 设置坐标轴
    ax.set_xlabel('X轴')
    ax.set_ylabel('Y轴')
    ax.set_zlabel('Z轴')
    ax.set_title('彩色球体')
    
    # 设置坐标轴范围
    ax.set_xlim([-1, 1])
    ax.set_ylim([-1, 1])
    ax.set_zlim([-1, 1])
    
    # 隐藏坐标轴刻度
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    
    # 显示图形
    plt.tight_layout()
    plt.show()

def create_rainbow_sphere():
    # 创建球体的参数化坐标
    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(0, np.pi, 100)
    
    # 球体参数方程
    x = np.outer(np.cos(u), np.sin(v))
    y = np.outer(np.sin(u), np.sin(v))
    z = np.outer(np.ones(np.size(u)), np.cos(v))
    
    # 创建彩虹色映射（基于角度）
    colors = np.arctan2(y, x)
    colors = (colors - colors.min()) / (colors.max() - colors.min())
    
    # 创建图形
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # 绘制彩虹色球体
    ax.plot_surface(x, y, z, facecolors=cm.rainbow(colors), alpha=0.9)
    
    # 设置坐标轴
    ax.set_xlabel('X轴')
    ax.set_ylabel('Y轴')
    ax.set_zlabel('Z轴')
    ax.set_title('彩虹色球体')
    
    # 设置坐标轴范围
    ax.set_xlim([-1, 1])
    ax.set_ylim([-1, 1])
    ax.set_zlim([-1, 1])
    
    # 隐藏坐标轴刻度
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    
    # 显示图形
    plt.tight_layout()
    plt.show()

def create_gradient_sphere():
    # 创建球体的参数化坐标
    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(0, np.pi, 100)
    
    # 球体参数方程
    x = np.outer(np.cos(u), np.sin(v))
    y = np.outer(np.sin(u), np.sin(v))
    z = np.outer(np.ones(np.size(u)), np.cos(v))
    
    # 创建渐变颜色（基于z坐标）
    colors = (z - z.min()) / (z.max() - z.min())
    
    # 创建图形
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # 绘制渐变球体
    ax.plot_surface(x, y, z, facecolors=cm.plasma(colors), alpha=0.85)
    
    # 设置坐标轴
    ax.set_xlabel('X轴')
    ax.set_ylabel('Y轴')
    ax.set_zlabel('Z轴')
    ax.set_title('渐变球体')
    
    # 设置坐标轴范围
    ax.set_xlim([-1, 1])
    ax.set_ylim([-1, 1])
    ax.set_zlim([-1, 1])
    
    # 隐藏坐标轴刻度
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    
    # 显示图形
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    print("正在创建彩色球体...")
    
    # 创建第一种彩色球体
    create_color_sphere()
    
    # 创建第二种彩虹色球体
    create_rainbow_sphere()
    
    # 创建第三种渐变球体
    create_gradient_sphere()
    
    print("所有球体创建完成！")