from random import randint
from sprites.nave import Nave
from sprites.asteroide import Asteroide

# --- Configuração do Jogo ---
WIDTH = 800
HEIGHT = 600
TITLE = "Asteroides"

status_do_jogo = "menu"

asteroides: list[Asteroide] = []

botao_iniciar = Actor("botao_iniciar", (WIDTH // 2, HEIGHT // 2 - 30))
botao_sair = Actor("sair", (WIDTH // 2, HEIGHT // 2 + 120))
botao_mudo = Actor("volume_off", (WIDTH - 40, 40))


mouse_sobre_iniciar = False
mouse_sobre_sair = False
mouse_sobre_botao_mudo = False

mutado = False

def play_musica_menu():
    music.play("menu_fundo")
    music.set_volume(0.5)


play_musica_menu()

def gerar_asteroide():
    global nivel, status_do_jogo

    if status_do_jogo == "jogando":
        largura = 88
        x = randint(largura, WIDTH - largura)
        y = 0

        asteroides.append(Asteroide("asteroide", (x, y), nivel))

        min_delay = 0.3
        max_delay = 3.0
        delay = max(min_delay, max_delay - nivel * 0.5)

        clock.schedule_unique(gerar_asteroide, delay)

def iniciar_jogo():
    global score, lives, nivel, nave_pos_inicial_x, nave_pos_inicial_y, nave, mutado
    music.stop()

    score = 0
    lives = 3
    nivel = 1

    nave_pos_inicial_x = WIDTH // 2
    nave_pos_inicial_y = HEIGHT - 70

    nave = Nave("nave", (nave_pos_inicial_x, nave_pos_inicial_y))

    gerar_asteroide()
    
    if not mutado:
        music.play("jogo_fundo")
        music.set_volume(0.5)


def fim_de_jogo():
    global status_do_jogo

    status_do_jogo = "fim"
    music.stop()

    if not mutado:
        music.play("fim_fundo")
        music.set_volume(0.5)


def mostrar_painel():
    screen.draw.text(f"Score: {score}", (10, 10), color="white")
    screen.draw.text(f"Lives: {lives}", (10, 30), color="white")
    screen.draw.text(f"Nivel: {nivel}", (700, 10), color="white")


def draw():
    screen.clear()

    if status_do_jogo == "menu":
        screen.blit("menu_fundo", (0, 0))
        botao_iniciar.draw()
        botao_sair.draw()
        botao_mudo.draw()


    elif status_do_jogo == "jogando":
        screen.blit("fundo", (0, 0))
        mostrar_painel()

        nave.draw()

        for laser in nave.lasers:
            laser.draw()

        for asteroide in asteroides:
            asteroide.draw()

    elif status_do_jogo == "fim":
        screen.blit("fim", (0, -60))
        
        screen.blit("fim", (0, -60))
        botao_iniciar.image = "para_menu"
        botao_iniciar.y = 560
        botao_iniciar.x = 110
        botao_iniciar.draw()
        botao_sair.y = 560
        botao_sair.x = 755
        botao_sair.draw()
        botao_mudo.draw()

def update(dt):
    global lives, score, nivel, status_do_jogo

    if status_do_jogo == "jogando":
        nave.atualizar_nave(keyboard, WIDTH, HEIGHT)

        # atualizar lasers
        for laser in nave.lasers[:]:
            laser.atualizar_laser(WIDTH, HEIGHT, nave.lasers)

        # atualizar asteroides
        for asteroide in asteroides[:]:
            if asteroide.explodindo:
                asteroide.tempo_explosao -= dt

                if asteroide.tempo_explosao <= 0:
                    asteroides.remove(asteroide)

            else:
                asteroide.atualizar_asteroide(WIDTH, HEIGHT, asteroides)

            # 🚀 colisão nave x asteroide
            if nave._rect.colliderect(asteroide._rect) and not asteroide.explodindo:
                if not mutado:
                    sounds.dano.play()

                lives -= 1

                if lives == 0:
                    fim_de_jogo()

                asteroides.remove(asteroide)
                print("Nave atingida! Vidas:", lives)

                continue

            # 💥 colisão laser x asteroide
            for laser in nave.lasers[:]:
                if laser._rect.colliderect(asteroide._rect) and not asteroide.explodindo:
                    if not mutado:
                        sounds.explosao.play()

                    asteroide.image = "explosao"
                    asteroide.explodindo = True
                    asteroide.tempo_explosao = 0.2

                    score += 10

                    if score % 100 == 0:
                        nivel += 1

                    nave.lasers.remove(laser)

                    print("Asteroide destruído! Score:", score)

                    break


def on_key_down(key):
    if key == keys.SPACE:
        if not mutado:
            nave.atirar(sounds)

        else:
            nave.atirar()

def on_mouse_move(pos):
    global mouse_sobre_iniciar, mouse_sobre_sair, mouse_sobre_botao_mudo

    # Botão iniciar
    if botao_iniciar.collidepoint(pos):
        if not mouse_sobre_iniciar:
            if not mutado:
                sounds.mouse_encima.play()

            mouse_sobre_iniciar = True
    else:
        mouse_sobre_iniciar = False

    # Botão sair
    if botao_sair.collidepoint(pos):
        if not mouse_sobre_sair:
            if not mutado:
                sounds.mouse_encima.play()

            mouse_sobre_sair = True
    else:
        mouse_sobre_sair = False
    
    #Botão mudo
    if botao_mudo.collidepoint(pos):
        if not mouse_sobre_botao_mudo:
            if not mutado:
                sounds.mouse_encima.play()

            mouse_sobre_botao_mudo = True
    else:
        mouse_sobre_botao_mudo = False
        

def on_mouse_down(pos, button):
    global status_do_jogo, mutado

    if status_do_jogo == "menu" or status_do_jogo == "fim":
        # Botão iniciar
        if botao_iniciar.collidepoint(pos) and button == mouse.LEFT:
            if not mutado:
                sounds.clique.play()

            status_do_jogo = "jogando"
            iniciar_jogo()

        # Botão sair
        elif botao_sair.collidepoint(pos) and button == mouse.LEFT:
            if not mutado:
                sounds.clique.play()

            clock.schedule_unique(quit, 0.5)

        elif botao_mudo.collidepoint(pos) and button == mouse.LEFT:
            sounds.clique.play()

            if mutado:
                if status_do_jogo == "menu":
                    play_musica_menu()

                else:
                    music.play("fim_fundo")
                    music.set_volume(0.5)   

                mutado = False
                botao_mudo.image = "volume_off"

            else:
                mutado = True
                botao_mudo.image = "volume_on"

                music.stop()