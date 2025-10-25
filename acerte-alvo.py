# Baixar o Pygame e Importar o Pygame
import pygame
import random

#inicia o o Pygame
pygame.init()

#variaveis Relevantes para o jogo
ALTURA_TELA = 600
LARGURA_TELA = 800

tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Acerte o Alvo!")

# Cores
PRETO = (0 ,0, 0)
BRANCO = (255,255, 255)
VERMELHO = (255,0, 0)

relogio = pygame.time.Clock()
rodando = True


tamanho_alvo = 50


#         onde ele vai estar
alvo_rect = pygame.Rect(375, 275, tamanho_alvo, tamanho_alvo)

pontuacao = 0
fonte = pygame.font.SysFont("bahnschrift", 35)

while rodando:

    #1. Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.MOUSEBUTTONDOWN:
            if alvo_rect.collidepoint(evento.pos):
                alvo_rect.x = random.randrange(0, LARGURA_TELA- tamanho_alvo)
                alvo_rect.y = random.randrange(0, ALTURA_TELA - tamanho_alvo)

                alvo_rect.width = random.randrange(20, 300)
                alvo_rect.height = random.randrange(20, 300)
                pontuacao += 1 
pygame.mixer.init()

    tela.fill(PRETO)

    pygame.draw.rect(tela, VERMELHO, alvo_rect)

    texto_pontos = fonte.render(f"Pontos: {pontuacao}", True, BRANCO)

    tela.blit(texto_pontos, (10, 10))

    pygame.display.flip()
   
    relogio.tick(60)

pygame.quit()