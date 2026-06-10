import pygame
import random
from recursos.funcoes import inicializarBancoDeDados, limpar_tela, escreverDados, maior_pontuador
from recursos.trabalho import calcular_bonus
limpar_tela()
inicializarBancoDeDados()
nome_maior, maior_pontos, dataJogada, horaJogada = maior_pontuador()
pygame.init()

while True:
    nome = input("Nickname: ")
    if len(nome) > 0: 
        break
    else:
        print("Nome Inválido!")
        
tamanho = (1000,700)
icone  = pygame.image.load("bases/icone.png")
pygame.display.set_icon(icone)
pygame.display.set_caption("Naruto Game")
relogio = pygame.time.Clock()
tela = pygame.display.set_mode( tamanho ) 
branco = (255, 255, 255)
preto = (0, 0, 0)

fundo = pygame.image.load("bases/background.png")
largura_fundo = fundo.get_width()
fundoDead = pygame.image.load("bases/backgroundDead.png")
fundoStart = pygame.image.load("bases/backgroundStart.png")

iron = pygame.image.load("bases/naruto.png")
iron = pygame.transform.scale(iron, (130,130))
chidori = pygame.image.load("bases/chidori.png")
chidori = pygame.transform.scale(chidori, (110,110))
chidoriSound = pygame.mixer.Sound("bases/chidori.mp3")
chidoriSound.set_volume(0.2)
explosaoSound = pygame.mixer.Sound("bases/explosao.wav")
pygame.mixer.music.load("bases/narutosound.mp3")
pygame.mixer.music.set_volume(0.5)
fonteMenu = pygame.font.SysFont("comicsans",18)

def jogar():
    fundoMov1 = 0
    fundoMov2 = largura_fundo
    posicaoXPersona = 0
    posicaoYPersona = 60
    movimentoYPersona  = 0
    velocidadeMovPersona = 5
    posicaoXchidori = 1000
    posicaoYchidori = 100
    velocidadechidori = 2
    pontos = 0
    bonus = 0
    estrelaX = 500
    estrelaY = 300
    raio_sol = 40
    aumentando = True
    pygame.mixer.Sound.play(chidoriSound)
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)
    dificuldade = 20
    pausado = False
    
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                quit()

            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                pygame.quit()
                quit()

            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                pausado = not pausado

            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_UP:
                movimentoYPersona = -velocidadeMovPersona
    
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_DOWN:
                movimentoYPersona = velocidadeMovPersona
            elif evento.type == pygame.KEYUP and evento.key == pygame.K_UP:
                movimentoYPersona = 0
            elif evento.type == pygame.KEYUP and evento.key == pygame.K_DOWN:
                movimentoYPersona = 0

        if pausado:
                texto_pause = fonteMenu.render("PAUSE", True, branco)
                x = (1000 - texto_pause.get_width()) // 2
                y = (700 - texto_pause.get_height()) // 2
                tela.blit(texto_pause, (x,y))
                pygame.display.update()
                relogio.tick(60)
                continue

        estrelaX += random.randint(-2, 2)
        estrelaY += random.randint(-2, 2)

        if aumentando:
            raio_sol += 0.2
        else:
            raio_sol -= 0.2
        if raio_sol >= 55:
            aumentando = False
        if raio_sol <= 35:
            aumentando = True
            

                         
        posicaoYPersona = posicaoYPersona + movimentoYPersona            
        if posicaoXPersona < 0 :
            posicaoXPersona = 0
        elif posicaoXPersona > 685:
            posicaoXPersona = 685
        if posicaoYPersona < 0 :
            posicaoYPersona = 0
        elif posicaoYPersona > 650:
            posicaoYPersona = 650
            
            
        posicaoXchidori = posicaoXchidori - velocidadechidori
        if posicaoXchidori < -60:
            pygame.mixer.Sound.play(chidoriSound)
            chidoriSound.set_volume(0.2)
            posicaoXchidori = 1000
            pontos = pontos + 1
            bonus = calcular_bonus(pontos)
            velocidadechidori = velocidadechidori + 1
            posicaoYchidori = random.randint(0,675)
                            
        tela.fill(branco)
        tela.blit(fundo, (fundoMov1,0) )
        tela.blit(fundo, (fundoMov2,0) )
        fundoMov1 -= 1
        fundoMov2 -= 1
        if fundoMov1 <= -largura_fundo:
           fundoMov1 = largura_fundo
        if fundoMov2 <= -largura_fundo:
           fundoMov2 = largura_fundo
        pygame.draw.circle(tela,(255,255,0),(920,80),int(raio_sol))
        pygame.draw.circle(tela,(255,255,255),(estrelaX, estrelaY),8)
        
        tela.blit(iron, (posicaoXPersona,posicaoYPersona))
        tela.blit( chidori, (posicaoXchidori, posicaoYchidori) )
        texto = fonteMenu.render("Pontos: "+str(pontos), True, branco)
        tela.blit(texto, (700,15))
        texto_bonus = fonteMenu.render("Bonus: " +str(bonus), True, branco)
        tela.blit(texto_bonus, (700,40))
        texto_pause = fonteMenu.render("Pressione espaço para pausar o jogo", True, branco)
        tela.blit(texto_pause, (10,670))

        pixelsPersonaX = list(range(posicaoXPersona, posicaoXPersona+80))
        pixelsPersonaY = list(range(posicaoYPersona, posicaoYPersona+80))
        pixelschidoriX = list(range(posicaoXchidori, posicaoXchidori + 60))
        pixelschidoriY = list(range(posicaoYchidori, posicaoYchidori + 60))
        if  len( list( set(pixelschidoriY).intersection(set(pixelsPersonaY))) ) > dificuldade:
            if len( list( set(pixelschidoriX).intersection(set(pixelsPersonaX))   ) )  > dificuldade:
                escreverDados(nome, pontos)
                dead()
                
        #print("Ainda vivo")
        
        pygame.display.update()
        relogio.tick(60)

def dead():
    pygame.mixer.music.stop()
    pygame.mixer.Sound.play(explosaoSound)
    larguraButtonStart = 150
    alturaButtonStart  = 40
    larguraButtonQuit = 150
    alturaButtonQuit  = 40
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                quit()
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if startButton.collidepoint(evento.pos):
                    larguraButtonStart = 140
                    alturaButtonStart  = 35
                if quitButton.collidepoint(evento.pos):
                    larguraButtonQuit = 140
                    alturaButtonQuit  = 35

                
            elif evento.type == pygame.MOUSEBUTTONUP:
                # Verifica se o clique foi dentro do retângulo
                if startButton.collidepoint(evento.pos):
                    #pygame.mixer.music.play(-1)
                    larguraButtonStart = 150
                    alturaButtonStart  = 40
                    jogar()
                if quitButton.collidepoint(evento.pos):
                    #pygame.mixer.music.play(-1)
                    larguraButtonQuit = 150
                    alturaButtonQuit  = 40
                    quit()
            
        tela.fill(branco)
        tela.blit(fundoDead, (0,0))
        startButton = pygame.draw.rect(tela, branco, (10,10, larguraButtonStart, alturaButtonStart), border_radius=15)
        startTexto = fonteMenu.render("Iniciar Game", True, preto)
        tela.blit(startTexto, (25,12))
        
        quitButton = pygame.draw.rect(tela, branco, (10,60, larguraButtonQuit, alturaButtonQuit), border_radius=15)
        quitTexto = fonteMenu.render("Sair do Game", True, preto)
        tela.blit(quitTexto, (25,62))

        texto_recorde = fonteMenu.render(f"Recorde: {nome_maior} - {maior_pontos}",True,branco)
        tela.blit(texto_recorde, (350,20))

        pygame.display.update()
        relogio.tick(60)


def boas_vindas():

    larguraButtonStart = 250
    alturaButtonStart = 60

    while True:

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                pygame.quit()
                quit()

            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                pygame.quit()
                quit()

            elif evento.type == pygame.MOUSEBUTTONUP:

                if startButton.collidepoint(evento.pos):
                    return

        tela.fill(preto)

        titulo = pygame.font.SysFont("comicsans", 40)
        fonte_texto = pygame.font.SysFont("comicsans", 24)
        texto_titulo = titulo.render(f"Bem-vindo, {nome}!",True,branco)
        texto1 = fonte_texto.render("Objetivo: Desvie dos chidoris pelo maior tempo possível.",True,branco)
        texto2 = fonte_texto.render("Use as setas CIMA e BAIXO para movimentar o personagem.",True,branco)
        texto3 = fonte_texto.render("Pressione SPACE para pausar o jogo.",True,branco)
        texto_recorde = fonte_texto.render(f"Recordista: {nome_maior} | {maior_pontos} pontos",True,branco)
        texto_data = fonte_texto.render(f"Data: {dataJogada} | Hora: {horaJogada}",True,branco)

        tela.blit(texto_titulo, (330, 100))
        tela.blit(texto1, (220, 220))
        tela.blit(texto2, (180, 270))
        tela.blit(texto3, (300, 320))
        tela.blit(texto_recorde, (250, 420))
        tela.blit(texto_data, (300, 470))

        startButton = pygame.draw.rect(tela,branco,(375, 580, larguraButtonStart, alturaButtonStart),border_radius=15)
        texto_botao = fonte_texto.render("INICIAR PARTIDA",True,preto)

        tela.blit(texto_botao, (390, 590))
        pygame.display.update()
        relogio.tick(60)



def start():
    larguraButtonStart = 150
    alturaButtonStart  = 40
    larguraButtonQuit = 150
    alturaButtonQuit  = 40
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                quit()
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if startButton.collidepoint(evento.pos):
                    larguraButtonStart = 140
                    alturaButtonStart  = 35
                if quitButton.collidepoint(evento.pos):
                    larguraButtonQuit = 140
                    alturaButtonQuit  = 35

                
            elif evento.type == pygame.MOUSEBUTTONUP:
                
                if startButton.collidepoint(evento.pos):
                    larguraButtonStart = 150
                    alturaButtonStart  = 40
                    jogar()
                if quitButton.collidepoint(evento.pos):
                    larguraButtonQuit = 150
                    alturaButtonQuit  = 40
                    quit()
            
        tela.fill(branco)
        tela.blit(fundoStart, (0,0))
        startButton = pygame.draw.rect(tela, branco, (10,10, larguraButtonStart, alturaButtonStart), border_radius=15)
        startTexto = fonteMenu.render("Iniciar Game", True, preto)
        tela.blit(startTexto, (25,12))
        
        quitButton = pygame.draw.rect(tela, branco, (10,60, larguraButtonQuit, alturaButtonQuit), border_radius=15)
        quitTexto = fonteMenu.render("Sair do Game", True, preto)
        tela.blit(quitTexto, (25,62))
        texto = fonteMenu.render(f"The Best - {nome_maior} - {maior_pontos} - {dataJogada} - {horaJogada} ", True, branco)
        tela.blit(texto, (480,15))
        

        pygame.display.update()
        relogio.tick(60)
boas_vindas()           
start()