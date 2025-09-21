import pygame
import sys
import os
import pandas as pd

# 初始化Pygame
pygame.init()

# 设置窗口尺寸
WIDTH, HEIGHT = 568, 760
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("像素风紫外线响应动画")

# 定义资源路径 - 确保路径正确
# 获取当前脚本所在目录
current_dir = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(current_dir, "assets")

# 确保assets目录存在
if not os.path.exists(ASSETS_DIR):
    print(f"警告: 资源目录不存在: {ASSETS_DIR}")
    # 创建assets目录
    os.makedirs(ASSETS_DIR, exist_ok=True)

# 加载图像资源函数
def load_image(path, scale=4):
    """加载图像并可选缩放"""
    try:
        # 检查文件是否存在
        if not os.path.exists(path):
            print(f"文件不存在: {path}")
            # 创建一个占位符图像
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
        # 创建一个占位符图像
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
    # 不退出，继续运行但使用占位符

# 如果没有成功加载背景，创建一个默认背景
if 'background' not in locals():
    background = pygame.Surface((WIDTH, HEIGHT))
    background.fill((135, 206, 235))  # 天蓝色
    pygame.draw.rect(background, (210, 180, 140), (0, HEIGHT-200, WIDTH, 200))  # 沙滩

# UV指数和皮肤颜色
uv_index = 0  # 初始UV指数

def get_skin_color(uv_index):
    """根据UV指数计算皮肤颜色，从(253,228,215)渐变到(184,111,63)"""
    base_skin = (253, 228, 215)
    target_skin = (184, 111, 63)
    # UV指数最大按12来算，超过就固定为target_skin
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
            # 白色通常表示为 (255, 255, 255) 或 (255, 255, 255, 255)
            if color[0] > 200 and color[1] > 200 and color[2] > 200:
                skin_surface.set_at((x, y), (*skin_color, 255))
    
    return skin_surface

# 主循环
clock = pygame.time.Clock()
frame_count = 0
running = True

# 皮肤位置 - 需要根据你的背景图像调整这些值
skin_x = 0  # 皮肤区域的X坐标
skin_y = 0  # 皮肤区域的Y坐标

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
                print(f"UV指数增加至: {uv_index}")
            elif event.key == pygame.K_DOWN:  # 下键减少UV指数
                uv_index = max(uv_index - 0.5, 0.0)
                print(f"UV指数减少至: {uv_index}")
    
    # 绘制背景
    screen.blit(background, (0, 0))
    
    # 创建并绘制皮肤表面
    skin_surface = create_skin_surface(uv_index, skin_mask)
    screen.blit(skin_surface, (skin_x, skin_y))
    
    # 显示UV指数和说明
    font = pygame.font.SysFont(None, 36)
    uv_text = font.render(f"UV: {uv_index:.1f}", True, (255, 255, 255))
    screen.blit(uv_text, (20, 20))
    
    # 添加调试信息
    debug_font = pygame.font.SysFont(None, 24)

    
    # 更新显示
    pygame.display.flip()
    
    # 控制帧率
    clock.tick(60)
    frame_count += 1

# 退出Pygame
pygame.quit()
sys.exit()