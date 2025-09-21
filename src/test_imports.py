# 修改后的测试脚本 test_window.py
import pygame
import sys

# 初始化Pygame
pygame.init()

# 设置窗口尺寸
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("紫外线日光浴者 - 测试窗口")

# 定义颜色
# 尝试修改这些颜色值（R, G, B格式，每个0-255）
SKY_COLOR = (255, 200, 200)      # 天蓝色 → 试试 (255, 200, 200) 粉色天空
SAND_COLOR = (100, 200, 100)     # 沙色 → 试试 (100, 200, 100) 绿色草地
WATER_COLOR = (200, 100, 200)      # 海水蓝 → 试试 (200, 100, 200) 紫色水域
SKIN_COLOR = (255, 220, 180)

# 创建字体对象
font = pygame.font.SysFont(None, 36)

# 主循环
running = True
while running:
    # 处理事件
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:  # 按ESC键也可以退出
                running = False
    
    # 绘制天空
    screen.fill(SKY_COLOR)
    
    # 绘制太阳
    pygame.draw.circle(screen, (255, 255, 0), (700, 100), 40)
    
    # 绘制沙滩
    pygame.draw.rect(screen, SAND_COLOR, (0, HEIGHT-150, WIDTH, 150))
    
    # 绘制海水
    for i in range(3):
        wave_y = HEIGHT - 150 + i*15
        pygame.draw.line(screen, WATER_COLOR, (0, wave_y), (WIDTH, wave_y), 3)

    # 绘制日光浴者
    # 修改这些数字来移动人物
    # pygame.draw.rect(screen, SKIN_COLOR, (350, 400, 100, 150))
    # 格式: (X坐标, Y坐标, 宽度, 高度)

    # 试试让角色坐在沙滩上:
    pygame.draw.rect(screen, SKIN_COLOR, (300, 450, 100, 100))  # 更矮更宽的身体
    pygame.draw.circle(screen, SKIN_COLOR, (350, 430), 30)      # 头部位置调整 
    pygame.draw.rect(screen, (255, 0, 0), (350, 450, 100, 50))  # 泳衣

    # 在绘制代码中添加这些：
    # 绘制云朵
    pygame.draw.circle(screen, (255, 255, 255), (100, 100), 30)
    pygame.draw.circle(screen, (255, 255, 255), (130, 90), 40)
    pygame.draw.circle(screen, (255, 255, 255), (160, 100), 30)

    # 绘制海鸥（简单的V字形）
    pygame.draw.line(screen, (255, 255, 255), (200, 200), (220, 190), 2)
    pygame.draw.line(screen, (255, 255, 255), (200, 200), (220, 210), 2)

    # 添加键盘控制让角色移动
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        character_x -= 5  # 向左移动
    if keys[pygame.K_RIGHT]:
        character_x += 5  # 向右移动
    
    # 显示提示文本
    text1 = font.render("Pygame窗口测试成功!", True, (0, 0, 0))
    text2 = font.render("按ESC或关闭窗口退出", True, (0, 0, 0))
    screen.blit(text1, (250, 50))
    screen.blit(text2, (250, 100))
    
    # 更新显示
    pygame.display.flip()
    
    # 控制帧率
    pygame.time.Clock().tick(60)

# 退出Pygame
pygame.quit()
sys.exit()