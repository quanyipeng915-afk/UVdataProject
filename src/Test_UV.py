import pygame
import sys
import random

# 初始化Pygame
pygame.init()

# 设置窗口尺寸
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("简易紫外线响应动画")

# 定义颜色
SKY_BLUE = (135, 206, 235)
SAND_COLOR = (210, 180, 140)
WATER_BLUE = (0, 105, 148, 180)  # 带透明度的海水蓝

# 角色位置和大小
CHARACTER_X = 350
CHARACTER_Y = 300
CHARACTER_SIZE = 100

# UV指数和皮肤颜色
uv_index = 5.0  # 初始UV指数

def get_skin_color(uv_index):
    """根据UV指数计算皮肤颜色"""
    base_skin = (255, 220, 180)
    darken_factor = min(uv_index / 10, 1.0)
    r = int(base_skin[0] * (1 - darken_factor * 0.4))
    g = int(base_skin[1] * (1 - darken_factor * 0.3))
    b = int(base_skin[2] * (1 - darken_factor * 0.2))
    return (r, g, b)

# 创建海浪表面（带透明度）
def create_wave_surface(height, offset):
    """创建海浪表面"""
    wave_surface = pygame.Surface((WIDTH, height), pygame.SRCALPHA)
    
    # 绘制波浪形状
    for x in range(0, WIDTH, 5):
        # 使用正弦函数创建波浪形状
        wave_height = 15 * abs((x + offset) % 100 - 50) / 50
        y_pos = height - 10 - wave_height * 10
        
        # 绘制波浪点
        for y in range(int(y_pos), height):
            # 越往下颜色越深，透明度越低
            alpha = 200 - (y - y_pos) * 4
            if alpha > 0:
                wave_surface.set_at((x, y), (*WATER_BLUE[:3], max(0, min(alpha, 255))))
    
    return wave_surface

# 主循环
clock = pygame.time.Clock()
wave_offset = 0
running = True

while running:
    # 处理事件
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_UP:  # 上键增加UV指数
                uv_index = min(uv_index + 0.5, 12.0)
            elif event.key == pygame.K_DOWN:  # 下键减少UV指数
                uv_index = max(uv_index - 0.5, 0.0)
    
    # 更新海浪偏移（创建动画效果）
    wave_offset = (wave_offset + 2) % 100
    
    # 获取当前皮肤颜色
    skin_color = get_skin_color(uv_index)
    
    # 绘制天空
    screen.fill(SKY_BLUE)
    
    # 绘制沙滩
    pygame.draw.rect(screen, SAND_COLOR, (0, HEIGHT-200, WIDTH, 200))
    
    # 绘制角色（方形简化版）
    pygame.draw.rect(screen, skin_color, (CHARACTER_X, CHARACTER_Y, CHARACTER_SIZE, CHARACTER_SIZE))
    
    # 创建并绘制海浪
    wave_surface = create_wave_surface(250, wave_offset)
    screen.blit(wave_surface, (0, HEIGHT-250))
    
    # 显示UV指数和说明
    font = pygame.font.SysFont(None, 36)
    uv_text = font.render(f"UV指数: {uv_index:.1f}", True, (0, 0, 0))
    instruction = font.render("使用上下箭头键调整UV指数", True, (0, 0, 0))
    screen.blit(uv_text, (20, 20))
    screen.blit(instruction, (20, 60))
    
    # 更新显示
    pygame.display.flip()
    
    # 控制帧率
    clock.tick(60)

# 退出Pygame
pygame.quit()
sys.exit()