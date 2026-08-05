import pygame
import sys
import ctypes
import os
# --- 游戏常量 ---
FPS = 60
COLOR_BG = (0, 128, 128) # Win98 背景色
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (192, 192, 192)
COLOR_DARK_GRAY = (128, 128, 128)
COLOR_GREEN = (0, 255, 0)
COLOR_BROWN = (139, 69, 19)
COLOR_WOOD = (210, 180, 140)
COLOR_PAPER = (255, 255, 255)

# --- 初始化 Pygame ---
pygame.init()
def resource_path(relative_path):
    """ 获取资源文件的绝对路径，兼容打包后的exe环境 """
    if hasattr(sys, '_MEIPASS'):
        # 如果是打包后的exe环境，使用临时目录
        return os.path.join(sys._MEIPASS, relative_path)
    # 如果是直接运行py代码，使用当前目录
    return os.path.join(os.path.abspath("."), relative_path)
# 使用上面的函数来获取音频路径
bgm_path = resource_path('piano.-soConvert.mp3') 

# 加载音乐
pygame.mixer.music.load(bgm_path)
# 设置音量（0.0到1.0之间，0.5就是一半音量，不会太吵）
pygame.mixer.music.set_volume(0.5)
# 【核心】播放音乐，参数 -1 代表无限循环！
pygame.mixer.music.play(-1) 

# 终极核武器：强制告诉 Windows，本应用支持高 DPI，严禁系统自动缩放！
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except (AttributeError, OSError):
    pass

# 先获取屏幕信息以支持全屏
info = pygame.display.Info()
SCREEN_WIDTH, SCREEN_HEIGHT = info.current_w, info.current_h

# 直接开启独占全屏！
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption(" The Diary Mystery ")
clock = pygame.time.Clock()

# --- 字体 ---
# 尝试加载系统字体
try:
    font_terminal = pygame.font.SysFont("consolas", 20)
    font_ui = pygame.font.SysFont("consolas", 20)
    font_large = pygame.font.SysFont("consolas", 30)
except:
    font_terminal = pygame.font.Font(None, 20)
    font_ui = pygame.font.Font(None, 20)
    font_large = pygame.font.Font(None, 30)

# --- 游戏状态 ---
game_state = "boot" # boot, desktop, room, diary, computer, drawer, street, skull, ending
input_text = ""
cmd_output = "C:\\>The Diary Mystery "
dialogue_text = ""
dialogue_timer = 0

# --- 游戏数据 ---
inventory = []
diary_read = False
drawer_open = False
computer_hacked = False

# --- 辅助函数 ---
def change_state(new_state):
    global game_state, input_text
    game_state = new_state
    input_text = ""  # 只要切换场景，就自动清空输入框
def draw_text(surface, text, pos, color=COLOR_WHITE, font=font_ui, center=False):
    text_surface = font.render(text, True, color)
    if center:
        rect = text_surface.get_rect(center=pos)
        surface.blit(text_surface, rect)
    else:
        surface.blit(text_surface, pos)

def show_dialogue(text, duration=3000):
    global dialogue_text, dialogue_timer
    dialogue_text = text
    dialogue_timer = pygame.time.get_ticks() + duration

def draw_button(surface, rect, text, color=COLOR_GRAY):
    pygame.draw.rect(surface, color, rect)
    pygame.draw.rect(surface, COLOR_WHITE, rect, 2)
    draw_text(surface, text, rect.center, COLOR_BLACK, font_ui, center=True)

# --- 场景绘制函数 ---
def draw_boot_screen():
    screen.fill(COLOR_BLACK)
    draw_text(screen, "Microsoft (R) Windows 98", (50, 50), COLOR_WHITE, font_terminal)
    draw_text(screen, "Copyright (C) Microsoft Corp 1981-1998.All rights reserved.", (50, 80), COLOR_WHITE, font_terminal)
    draw_text(screen, cmd_output + input_text + "_", (50, 150), COLOR_WHITE, font_terminal)

def draw_desktop():
    screen.fill(COLOR_BG)
    # 绘制图标
    my_computer_icon = pygame.Surface((48, 48))
    my_computer_icon.fill(COLOR_GRAY)
    screen.blit(my_computer_icon, (50, 50))
    draw_text(screen, "My computer", (50, 105), COLOR_WHITE)
    
    diary_icon = pygame.Surface((48, 48))
    diary_icon.fill((255, 215, 0))
    screen.blit(diary_icon, (50, 150))
    draw_text(screen, "diary", (50, 205), COLOR_WHITE)
    
    # 绘制终端窗口
    term_rect = pygame.Rect(200, 100, 400, 300)
    pygame.draw.rect(screen, COLOR_BLACK, term_rect)
    pygame.draw.rect(screen, COLOR_GRAY, term_rect, 4)
    output_lines = cmd_output.split('\n')
    for i, line in enumerate(output_lines[-10:]):
        draw_text(screen, line, (term_rect.x + 10, term_rect.y + 10 + i * 20), COLOR_WHITE, font_terminal)
    typing_line = cmd_output + input_text + "_"
    draw_text(screen, typing_line, (term_rect.x + 10, term_rect.y + 10 + len(output_lines[-10:]) * 20), COLOR_WHITE, font_terminal)

def draw_room():
    screen.fill(COLOR_BROWN)
    # 简单绘制房间元素
    # 桌子
    pygame.draw.rect(screen, COLOR_WOOD, (200, 300, 400, 100))
    
    # 1. 抽屉组
    drawer_y = int(SCREEN_HEIGHT * 0.58)
    drawer_width = int(SCREEN_WIDTH * 0.1)
    drawer_height = int(SCREEN_HEIGHT * 0.1)
    
    drawer1_x = int(SCREEN_WIDTH * 0.20)
    pygame.draw.rect(screen, COLOR_GRAY, (drawer1_x, drawer_y, drawer_width, drawer_height))
    draw_text(screen, "Drawer 1", (drawer1_x + drawer_width // 2, drawer_y + drawer_height // 2), COLOR_WHITE, center=True)
    
    drawer2_x = int(SCREEN_WIDTH * 0.35)
    pygame.draw.rect(screen, COLOR_GRAY, (drawer2_x, drawer_y, drawer_width, drawer_height))
    draw_text(screen, "Drawer 2", (drawer2_x + drawer_width // 2, drawer_y + drawer_height // 2), COLOR_WHITE, center=True)
    
    drawer3_x = int(SCREEN_WIDTH * 0.50)
    pygame.draw.rect(screen, COLOR_GRAY, (drawer3_x, drawer_y, drawer_width, drawer_height))
    draw_text(screen, "Drawer 3(need key)", (drawer3_x + drawer_width // 2, drawer_y + drawer_height // 2), COLOR_WHITE, center=True)
    
    # 2. 电脑
    pc_x = int(SCREEN_WIDTH * 0.65)
    pc_y = int(SCREEN_HEIGHT * 0.40)
    pc_width = int(SCREEN_WIDTH * 0.12)
    pc_height = int(SCREEN_HEIGHT * 0.16)
    pygame.draw.rect(screen, COLOR_DARK_GRAY, (pc_x, pc_y, pc_width, pc_height))
    pygame.draw.rect(screen, COLOR_GRAY, (pc_x + 5, pc_y + 5, pc_width - 10, pc_height - 10))
    draw_text(screen, "computer", (pc_x + pc_width // 2, pc_y + pc_height // 2), COLOR_BLACK, center=True)
    
    # 3. 日记本
    diary_x = int(SCREEN_WIDTH * 0.40)
    diary_y = int(SCREEN_HEIGHT * 0.45)
    diary_width = int(SCREEN_WIDTH * 0.1)
    diary_height = int(SCREEN_HEIGHT * 0.1)
    pygame.draw.rect(screen, COLOR_PAPER, (diary_x, diary_y, diary_width, diary_height))
    draw_text(screen, "diary", (diary_x + diary_width // 2, diary_y + diary_height // 2), COLOR_BLACK, center=True)
    
    # 4. 灯
    light_x = int(SCREEN_WIDTH * 0.50)
    light_y = int(SCREEN_HEIGHT * 0.15)
    light_radius = int(SCREEN_WIDTH * 0.025)
    pygame.draw.circle(screen, (255, 255, 0), (light_x, light_y), light_radius)
    draw_text(screen, "light", (light_x, light_y), COLOR_BLACK, center=True)
    
    # 5. 地面裂缝
    crack_start_x = int(SCREEN_WIDTH * 0.10)
    crack_start_y = int(SCREEN_HEIGHT * 0.80)
    crack_end_x = int(SCREEN_WIDTH * 0.20)
    crack_end_y = int(SCREEN_HEIGHT * 0.90)
    pygame.draw.line(screen, COLOR_BLACK, (crack_start_x, crack_start_y), (crack_end_x, crack_end_y), 5)
    draw_text(screen, "Crack", ((crack_start_x + crack_end_x) // 2, (crack_start_y + crack_end_y) // 2), COLOR_WHITE)
    
    # 6. 书架
    shelf_x = int(SCREEN_WIDTH * 0.05)
    shelf_y = int(SCREEN_HEIGHT * 0.30)
    shelf_width = int(SCREEN_WIDTH * 0.1)
    shelf_height = int(SCREEN_HEIGHT * 0.35)
    pygame.draw.rect(screen, COLOR_DARK_GRAY, (shelf_x, shelf_y, shelf_width, shelf_height))
    draw_text(screen, "bookshelf", (shelf_x + shelf_width // 2, shelf_y + shelf_height // 2), COLOR_WHITE, center=True)

def draw_diary():
    screen.fill(COLOR_PAPER)
    draw_text(screen, "=== diary ===", (100, 50), COLOR_BLACK, font_large)
    draw_text(screen, "january 1, 1999. Weather: Cloudy.", (100, 100), COLOR_BLACK)
    draw_text(screen, "Today is the first day of the millennium. \nI turned on my computer and, as usual, called my friends.", (100, 140), COLOR_BLACK)
    draw_text(screen, "This PC runs on Windows 98. The password is ek c83.", (100, 180), COLOR_BLACK)
    draw_text(screen, "Got a new phone today — a Motorola!", (100, 220), COLOR_BLACK)
    draw_text(screen, "Signed: Romer and Janet.", (100, 260), COLOR_BLACK)
    draw_text(screen, "(Press ESC to close)", (100, 320), COLOR_DARK_GRAY)

def draw_computer():
    screen.fill(COLOR_BLACK)
    draw_text(screen, "===System Login ===", (100, 50), COLOR_GREEN, font_large)
    draw_text(screen, "Enter password:", (100, 150), COLOR_GREEN)
    draw_text(screen, input_text + "_", (100, 200), COLOR_GREEN, font_terminal)
    draw_text(screen, "(Press ESC to close)", (100, 250), COLOR_DARK_GRAY)

def draw_drawer():
    screen.fill(COLOR_DARK_GRAY)
    draw_text(screen, "=== Drawer3 ===", (100, 50), COLOR_WHITE, font_large)
    draw_text(screen, "Enter the alphabetical password:", (100, 150), COLOR_WHITE)
    draw_text(screen, input_text + "_", (100, 200), COLOR_WHITE, font_terminal)
    draw_text(screen, "(Press ESC to close)", (100, 250), COLOR_DARK_GRAY)

def draw_street():
    screen.fill(COLOR_BLACK)
    draw_text(screen, "You step out onto the street...", (100, 100), COLOR_WHITE, font_large)
    draw_text(screen, "Narrator: karbcdnoknwzb", (100, 200), COLOR_WHITE)
    draw_text(screen, "BANG! You were struck in the head.\n It turns out it was just a low-velocity rubber bullet.", (100, 300), COLOR_WHITE, font_large)
    pygame.display.flip()
    pygame.time.delay(2000)

def draw_skull():
    screen.fill(COLOR_BLACK)
    draw_text(screen, "=== Stellar Jungle ===", (SCREEN_WIDTH//2, 50), COLOR_WHITE, font_large, center=True)
    draw_text(screen, "Stellar Jungle Boss:Polygraph connected.\nEnter all collected passwords (order does not matter).\nThis is how you can save your friend", (SCREEN_WIDTH//2, 120), COLOR_GREEN, center=True)
    draw_text(screen, "Current input: " + input_text + "_", (SCREEN_WIDTH//2, 220), COLOR_GREEN, font_terminal, center=True)
    draw_text(screen, "(Press ENTER to verify)", (SCREEN_WIDTH//2, 280), COLOR_DARK_GRAY, center=True)

def draw_ending():
    screen.fill(COLOR_BLACK)
    draw_text(screen, "[Ending]", (SCREEN_WIDTH//2, 50), COLOR_WHITE, font_large, center=True)
    draw_text(screen, "It turns out the Stellar Jungle Company has \nmastered time travel technology.", (100, 150), COLOR_WHITE)
    draw_text(screen, "However,an accidental time fracture during an experiment caused \nthe traffic barrier to distort, resulting in a train crash.", (100, 200), COLOR_WHITE)
    draw_text(screen, "Romer and his friend called the police. The company was sealed.\nRomer made the exact same phone call as the diary,\nonly this time it was to celebrate after calling the police.\nAs he flipped open his Motorola,\nthe brand name stared right back at him.", (100, 250), COLOR_WHITE)

# --- 主游戏循环 ---
running = True
while running:
    # 在主循环开始时，计算“X”按钮的位置和大小
    # 这样在事件处理和绘制时都能用到正确的值
    exit_size = int(SCREEN_WIDTH * 0.03)
    exit_x = int(SCREEN_WIDTH * 0.985) - exit_size
    exit_y = int(SCREEN_HEIGHT * 0.015)

    for event in pygame.event.get():
        # 1. 点击窗口右上角的“X”退出
        if event.type == pygame.QUIT:
            running = False
        
        # 2. 【全局最高优先级】鼠标点击拦截器（与 QUIT 同级）
        elif event.type == pygame.MOUSEBUTTONDOWN:
             mouse_pos = event.pos # 使用事件自带的坐标
             if exit_x <= mouse_pos[0] <= exit_x + exit_size and exit_y <= mouse_pos[1] <= exit_y + exit_size:
                 running = False
                 continue # 跳过当前鼠标事件，进入下一个事件的循环
        
        # 3. 键盘按下事件
        elif event.type == pygame.KEYDOWN:
            if game_state == "boot":
                if event.key == pygame.K_RETURN:
                    if input_text.strip().lower() == "start":
                        cmd_output += "\nBooting up...\n"
                        game_state = "room"
                    else:
                        cmd_output += f"\n'{input_text}' is not recognized as an internal or external command.\nC:\\> "
                        input_text = ""
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode
            
            elif game_state == "room":
                if event.key == pygame.K_ESCAPE:
                    running = False # 为简化，我们用按键代替
                elif event.key == pygame.K_d: # 按 D 查看日记
                    game_state = "diary"
                elif event.key == pygame.K_c: # 按 C 使用电脑
                    game_state = "computer"
                elif event.key == pygame.K_r: # 按 R 打开抽屉
                    game_state = "drawer"
                elif event.key == pygame.K_g: # 按 G 点击地面裂缝
                    game_state = "street"
            
            elif game_state == "diary":
                if event.key == pygame.K_ESCAPE:
                    game_state = "room"
                    diary_read = True
                    show_dialogue("Romer: What? Didn't Janet pass away?")
            
            elif game_state == "computer":
                if event.key == pygame.K_ESCAPE:
                    game_state = "room"
                elif event.key == pygame.K_RETURN:
                    if input_text == "ek c83":
                        show_dialogue("login successful. Email sent. A friend has appeared.")
                        computer_hacked = True
                        game_state = "room"
                    else:
                        show_dialogue("Incorrect password.")
                        input_text = ""
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode
            
            elif game_state == "drawer":
                if event.key == pygame.K_ESCAPE:
                    game_state = "room"
                elif event.key == pygame.K_RETURN:
                    if input_text.lower() == "diary":
                        show_dialogue('The drawer is open! Inside is a letter from Janet.She actually ran into her 10-year-old self on July 22, 1993, and figured out that the Stellar Jungle Company was behind it.')
                        drawer_open = True
                        game_state = "room"
                    else:
                        show_dialogue("Incorrect password.")
                        input_text = ""
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode
            
            elif game_state == "street":
                game_state = "skull"
            
            elif game_state == "skull":
                if event.key == pygame.K_RETURN:
                    # 核心逻辑：验证输入是否包含了所有密码（忽略顺序）
                    user_input_lower = input_text.lower()
                    # 检查是否同时包含了 "ek c83" 和 "diary"
                    if "ek c83" in user_input_lower and "diary" in user_input_lower:
                        show_dialogue("Verification successful. Janet appears (a skeleton).")
                        game_state = "ending"
                    else:
                        show_dialogue("Incorrect password.")
                        input_text = ""
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    # 过滤掉回车键等不可见字符，只保留可打印字符
                    if event.unicode.isprintable():
                        input_text += event.unicode
            
            elif game_state == "ending":
                if event.key == pygame.K_ESCAPE:
                    running = False

    # 2. 画面绘制
    if game_state == "boot":
        draw_boot_screen()
    elif game_state == "desktop":
        draw_desktop()
    elif game_state == "room":
        draw_room()
        # ==========================================
        # 绘制全局自适应“X”按钮（永远在右上角）
        # ==========================================
        # 3. 画红色背景和白色的“X”
        pygame.draw.rect(screen, (200, 50, 50), (exit_x, exit_y, exit_size, exit_size))
        pygame.draw.line(screen, COLOR_WHITE, (exit_x, exit_y), (exit_x + exit_size, exit_y + exit_size), 3)
        pygame.draw.line(screen, COLOR_WHITE, (exit_x + exit_size, exit_y), (exit_x, exit_y + exit_size), 3)
        
    elif game_state == "diary":
        draw_diary()
    elif game_state == "computer":
        draw_computer()
    elif game_state == "drawer":
        draw_drawer()
    elif game_state == "street":
        draw_street()
    elif game_state == "skull":
        draw_skull()
    elif game_state == "ending":
        draw_ending()

    # 绘制对话框
    if dialogue_text and pygame.time.get_ticks() < dialogue_timer:
        pygame.draw.rect(screen, COLOR_BLACK, (0, SCREEN_HEIGHT - 60, SCREEN_WIDTH, 60))
        draw_text(screen, dialogue_text, (20, SCREEN_HEIGHT - 40), COLOR_WHITE)

    # 3. 刷新屏幕
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()
