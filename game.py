import os
import time
import math 
import random
import sys
import pygame

pygame.font.init()
pygame.init()

HitEvent = pygame.USEREVENT + 1

FPS = 60
Width, Height = 700, 500
window = pygame.display.set_mode((Width, Height))
pygame.display.set_caption("FlappyMoji")

if getattr(sys, "frozen", False):
    script_dir = sys._MEIPASS
else:
    script_dir = os.path.dirname(__file__)

Background = pygame.image.load(os.path.join(script_dir, "Background.png")).convert()
BackgroundWidth = Background.get_width()

NerdEmoji = pygame.image.load(os.path.join(script_dir, "NerdEmoji.png"))
NerdEmoji = pygame.transform.scale(NerdEmoji, (40, 40))
NerdEmojiHeight = NerdEmoji.get_height()
NerdEmojiWidth = NerdEmoji.get_width()

PewSFX = pygame.mixer.Sound(os.path.join(script_dir, "Pew.mp3"))
ClickSFX = pygame.mixer.Sound(os.path.join(script_dir, "ButtonClick.mp3"))
PewSFX.set_volume(0.3)

Title = pygame.image.load(os.path.join(script_dir, "Title.png"))
Title = pygame.transform.scale(Title, (280, 100))
FirstFont = pygame.font.SysFont("Sans-Serif", 30)
DeathFont = pygame.font.SysFont("Sans-Serif", 100)
TimeFont = pygame.font.SysFont("Sans-Serif", 30)
DeathTimeFont = pygame.font.SysFont("Sans-Serif", 50)
TutorialFont = pygame.font.SysFont("Sans-Serif", 40)

Heart = pygame.image.load(os.path.join(script_dir, "Heart.png"))
Heart = pygame.transform.scale(Heart, (35, 27))
Health = 6
HealthChanged = False
Dead = False
DeathTime = 0
TimeLasted = 15

Obstacle = pygame.Rect(100, -50, 40, 15)
Obstacle2 = pygame.Rect(100, -50, 40, 15)
Obstacle3 = pygame.Rect(100, -50, 40, 15)

tiles = math.ceil(Width/BackgroundWidth) + 1

Running = True

PlayButton = pygame.image.load(os.path.join(script_dir, "PlayButton.png"))
PlayButton = pygame.transform.scale(PlayButton, (120, 55))
PlayHoverButton = pygame.image.load(os.path.join(script_dir, "PlayHoverButton.png"))
PlayHoverButton = pygame.transform.scale(PlayHoverButton, (120, 55))
ExitButton = pygame.image.load(os.path.join(script_dir, "ExitButton.png"))
ExitButton = pygame.transform.scale(ExitButton, (120, 55))
ExitHoverButton = pygame.image.load(os.path.join(script_dir, "ExitHoverButton.png"))
ExitHoverButton = pygame.transform.scale(ExitHoverButton, (120, 55))
TutorialButton = pygame.image.load(os.path.join(script_dir, "TutorialButton.png"))
TutorialButton = pygame.transform.scale(TutorialButton, (120, 55))
TutorialHoverButton = pygame.image.load(os.path.join(script_dir, "TutorialHoverButton.png"))
TutorialHoverButton = pygame.transform.scale(TutorialHoverButton, (120, 55))

Songs = [
    pygame.mixer.Sound(os.path.join(script_dir, "NightShade.mp3")),
    False,
    pygame.mixer.Sound(os.path.join(script_dir, "Underclocked.mp3")),
    False,
    pygame.mixer.Sound(os.path.join(script_dir, "Powerup.mp3")),
    False
]
channel = pygame.mixer.Channel(0)

MainMenu = True
TutorialSection = False
Started = False
SelectedButton = PlayButton
SongPlaying = "none"
SongsMuted = False

def MusicPlayer(key):
    global SongPlaying
    global Songs
    global SongsMuted

    random.seed()

    if key[pygame.K_m]:
        SongsMuted = not SongsMuted
        time.sleep(0.3)

    if SongsMuted:
        channel.set_volume(0)
    else:
        channel.set_volume(1)
        if SongPlaying == "none":
            available_songs = [i for i, song in enumerate(Songs) if song not in [True, False]]
            if len(available_songs) > 0:
                Song = random.choice(available_songs)
                SongPlaying = Songs[Song]
                channel.play(SongPlaying)
        if not channel.get_busy():
            SongPlaying = "none"

def Movement(key, emoji, Cooldown):
    global MainMenu

    if not Cooldown and not MainMenu:
        if key[pygame.K_SPACE]:
            PewSFX.play()
            emoji.y -= 1
            Cooldown = True
            Number = 0
            while Number < 1000:
                Number += 1
            Number = 0
            Cooldown = False

def Draw(emoji, scroll, key):
    global Health
    global HealthChanged
    global Dead
    global DeathTime
    global TimeLasted
    global MainMenu
    global SelectedButton
    global Running
    global Started
    global TutorialSection

    Number = 0
    window.fill((0, 0, 0))
    if not MainMenu:
        if key[pygame.K_ESCAPE]:
            MainMenu = True
            Health = 6
            TimeLasted = 15
        for i in range(0, tiles):
            window.blit(Background, (i*BackgroundWidth+scroll, 0))
        FirstMessage = FirstFont.render("Created by Pago", 1, (255, 255, 255))
        DeathMessage = DeathFont.render("You Died", 1, (200, 0, 0))
        DeathTimeMessage = DeathTimeFont.render("Lasted "+str(int(TimeLasted)-15)+" sec", 1, (200, 0, 0))
        TimeCounter = TimeFont.render("Time: "+str(int(TimeLasted)-15)+" sec", 1, (255, 255, 255))

        if not Dead:
            window.blit(NerdEmoji, (emoji.x, emoji.y))
        else:
            window.blit(NerdEmoji, (100, 100))
        if Dead:
            Obstacle.x = 1000
            Obstacle.y = random.randint(40, 400)
            Obstacle2.x = 1000
            Obstacle2.y = random.randint(40, 400)
        if Obstacle.x == 100 and Obstacle.y == -50:
            Obstacle.x = 1000
            Obstacle.y = random.randint(40, 400)
        elif Obstacle.x < -5:
            Obstacle.x = 1000
            Obstacle.y = random.randint(40, 400)
        if Obstacle2.x == 100 and Obstacle2.y == 50:
            Obstacle2.x = 1000
            Obstacle2.y = random.randint(40, 400)
        elif Obstacle2.x < -5:
            Obstacle2.x = 1000
            Obstacle2.y = random.randint(40, 400)
        if Obstacle3.x == 100 and Obstacle2.y == 50:
            Obstacle3.x = 1000
            Obstacle3.y = random.randint(40, 400)
        elif Obstacle3.x < -5:
            Obstacle3.x = 1000
            Obstacle3.y = random.randint(40, 400)
        pygame.draw.rect(window, (67, 46, 10), Obstacle)
        pygame.draw.rect(window, (67, 46, 10), Obstacle2)
        pygame.draw.rect(window, (67, 46, 10), Obstacle3)
        if not Dead:
            TimeLasted += 0.002
            Obstacle.x -= int(0.25*int((math.sqrt(TimeLasted))))
            Obstacle2.x -= int(0.25*int((math.sqrt(TimeLasted))))
            Obstacle3.x -= int(0.25*int((math.sqrt(TimeLasted))))
        if Health == 1:
            window.blit(Heart, (470, 11))
        elif Health == 2:
            window.blit(Heart, (470, 11))
            window.blit(Heart, (505, 11))
        elif Health == 3:
            window.blit(Heart, (470, 11))
            window.blit(Heart, (505, 11))
            window.blit(Heart, (540, 11))  
        elif Health == 4:
            window.blit(Heart, (470, 11))
            window.blit(Heart, (505, 11))
            window.blit(Heart, (540, 11))
            window.blit(Heart, (575, 11))
        elif Health == 5:
            window.blit(Heart, (470, 11))
            window.blit(Heart, (505, 11))
            window.blit(Heart, (540, 11))
            window.blit(Heart, (575, 11))
            window.blit(Heart, (610, 11))
        elif Health == 6:
            window.blit(Heart, (470, 11))
            window.blit(Heart, (505, 11))
            window.blit(Heart, (540, 11))
            window.blit(Heart, (575, 11))
            window.blit(Heart, (610, 11))
            window.blit(Heart, (645, 11))
        elif Health == 0:
            window.blit(DeathMessage, (210, 200))
            window.blit(DeathTimeMessage, (255, 275))
            Dead = True
            if int(DeathTime) == 10:
                TimeLasted = 15
                Health = 6
                Dead = False
                DeathTime = 0
            elif int(DeathTime) < 10:
                DeathTime += 0.01
        window.blit(FirstMessage, (10, 10))
        window.blit(TimeCounter, (270, 10))
    else:
        if TutorialSection:
            window.blit(Background, (0, 0))
            window.blit(Title, (10, 0))
            tutorial_text = "Hello and welcome to FlappyMoji!\nHere, you are a flying emoji trying to avoid \nflying bricks while their speed is rising!\nHow long can you last though?!\nFuture competitions will be set soon.\nControls: Space(UP), M(Music Mute).\n Please press SPACE to go back."
            lines = tutorial_text.split('\n')
            y = 5
            for i, line in enumerate(lines):
                if i >= len(lines) - 2:
                    text_surface_outline = TutorialFont.render(line, True, (0, 0, 0))
                    window.blit(text_surface_outline, (5 - 1, y + 100 - 1))
                    window.blit(text_surface_outline, (5 + 1, y + 100 - 1))
                    window.blit(text_surface_outline, (5 - 1, y + 100 + 1))
                    window.blit(text_surface_outline, (5 + 1, y + 100 + 1))
                    
                text_surface = TutorialFont.render(line, True, (255, 255, 255))
                window.blit(text_surface, (5, y + 100))
                y += text_surface.get_height() + 5
            if key[pygame.K_SPACE]:
                TutorialSection = False
        else:
            window.blit(Background, (0, 0))
            window.blit(Title, (10, 0))
            if SelectedButton == PlayButton:
                window.blit(PlayHoverButton, (30, 90))
                window.blit(TutorialButton, (50, 175))
                window.blit(ExitButton, (30, 260))
                if key[pygame.K_DOWN]:
                    SelectedButton = ExitButton
                    time.sleep(0.05)
                if key[pygame.K_RIGHT]:
                    SelectedButton = TutorialButton
                    time.sleep(0.05)
            elif SelectedButton == TutorialButton:
                window.blit(PlayButton, (30, 90))
                window.blit(TutorialHoverButton, (50, 175))
                window.blit(ExitButton, (30, 260))
                if key[pygame.K_UP]:
                    SelectedButton = PlayButton
                    time.sleep(0.05)
                elif key[pygame.K_DOWN]:
                    SelectedButton = ExitButton
                    time.sleep(0.05)
            elif SelectedButton == ExitButton:
                window.blit(PlayButton, (30, 90))
                window.blit(TutorialButton, (50, 175))
                window.blit(ExitHoverButton, (30, 260))
                if key[pygame.K_UP]:
                    SelectedButton = PlayButton
                    time.sleep(0.05)
                if key[pygame.K_RIGHT]:
                    SelectedButton = TutorialButton
                    time.sleep(0.05)                
            
            if key[pygame.K_RETURN]:
                ClickSFX.play()
                if SelectedButton == ExitButton:
                    Running = False
                elif SelectedButton == TutorialButton:
                    TutorialSection = True
                elif SelectedButton == PlayButton:
                    MainMenu = False
                    Started = True
                time.sleep(0.08)
    pygame.display.update()
    
    if emoji.colliderect(Obstacle) or emoji.colliderect(Obstacle2):
        pygame.event.post(pygame.event.Event(HitEvent))
    else:
        HealthChanged = False

    if emoji.y >= 510 or emoji.y <=-10:
        emoji.y = 100

def main():
    global Health
    global HealthChanged
    global Dead
    global Running
    global MainMenu

    Cooldown = False
    jump_time = 0
    Number = 0
    scroll = 0
    emoji = pygame.Rect(100, 200, NerdEmojiWidth, NerdEmojiHeight)
    clock = pygame.time.Clock()
    clock.tick(FPS)
    while Running:
        UpdatedHealth = 6
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                Running = False
            if event.type == HitEvent:
                if not HealthChanged:
                    HealthChanged = True
                    Health -= 1
        key = pygame.key.get_pressed()    
        if not MainMenu and not Dead:
            if jump_time > 0:
                time_elapsed = pygame.time.get_ticks() - jump_time
                if time_elapsed < 500:
                    if int(Number) == 1:
                        emoji.y += 1
                        Number = 0
                    else:
                        Number += 0.5
                        time.sleep(0.5)
                        Number += 0.5
                    if emoji.y >= Height - NerdEmojiHeight:
                        jump_time = 0
            else:
                if int(Number) == 1:
                    emoji.y += 1
                    Number = 0
                else:
                    Number += 0.5
        MusicPlayer(key)
        Movement(key, emoji, Cooldown)
        Draw(emoji, scroll, key)
        if int(scroll) == -1:
            scroll -= 1
        else:
            scroll -= 0.2

        if abs(scroll) > BackgroundWidth:
            scroll = 0
    pygame.quit()

if __name__ == "__main__":
    main()