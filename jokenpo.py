import pygame
import sys
import random

pygame.init()

# Tamanho da tela
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jo Ken Po Interativo")

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 200)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
GRAY = (150, 150, 150)

# Fontes
font = pygame.font.SysFont(None, 50)
font_big = pygame.font.SysFont(None, 80)

# Sons
som_papel = pygame.mixer.Sound("sons/som_papel.wav")
som_pedra = pygame.mixer.Sound("sons/som_pedra.wav")
som_tesoura = pygame.mixer.Sound("sons/som_tesoura.wav")
som_vitoria = pygame.mixer.Sound("sons/som_vitoria.wav")
som_derrota = pygame.mixer.Sound("sons/som_derrota.wav")
som_empate = pygame.mixer.Sound("sons/som_empate.wav")
som_click = pygame.mixer.Sound("sons/click.wav")

# Música de fundo
pygame.mixer.music.load("sons/fundo.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)  # Loop infinito

# Contadores
vitorias = 0
derrotas = 0
empates = 0

# Imagens
background = pygame.image.load("imagens/fundo.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

img_vitoria = pygame.image.load("imagens/vitoria.png")
img_empate = pygame.image.load("imagens/empate.png")
img_derrota = pygame.image.load("imagens/derrota.png")

img_vitoria_big = pygame.transform.scale(img_vitoria, (300, 300))
img_empate_big = pygame.transform.scale(img_empate, (300, 300))
img_derrota_big = pygame.transform.scale(img_derrota, (300, 300))

img_pedra = pygame.image.load("imagens/pedra.png")
img_papel = pygame.image.load("imagens/papel.png")
img_tesoura = pygame.image.load("imagens/tesoura.png")

# Botões clicáveis
img_pedra_btn = pygame.transform.scale(img_pedra, (150, 150))
img_papel_btn = pygame.transform.scale(img_papel, (150, 150))
img_tesoura_btn = pygame.transform.scale(img_tesoura, (150, 150))

rect_pedra = img_pedra_btn.get_rect(center=(200, 450))
rect_papel = img_papel_btn.get_rect(center=(400, 450))
rect_tesoura = img_tesoura_btn.get_rect(center=(600, 450))


# Funções
def desenhar_texto(texto, cor, x, y, fonte=font):
    img = fonte.render(texto, True, cor)
    screen.blit(img, (x, y))


def contador_321():
    for i in [3, 2, 1]:
        screen.blit(background, (0, 0))
        desenhar_texto(str(i), BLACK, WIDTH//2 - 20, HEIGHT//2 - 50, font_big)
        pygame.display.flip()
        pygame.time.delay(700)


def som_escolha(player, computador, resultado_jogo):
    if resultado_jogo == "empate":
        som = som_pedra if player == "pedra" else som_papel if player == "papel" else som_tesoura
        som.play()
    else:
        vencedor = player if resultado_jogo == "vitoria" else computador
        som = som_pedra if vencedor == "pedra" else som_papel if vencedor == "papel" else som_tesoura
        som.play()


def resultado(player, computador):
    global vitorias, derrotas, empates
    if player == computador:
        empates += 1
        return "empate"
    elif (player == "pedra" and computador == "tesoura") or \
         (player == "papel" and computador == "pedra") or \
         (player == "tesoura" and computador == "papel"):
        vitorias += 1
        return "vitoria"
    else:
        derrotas += 1
        return "derrota"


def botao_interativo(texto, x, y, largura, altura, cor_normal, cor_hover):
    mouse = pygame.mouse.get_pos()
    retangulo = pygame.Rect(x, y, largura, altura)

    # Checar hover
    if retangulo.collidepoint(mouse):
        pygame.draw.rect(screen, cor_hover, retangulo)
    else:
        pygame.draw.rect(screen, cor_normal, retangulo)

    # Texto centralizado
    txt = font.render(texto, True, BLACK)
    screen.blit(txt, (x + (largura - txt.get_width()) // 2,
                      y + (altura - txt.get_height()) // 2))
    return retangulo


def tela_resultado(resultado_jogo):
    while True:
        screen.blit(background, (0, 0))

        # Imagem do resultado
        if resultado_jogo == "vitoria":
            desenhar_texto("VITÓRIA!", GREEN, WIDTH//2 - 130, HEIGHT//2 - 270, font_big)
            screen.blit(img_vitoria_big, (WIDTH//2 - 150, HEIGHT//2 - 220))
        elif resultado_jogo == "empate":
            desenhar_texto("EMPATE!", BLUE, WIDTH//2 - 130, HEIGHT//2 - 270, font_big)
            screen.blit(img_empate_big, (WIDTH//2 - 150, HEIGHT//2 - 220))
        else:
            desenhar_texto("DERROTA!", RED, WIDTH//2 - 140, HEIGHT//2 - 270, font_big)
            screen.blit(img_derrota_big, (WIDTH//2 - 150, HEIGHT//2 - 220))

        # Botões mais para cima
        btn_cont = botao_interativo("Continuar", WIDTH//2 - 100, 350, 200, 60, GRAY, WHITE)
        btn_menu = botao_interativo("Menu Principal", WIDTH//2 - 100, 430, 200, 60, GRAY, WHITE)
        btn_gameover = botao_interativo("Game Over", WIDTH//2 - 100, 510, 200, 60, GRAY, WHITE)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                som_click.play()
                if btn_cont.collidepoint(event.pos):
                    return "continuar"
                elif btn_menu.collidepoint(event.pos):
                    return "menu"
                elif btn_gameover.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()


def mostrar_jogo(player, computador, resultado_jogo):
    img_player_small = pygame.transform.scale(pygame.image.load(f"imagens/{player}.png"), (120, 120))
    img_computador_small = pygame.transform.scale(pygame.image.load(f"imagens/{computador}.png"), (120, 120))

    # Posições finais
    y_final_computador = HEIGHT // 2 - 120
    y_final_player = HEIGHT // 2 + 100

    # Posições iniciais (fora da tela)
    y_computador = -150  # Vem de cima
    y_player = HEIGHT + 150  # Vem de baixo

    # Animação das escolhas
    clock = pygame.time.Clock()
    while y_computador < y_final_computador or y_player > y_final_player:
        screen.blit(background, (0, 0))
        desenhar_texto(f"Vitórias: {vitorias}  Derrotas: {derrotas}  Empates: {empates}", BLUE, 150, 50)

        if y_computador < y_final_computador:
            y_computador += 10
        if y_player > y_final_player:
            y_player -= 10

        screen.blit(img_computador_small, (WIDTH//2 - 60, y_computador))
        screen.blit(img_player_small, (WIDTH//2 - 60, y_player))

        pygame.display.flip()
        clock.tick(60)

    som_escolha(player, computador, resultado_jogo)
    pygame.time.delay(1000)

    if resultado_jogo == "vitoria":
        som_vitoria.play()
    elif resultado_jogo == "empate":
        som_empate.play()
    else:
        som_derrota.play()

    return tela_resultado(resultado_jogo)


def tela_jogo():
    global vitorias, derrotas, empates
    while True:
        screen.blit(background, (0, 0))
        desenhar_texto("Escolha sua jogada!", BLACK, WIDTH//2 - 180, 80)

        # Mostrar botões
        screen.blit(img_pedra_btn, rect_pedra)
        screen.blit(img_papel_btn, rect_papel)
        screen.blit(img_tesoura_btn, rect_tesoura)

        # Mostrar placar
        desenhar_texto(f"Vitórias: {vitorias}  Derrotas: {derrotas}  Empates: {empates}", BLUE, 150, 250)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = pygame.mouse.get_pos()
                if rect_pedra.collidepoint(pos):
                    escolha = "pedra"
                elif rect_papel.collidepoint(pos):
                    escolha = "papel"
                elif rect_tesoura.collidepoint(pos):
                    escolha = "tesoura"
                else:
                    continue

                som_click.play()
                contador_321()
                computador = random.choice(["pedra", "papel", "tesoura"])
                resultado_jogo = resultado(escolha, computador)
                acao = mostrar_jogo(escolha, computador, resultado_jogo)

                if acao == "menu":
                    vitorias = derrotas = empates = 0  # Reset contagem
                    return


def tela_menu():
    while True:
        screen.blit(background, (0, 0))
        desenhar_texto("Jo Ken Po Interativo", BLACK, WIDTH//2 - 220, 150, font_big)

        btn_play = botao_interativo("Play", WIDTH//2 - 100, 300, 200, 60, GRAY, WHITE)
        btn_exit = botao_interativo("Exit", WIDTH//2 - 100, 380, 200, 60, GRAY, WHITE)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                som_click.play()
                if btn_play.collidepoint(event.pos):
                    tela_jogo()
                elif btn_exit.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()


# Executa o jogo
tela_menu()
