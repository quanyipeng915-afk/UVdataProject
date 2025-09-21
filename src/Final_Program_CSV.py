import pygame
import sys
import os
import pandas as pd
import numpy as np
from datetime import datetime

# 初始化Pygame
pygame.init()

# 设置窗口尺寸
WIDTH, HEIGHT = 568, 760
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("UV Index Data Visualization")

# 定义资源路径
current_dir = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(current_dir, "assets")
DATA_DIR = os.path.join(current_dir, "uv_data")

# 确保目录存在
os.makedirs(ASSETS_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

# 加载图像资源函数
def load_image(path, scale=4):
    """加载图像并可选缩放"""
    try:
        if not os.path.exists(path):
            print(f"文件不存在: {path}")
            placeholder = pygame.Surface((100, 100), pygame.SRCALPHA)
            pygame.draw.rect(placeholder, (255, 0, 255), (0, 0, 100, 100))
            return placeholder
            
        image = pygame.image.load(path).convert_alpha()
        if scale != 1:
            new_size = (image.get_width() * scale, image.get_height() * scale)
            image = pygame.transform.scale(image, new_size)
        print(f"成功加载图像: {path}, 尺寸: {image.get_size()}")
        return image
    except pygame.error as e:
        print(f"无法加载图像: {path}")
        print(f"错误: {e}")
        placeholder = pygame.Surface((100, 100), pygame.SRCALPHA)
        pygame.draw.rect(placeholder, (255, 0, 255), (0, 0, 100, 100))
        return placeholder

# 加载所有素材
try:
    print("正在加载资源...")
    
    # 背景元素
    background_path = os.path.join(ASSETS_DIR, "background.png")
    background = load_image(background_path)
    
    # 皮肤遮罩 - 定义皮肤区域
    skin_mask_path = os.path.join(ASSETS_DIR, "character_skin_mask.png")
    skin_mask = load_image(skin_mask_path, scale=4)
    
    print("资源加载完成!")
        
except Exception as e:
    print(f"加载资源时出错: {e}")
    import traceback
    traceback.print_exc()

# 如果没有成功加载背景，创建一个默认背景
if 'background' not in locals():
    background = pygame.Surface((WIDTH, HEIGHT))
    background.fill((135, 206, 235))
    pygame.draw.rect(background, (210, 180, 140), (0, HEIGHT-200, WIDTH, 200))

# 加载CSV数据
def load_uv_data():
    """加载UV指数数据"""
    try:
        csv_path = os.path.join(DATA_DIR, "uv_data.csv")
        df = pd.read_csv(csv_path)
        
        # 确保数据包含日期和UV指数列
        if 'date' not in df.columns or 'uv_index' not in df.columns:
            print("CSV文件必须包含'date'和'uv_index'列")
            return None
            
        # 转换日期格式
        df['date'] = pd.to_datetime(df['date'])
        
        # 过滤到2025年7月30日
        end_date = pd.to_datetime('2025-07-30')
        df = df[df['date'] <= end_date]
        
        print(f"成功加载 {len(df)} 天UV数据")
        return df
        
    except Exception as e:
        print(f"加载CSV数据时出错: {e}")
        return None

# 加载UV数据
uv_data = load_uv_data()

# 颜色渐变函数
def get_skin_color(uv_index):
    """根据UV指数计算皮肤颜色，从(253,228,215)渐变到(184,111,63)"""
    base_skin = (253, 228, 215)
    target_skin = (184, 111, 63)
    t = min(uv_index / 12, 1.0)

    r = int(base_skin[0] + (target_skin[0] - base_skin[0]) * t)
    g = int(base_skin[1] + (target_skin[1] - base_skin[1]) * t)
    b = int(base_skin[2] + (target_skin[2] - base_skin[2]) * t)

    return (r, g, b)

def create_skin_surface(uv_index, mask):
    """根据UV指数和遮罩创建皮肤表面"""
    skin_color = get_skin_color(uv_index)
    skin_surface = pygame.Surface(mask.get_size(), pygame.SRCALPHA)
    
    # 遍历遮罩的每个像素
    for x in range(mask.get_width()):
        for y in range(mask.get_height()):
            # 获取遮罩像素的颜色
            color = mask.get_at((x, y))
            # 检查是否是白色（皮肤区域）
            if color[0] > 200 and color[1] > 200 and color[2] > 200:
                skin_surface.set_at((x, y), (*skin_color, 255))
    
    return skin_surface

# 平滑过渡函数
def smooth_transition(current_value, target_value, speed=0.1):
    """平滑过渡函数"""
    return current_value + (target_value - current_value) * speed

# 主循环
clock = pygame.time.Clock()
running = True

# 皮肤位置
skin_x = 0
skin_y = 0

# 数据播放状态
if uv_data is not None:
    current_day_index = 0
    max_day_index = len(uv_data) - 1
    current_uv = 1.0  # 当前显示的UV指数（用于平滑过渡）
    target_uv = uv_data.iloc[current_day_index]['uv_index']  # 目标UV指数
    current_date = uv_data.iloc[current_day_index]['date']
    last_day_change = pygame.time.get_ticks()
    day_duration = 5  # 每0.05秒切换一天
    auto_play = True
else:
    auto_play = False
    current_uv = 0.0
    target_uv = 0.0
    current_date = "无数据"

while running:
    current_time = pygame.time.get_ticks()
    
    # 处理事件
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE:  # 空格键切换自动播放
                auto_play = not auto_play
                print(f"自动播放: {'开启' if auto_play else '关闭'}")
            
    
    # 自动播放逻辑
    if auto_play and uv_data is not None:
        if current_time - last_day_change >= day_duration:
            if current_day_index < max_day_index:
                current_day_index += 1
                target_uv = uv_data.iloc[current_day_index]['uv_index']
                current_date = uv_data.iloc[current_day_index]['date']
                last_day_change = current_time
                print(f"切换到第 {current_day_index + 1} 天: {current_date.date()}, UV指数: {target_uv}")
            else:
                # 到达最后一天，停止自动播放
                auto_play = False
                print("已到达最后一天，自动播放停止")
    
    # 平滑过渡当前UV指数
    current_uv = smooth_transition(current_uv, target_uv, 0.5)
    
    # 绘制背景
    screen.blit(background, (0, 0))
    
    # 创建并绘制皮肤表面
    skin_surface = create_skin_surface(current_uv, skin_mask)
    screen.blit(skin_surface, (skin_x, skin_y))
    
    # 显示信息
    font = pygame.font.SysFont(None, 36)
    small_font = pygame.font.SysFont(None, 24)
    
    # 显示日期和UV指数
    if isinstance(current_date, str):
        date_text = current_date
    else:
        date_text = current_date.strftime("%Y/%m/%d")
    
    uv_text = font.render(f"UV Index: {current_uv:.1f}", True, (255, 255, 255))
    date_display = font.render(f"Date: {date_text}", True, (255, 255, 255))
    screen.blit(uv_text, (20, 20))
    screen.blit(date_display, (20, 60))
    
    # 显示控制提示
    controls_text = small_font.render("Space: Play/Pause  Arrow Keys: Manual Control", True, (255, 255, 255))
    screen.blit(controls_text, (20, HEIGHT - 40))
    
    # 显示进度
    if uv_data is not None:
        progress = small_font.render(f"Progress: {current_day_index + 1}/{max_day_index + 1} days", True, (255, 255, 255))
        screen.blit(progress, (20, HEIGHT - 70))
    
    # 更新显示
    pygame.display.flip()
    
    # 控制帧率
    clock.tick(60)

pygame.quit()
sys.exit()