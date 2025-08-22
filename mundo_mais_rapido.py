import pygame
import sys
import random
import time

# Inicializar o pygame
pygame.init()

# Configurações da tela
LARGURA, ALTURA = 1000, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("O Mundo Mais Rápido")

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
AZUL = (0, 100, 255)
VERDE = (0, 180, 0)
VERMELHO = (255, 50, 50)
CINZA = (200, 200, 200)
AZUL_CLARO = (100, 180, 255)

# Fontes
fonte_titulo = pygame.font.SysFont("Arial", 48, bold=True)
fonte_subtitulo = pygame.font.SysFont("Arial", 32, bold=True)
fonte_normal = pygame.font.SysFont("Arial", 24)
fonte_texto = pygame.font.SysFont("Arial", 30)

# Textos para as matérias
textos = {
    "História": {
        "Humanismo": "O Humanismo foi um movimento intelectual e cultural que surgiu durante o Renascimento, colocando o ser humano no centro das preocupações. Valorizava a razão, a educação clássica e o potencial humano. Os humanistas estudavam textos antigos gregos e romanos, promovendo ideias de liberdade individual e pensamento crítico. Este movimento preparou o terreno para a Reforma Protestante e o desenvolvimento da ciência moderna.",
        "Revolução Francesa": "A Revolução Francesa foi um período de transformação social e política na França entre 1789 e 1799. Teve como lema 'Liberdade, Igualdade, Fraternidade' e resultou no fim da monarquia absoluta, na ascensão da burguesia e na criação de repúblicas. A revolução espalhou ideias democráticas por toda a Europa e influenciou movimentos de independência nas Américas."
    },
    "Geografia": {
        "Globalização": "A globalização é o processo de integração econômica, cultural e social em escala mundial. Caracteriza-se pelo aumento do comércio internacional, fluxos de informação e mobilidade humana. As inovações tecnológicas, especialmente em transporte e comunicação, aceleraram este processo. A globalização traz benefícios como acesso a produtos e culturas diversificadas, mas também desafios como desigualdades e homogeneização cultural.",
        "Climatologia": "A climatologia estuda os padrões climáticos ao longo do tempo, incluindo fatores como temperatura, precipitação, pressão atmosférica e ventos. O clima difere do tempo meteorológico por considerar médias de longa duração. As mudanças climáticas recentes, atribuídas principalmente às atividades humanas, tornaram esta área do conhecimento cada vez mais relevante para políticas públicas e planejamento socioeconômico."
    },
    "Filosofia": {
        "Existencialismo": "O existencialismo é uma corrente filosófica que enfatiza a existência individual, a liberdade e a responsabilidade humana. Surgiu no século XX com pensadores como Sartre, que afirmava que 'a existência precede a essência'. Os existencialistas defendem que os seres humanos definem seu significado através de suas escolhas e ações, num mundo sem propósito intrínseco.",
        "Ética": "A ética é o ramo da filosofia que estuda os fundamentos da moralidade, distinguindo entre comportamento certo e errado. Aborda conceitos como virtude, dever, consequencialismo e deontologia. Diferentes tradições filosóficas propõem diversas bases para a ação moral, desde o imperativo categórico kantiano até a ética utilitarista de Bentham e Mill."
    }
}

# Velocidades disponíveis (palavras por minuto)
velocidades = [100, 200, 300, 400, 500, 600]

# Estado do jogo
estado = "menu_principal"
materia_selecionada = None
tema_selecionado = None
velocidade_selecionada = None
texto_atual = ""
palavras = []
indice_palavra = 0
tempo_por_palavra = 0
ultimo_tempo = 0
contagem_regressiva = 5
ultimo_tempo_contagem = time.time()

# Botões
class Botao:
    def __init__(self, x, y, largura, altura, texto, cor=AZUL, cor_hover=AZUL_CLARO):
        self.rect = pygame.Rect(x, y, largura, altura)
        self.texto = texto
        self.cor = cor
        self.cor_hover = cor_hover
        self.cor_atual = cor
        
    def desenhar(self, superficie):
        pygame.draw.rect(superficie, self.cor_atual, self.rect, border_radius=10)
        pygame.draw.rect(superficie, PRETO, self.rect, 2, border_radius=10)
        
        texto_surface = fonte_normal.render(self.texto, True, BRANCO)
        texto_rect = texto_surface.get_rect(center=self.rect.center)
        superficie.blit(texto_surface, texto_rect)
        
    def verificar_clique(self, pos):
        return self.rect.collidepoint(pos)
    
    def verificar_hover(self, pos):
        self.cor_atual = self.cor_hover if self.rect.collidepoint(pos) else self.cor

# Função para dividir texto em palavras
def dividir_texto(texto):
    return texto.split()

# Função para voltar ao menu anterior
def voltar():
    global estado
    if estado == "selecao_tema":
        estado = "selecao_materia"
    elif estado == "selecao_velocidade":
        estado = "selecao_tema"
    elif estado == "jogando":
        estado = "selecao_velocidade"

# Loop principal
executando = True
relogio = pygame.time.Clock()

while executando:
    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False
            
        if evento.type == pygame.MOUSEBUTTONDOWN:
            pos_mouse = pygame.mouse.get_pos()
            
            # Navegação entre menus
            if estado == "menu_principal":
                if botao_comecar.verificar_clique(pos_mouse):
                    estado = "selecao_materia"
                elif botao_sair.verificar_clique(pos_mouse):
                    executando = False
                    
            elif estado == "selecao_materia":
                for materia, botao in botoes_materias.items():
                    if botao.verificar_clique(pos_mouse):
                        materia_selecionada = materia
                        estado = "selecao_tema"
                        break
                if botao_voltar.verificar_clique(pos_mouse):
                    estado = "menu_principal"
                    
            elif estado == "selecao_tema":
                for tema, botao in botoes_temas.items():
                    if botao.verificar_clique(pos_mouse):
                        tema_selecionado = tema
                        estado = "selecao_velocidade"
                        break
                if botao_voltar.verificar_clique(pos_mouse):
                    voltar()
                    
            elif estado == "selecao_velocidade":
                for velocidade, botao in botoes_velocidades.items():
                    if botao.verificar_clique(pos_mouse):
                        velocidade_selecionada = velocidade
                        estado = "contagem_regressiva"
                        texto_atual = textos[materia_selecionada][tema_selecionado]
                        palavras = dividir_texto(texto_atual)
                        indice_palavra = 0
                        tempo_por_palavra = 60 / velocidade_selecionada
                        ultimo_tempo_contagem = time.time()
                        break
                if botao_voltar.verificar_clique(pos_mouse):
                    voltar()
                    
            elif estado == "jogando":
                if botao_voltar.verificar_clique(pos_mouse):
                    voltar()
                    
            elif estado == "fim":
                if botao_novamente.verificar_clique(pos_mouse):
                    estado = "selecao_materia"
                elif botao_menu_principal.verificar_clique(pos_mouse):
                    estado = "menu_principal"
    
    # Atualização
    mouse_pos = pygame.mouse.get_pos()
    
    # Renderização
    tela.fill(BRANCO)
    
    if estado == "menu_principal":
        # Título
        titulo = fonte_titulo.render("O Mundo Mais Rápido", True, AZUL)
        tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 100))
        
        # Instrução
        instrucao = fonte_normal.render("Exercite sua velocidade de leitura e compreensão", True, PRETO)
        tela.blit(instrucao, (LARGURA//2 - instrucao.get_width()//2, 180))
        
        # Botões
        botao_comecar = Botao(LARGURA//2 - 150, 250, 300, 60, "COMEÇAR", VERDE)
        botao_sair = Botao(LARGURA//2 - 150, 330, 300, 60, "SAIR", VERMELHO)
        
        botao_comecar.verificar_hover(mouse_pos)
        botao_sair.verificar_hover(mouse_pos)
        
        botao_comecar.desenhar(tela)
        botao_sair.desenhar(tela)
        
    elif estado == "selecao_materia":
        # Título
        titulo = fonte_subtitulo.render("Selecione uma Matéria", True, AZUL)
        tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 50))
        
        # Botões das matérias
        botoes_materias = {}
        y_pos = 120
        for i, materia in enumerate(textos.keys()):
            botoes_materias[materia] = Botao(LARGURA//2 - 150, y_pos + i*70, 300, 60, materia)
            botoes_materias[materia].verificar_hover(mouse_pos)
            botoes_materias[materia].desenhar(tela)
            
        # Botão voltar
        botao_voltar = Botao(50, ALTURA - 80, 120, 50, "Voltar", CINZA)
        botao_voltar.verificar_hover(mouse_pos)
        botao_voltar.desenhar(tela)
        
    elif estado == "selecao_tema":
        # Título
        titulo = fonte_subtitulo.render(f"Temas de {materia_selecionada}", True, AZUL)
        tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 50))
        
        # Botões dos temas
        botoes_temas = {}
        y_pos = 120
        for i, tema in enumerate(textos[materia_selecionada].keys()):
            botoes_temas[tema] = Botao(LARGURA//2 - 150, y_pos + i*70, 300, 60, tema)
            botoes_temas[tema].verificar_hover(mouse_pos)
            botoes_temas[tema].desenhar(tela)
            
        # Botão voltar
        botao_voltar = Botao(50, ALTURA - 80, 120, 50, "Voltar", CINZA)
        botao_voltar.verificar_hover(mouse_pos)
        botao_voltar.desenhar(tela)
        
    elif estado == "selecao_velocidade":
        # Título
        titulo = fonte_subtitulo.render(f"Velocidade de Leitura", True, AZUL)
        tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 50))
        
        subtitulo = fonte_normal.render(f"Tema: {tema_selecionado}", True, PRETO)
        tela.blit(subtitulo, (LARGURA//2 - subtitulo.get_width()//2, 100))
        
        # Botões das velocidades
        botoes_velocidades = {}
        y_pos = 150
        for i, velocidade in enumerate(velocidades):
            botoes_velocidades[velocidade] = Botao(LARGURA//2 - 150, y_pos + i*70, 300, 60, f"{velocidade} palavras/minuto")
            botoes_velocidades[velocidade].verificar_hover(mouse_pos)
            botoes_velocidades[velocidade].desenhar(tela)
            
        # Botão voltar
        botao_voltar = Botao(50, ALTURA - 80, 120, 50, "Voltar", CINZA)
        botao_voltar.verificar_hover(mouse_pos)
        botao_voltar.desenhar(tela)
        
    elif estado == "contagem_regressiva":
        tempo_atual = time.time()
        if tempo_atual - ultimo_tempo_contagem >= 1:
            contagem_regressiva -= 1
            ultimo_tempo_contagem = tempo_atual
            
        if contagem_regressiva <= 0:
            estado = "jogando"
            ultimo_tempo = time.time()
            
        # Tela de contagem regressiva
        titulo = fonte_titulo.render(str(contagem_regressiva), True, AZUL)
        tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, ALTURA//2 - titulo.get_height()//2))
        
        instrucao = fonte_normal.render("Prepare-se para ler!", True, PRETO)
        tela.blit(instrucao, (LARGURA//2 - instrucao.get_width()//2, ALTURA//2 + 50))
        
    elif estado == "jogando":
        tempo_atual = time.time()
        if tempo_atual - ultimo_tempo >= tempo_por_palavra and indice_palavra < len(palavras):
            indice_palavra += 1
            ultimo_tempo = tempo_atual
            
        if indice_palavra >= len(palavras):
            estado = "fim"
            
        # Exibir palavra atual
        if indice_palavra < len(palavras):
            palavra = palavras[indice_palavra]
            texto = fonte_titulo.render(palavra, True, AZUL)
            tela.blit(texto, (LARGURA//2 - texto.get_width()//2, ALTURA//2 - texto.get_height()//2))
            
        # Botão voltar
        botao_voltar = Botao(50, ALTURA - 80, 120, 50, "Voltar", CINZA)
        botao_voltar.verificar_hover(mouse_pos)
        botao_voltar.desenhar(tela)
        
        # Informações
        info = fonte_normal.render(f"Velocidade: {velocidade_selecionada} palavras/minuto | Palavras: {indice_palavra}/{len(palavras)}", True, PRETO)
        tela.blit(info, (LARGURA//2 - info.get_width()//2, 30))
        
    elif estado == "fim":
        # Mensagem de conclusão
        titulo = fonte_titulo.render("Texto Concluído!", True, VERDE)
        tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 100))
        
        resumo = fonte_normal.render(f"Você leu {len(palavras)} palavras a {velocidade_selecionada} palavras por minuto", True, PRETO)
        tela.blit(resumo, (LARGURA//2 - resumo.get_width()//2, 180))
        
        # Botões
        botao_novamente = Botao(LARGURA//2 - 150, 250, 300, 60, "Jogar Novamente", VERDE)
        botao_menu_principal = Botao(LARGURA//2 - 150, 330, 300, 60, "Menu Principal", AZUL)
        
        botao_novamente.verificar_hover(mouse_pos)
        botao_menu_principal.verificar_hover(mouse_pos)
        
        botao_novamente.desenhar(tela)
        botao_menu_principal.desenhar(tela)
    
    pygame.display.flip()
    relogio.tick(60)

pygame.quit()
sys.exit()