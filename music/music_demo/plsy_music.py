import pygame
import time

#初始化-加载音乐的混合器
pygame.mixer.init()
#初始化—加载音乐
pygame.mixer.music.load('/music/See You Again-Wiz Khalifa&Charlie Puth.flac')
#初始化-播放音乐
pygame.mixer.music.play()

time.sleep(10)

'''
可能出现的错误
1. ModuleNotFoundError: No module named 'pygame'
解决方案: pip install pygame
2. 转义字符\
'''