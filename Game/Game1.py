import pygame as py
import random


py.init()
py.mixer.init() #инициализация звука
screen = py.display.set_mode((0, 0), py.FULLSCREEN)
py.display.set_caption('Мини-Игра')
ikon = py.image.load(r"Pictures\Player.png")
py.display.set_icon(ikon)
clock = py.time.Clock()
font = py.font.Font(None, 50)
font1 = py.font.Font(None, 300)

red = (255, 0, 0)
red1 = (200, 0, 0)

w = screen.get_width()
h = screen.get_height()

y_speed = 0
x_speed = 9
gravity = 0.5
jump_power = -20
ground = False

player = py.image.load(r"Pictures\Player.png")
player = py.transform.scale(player, (80, 110))
player_pos = player.get_rect(center = (w // 2, h - 250))
player_invulnerable = False

block = py.Rect(w // 2 - 705, h - 250, 1417, 250)
block1 = py.Rect(w // 2 - 714, h - 250, 255, 1000)
block2 = py.Rect(w // 2 + 466, h - 250, 255, 1000)

fon = py.image.load(r"Pictures\Arena.jpg")
fon = py.transform.scale(fon, (w, h))

game_over = py.image.load(r"Pictures\Game over Fon.png")
game_over = py.transform.scale(game_over, (w - 100, 1200))
game_over_pos = game_over.get_rect(center = (w // 2, h // 2.5))

win = py.image.load(r'Pictures\Win.png')
win = py.transform.scale(win, (w - 100, 1200))
win_pos = win.get_rect(center = (w // 2, h // 2.5))

end = py.image.load(r'Pictures\restart button.png')
end_pos = end.get_rect(center = (w // 2, h // 2 + 200))
button_fon = py.Rect(w // 2 - 179, h // 2 + 132.5, 358, 137)

start_time = py.time.get_ticks()

pw = 1
pw_1 = random.randint(100, 1820)
pw_2 = random.randint(100, 1820)
pw_3 = random.randint(100, 1820)
pw_4 = -200

ph_1 = 0
ph_2 = -200
ph_3 = -300
ph_4 = player_pos.y

fireball = py.image.load(r'Pictures\fireball.png')
fireball = py.transform.scale(fireball, (200, 200))
fireball_pos_1 = fireball.get_rect(center=(pw_1, ph_1))
fireball_pos_2 = fireball.get_rect(center=(pw_2, ph_2))
fireball_pos_3 = fireball.get_rect(center=(pw_3, ph_3))
fireball_pos_4 = fireball.get_rect(center=(pw_4, ph_4))

gen_1 = 1
gen_2 = 1
gen_3 = 1
gen_4 = 1

stop = False
pau = False
check = True

run = True
while run:
    for event in py.event.get():
        if event.type == py.QUIT:
            run = False
        if event.type == py.KEYDOWN:
            if event.key == py.K_SPACE and ground:
                y_speed = jump_power
                ground = False
        if event.type == py.KEYDOWN:
            if check == 1:
                if event.key == py.K_q:
                    stop = not stop
        if event.type == py.KEYDOWN:
            if stop == 1 or pau == 1:
                if event.key == py.K_ESCAPE:
                    run = False

    if stop == 1:
        screen.blit(fon, (0, 0))
        txt = font1.render('ПАУЗА', True, (255, 255, 255))
        screen.blit(txt, (w // 2 - 350, h // 2 - 100))
        py.display.flip()
        clock.tick(60)
        continue

    cur_time = py.time.get_ticks()
    ms = cur_time - start_time
    sec = ms // 1000
    mins = sec // 60
    itog_sec = sec % 60

    keys = py.key.get_pressed()
    if keys[py.K_a]:
        player_pos.x -= x_speed
        direct = 0
    if keys[py.K_d]:
        player_pos.x += x_speed
        direct = 1



    y_speed += gravity
    player_pos.y += y_speed
    if y_speed > 0:
        ground = False

    #Обработка block
    if player_pos.bottom >= block.top and player_pos.right > block.left and player_pos.left < block.right:
        player_pos.bottom = block.top
        y_speed = 0
        ground = True

    #Обработка block1
    if player_pos.colliderect(block1):
        if direct == 1:
            player_pos.right = block1.left
    if player_pos.colliderect(block1):
        if y_speed > 0:
            player_pos.bottom = block1.top
            ground = True
            y_speed = 0

    # Обработка block2
    if player_pos.colliderect(block2):
        if direct == 0:
            player_pos.left = block2.right
    if player_pos.colliderect(block2):
        if y_speed > 0:
            player_pos.bottom = block2.top
            ground = True
            y_speed = 0

    # отвечает за счет временя
    if mins < 10:
        timer_rext = "0" + str(mins)
    else:
        timer_rext = str(mins)
    if itog_sec < 10:
        timer_rext += " : " + "0" + str(itog_sec)
    else:
        timer_rext += " : " + str(itog_sec)
    timer_surf = font.render(timer_rext, True, (0, 0, 0))
    #отвечает за получение урона при падении с арены
    if mins < 2:
        if player_pos.bottom >= h:
            start_time += 60000
            y_speed = 0
            ground = False
            player_pos = player.get_rect(center = (w // 2, h - 250))

    if ms < 0:
        check = False
        pau = True
        screen.blit(fon, (0, 0))
        screen.blit(game_over, game_over_pos)
        screen.blit(end, end_pos)
        ph_1 = 0
        pw_1 = random.randint(100, 1820)
        ph_2 = -200
        pw_2 = random.randint(100, 1820)
        pw_3 = random.randint(100, 1820)
        ph_3 = -300
        pw_4 = -200
        ph_4 = player_pos.y

        if event.type == py.MOUSEBUTTONDOWN:
            if button_fon.collidepoint(event.pos) and event.button == 1:
                start_time = py.time.get_ticks()
                player_pos = player.get_rect(center=(w // 2, h - 250))

    elif mins >= 2:
        check = False
        pau = True
        screen.blit(fon, (0, 0))
        screen.blit(win, win_pos)
        screen.blit(end, end_pos)
        ph_1 = 0
        pw_1 = random.randint(100, 1820)
        ph_2 = -200
        pw_2 = random.randint(100, 1820)
        pw_3 = random.randint(100, 1820)
        ph_3 = -300
        pw_4 = -200
        ph_4 = player_pos.y
        if event.type == py.MOUSEBUTTONDOWN:
            if button_fon.collidepoint(event.pos) and event.button == 1:
                start_time = py.time.get_ticks()
                player_pos = player.get_rect(center=(w // 2, h - 250))

    else:
        check = True
        pau = False
        screen.blit(fon, (0, 0))
        screen.blit(player, player_pos)
        screen.blit(timer_surf, (10, 10))
        if mins < 2:
            # обработка контактного урона и неуязвимости при получении урона
            if player_pos.colliderect(fireball_pos_1):
                if not player_invulnerable:
                    start_time += 30000
                    player_invulnerable = True
                    start_invulnerable_time = py.time.get_ticks()
                if player_invulnerable:
                    invulnerable_time = py.time.get_ticks()
                    if invulnerable_time - start_invulnerable_time >= 1000:
                        player_invulnerable = False

            if gen_1 == 1:
                ph_1 += 7
                fireball_pos_1 = fireball.get_rect(center=(pw_1, ph_1))
                if 200 < pw_1 < 1725:
                    if ph_1 >= h - 250:
                        gen_1 = 0
                else:
                    if ph_1 >= h:
                        gen_1 = 0
            else:
                pw_1 = random.randint(100, 1820)
                ph_1 = 0
                fireball_pos_1 = fireball.get_rect(center=(pw_1, ph_1))
                gen_1 = 1

            screen.blit(fireball, fireball_pos_1)

            if sec >= 15:
                # обработка контактного урона и неуязвимости при получении урона
                if player_pos.colliderect(fireball_pos_2):
                    if not player_invulnerable:
                        start_time += 30000
                        player_invulnerable = True
                        start_invulnerable_time = py.time.get_ticks()
                    if player_invulnerable:
                        invulnerable_time = py.time.get_ticks()
                        if invulnerable_time - start_invulnerable_time >= 1000:
                            player_invulnerable = False

                if gen_2 == 1:
                    ph_2 += 7
                    fireball_pos_2 = fireball.get_rect(center=(pw_2, ph_2))
                    if 200 < pw_2 < 1725:
                        if ph_2 >= h - 250:
                            gen_2 = 0
                    else:
                        if ph_2 >= h:
                            gen_2 = 0
                else:
                    pw_2 = random.randint(100, 1820)
                    ph_2 = -200
                    fireball_pos_2 = fireball.get_rect(center=(pw_2, ph_2))
                    gen_2 = 1

                screen.blit(fireball, fireball_pos_2)

            if sec < 15:
                ph_2 = -200
                pw_2 = random.randint(100, 1820)

            if sec >= 30:
                # обработка контактного урона и неуязвимости при получении урона
                if player_pos.colliderect(fireball_pos_3):
                    if not player_invulnerable:
                        start_time += 30000
                        player_invulnerable = True
                        start_invulnerable_time = py.time.get_ticks()
                    if player_invulnerable:
                        invulnerable_time = py.time.get_ticks()
                        if invulnerable_time - start_invulnerable_time >= 1000:
                            player_invulnerable = False

                if gen_3 == 1:
                    ph_3 += 7
                    fireball_pos_3 = fireball.get_rect(center=(pw_3, ph_3))
                    if 200 < pw_3 < 1725:
                        if ph_3 >= h - 250:
                            gen_3 = 0
                    else:
                        if ph_3 >= h:
                            gen_3 = 0
                else:
                    pw_3 = random.randint(100, 1820)
                    ph_3 = -300
                    fireball_pos_3 = fireball.get_rect(center=(pw_3, ph_3))
                    gen_3 = 1

                screen.blit(fireball, fireball_pos_3)

            if sec < 30:
                ph_3 = -300
                pw_3 = random.randint(100, 1820)

            if mins == 1:
                if player_pos.colliderect(fireball_pos_4):
                    if not player_invulnerable:
                        start_time += 30000
                        player_invulnerable = True
                        start_invulnerable_time = py.time.get_ticks()
                    if player_invulnerable:
                        invulnerable_time = py.time.get_ticks()
                        if invulnerable_time - start_invulnerable_time >= 1000:
                            player_invulnerable = False

                if gen_4 == 1:
                    if pw == 1:
                        pw_4 += 10
                        fireball_pos_4 = fireball.get_rect(center=(pw_4, ph_4))
                        if pw_4 >= 1920:
                            gen_4 = 0
                    else:
                        pw_4 -= 10
                        fireball_pos_4 = fireball.get_rect(center=(pw_4, ph_4))
                        if pw_4 <= -200:
                            gen_4 = 0


                else:
                    ph_4 = player_pos.y
                    pw = random.randint(1, 2)
                    if pw == 1:
                        pw_4 = -200
                    else:
                        pw_4 = 2100
                    fireball_pos_4 = fireball.get_rect(center=(pw_4, ph_4))
                    gen_4 = 1

                screen.blit(fireball, fireball_pos_4)


            if mins < 1:
                ph_4 = player_pos.y
                if pw == 1:
                    pw_4 = -200
                else:
                    pw_4 = 2100

    py.display.flip()
    clock.tick(60)