import pygame
from pygame.locals import *
from sys import exit

pygame.init()

largura = 640
altura  = 480
preto   = (0, 0, 0)
branco  = (255, 255, 255)

tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption('Shadow Dog')

# ── Dados da spritesheet ───────────────────────────────────────────────────────
# A imagem tem 12 colunas x 10 linhas, cada frame mede 573 x 523 px
FRAME_W  = 573
FRAME_H  = 523
COLUNAS  = 12

# Quantos frames existem em cada linha (linhas vazias são ignoradas)
FRAMES_POR_LINHA = [7, 7, 7, 9, 11, 5, 7, 7, 12, 4]

NOMES_ANIMACAO = [
    'Animação 0', 'Animação 1', 'Animação 2', 'Animação 3', 'Animação 4',
    'Animação 5', 'Animação 6', 'Animação 7', 'Animação 8', 'Animação 9',
]


def carregar_spritesheet(caminho):
    """Carrega a spritesheet e retorna lista de listas de frames."""
    sheet = pygame.image.load(caminho).convert_alpha()
    animacoes = []
    for linha, qtd in enumerate(FRAMES_POR_LINHA):
        frames = []
        for coluna in range(qtd):
            # Recorta o frame na posição correta da spritesheet
            rect  = pygame.Rect(coluna * FRAME_W, linha * FRAME_H, FRAME_W, FRAME_H)
            frame = pygame.Surface((FRAME_W, FRAME_H))
            frame.blit(sheet, (0, 0), rect)
            frames.append(frame)
        animacoes.append(frames)
    return animacoes


class CachorroSombra(pygame.sprite.Sprite):
    def __init__(self, animacoes):
        super().__init__()

        self.animacoes     = animacoes
        self.anim_atual    = 0          # qual linha da spritesheet
        self.frame_atual   = 0.0       # índice com decimal para controlar velocidade
        self.velocidade    = 0.35     # quanto avança por tick (igual ao seu sapo)

        self.image = self._get_frame()
        self.rect  = self.image.get_rect()
        self.rect.center = (largura // 2, altura // 2)

    def _get_frame(self):
        frames = self.animacoes[self.anim_atual]
        idx    = int(self.frame_atual) % len(frames)
        # Redimensiona para caber na tela (mantém proporção)
        return pygame.transform.scale(frames[idx], (256, 234))

    def trocar_animacao(self, numero):
        if 0 <= numero < len(self.animacoes):
            self.anim_atual  = numero
            self.frame_atual = 0.0

    def update(self):
        frames = self.animacoes[self.anim_atual]
        self.frame_atual += self.velocidade
        if self.frame_atual >= len(frames):
            self.frame_atual = 0.0
        self.image = self._get_frame()


# ── Setup ──────────────────────────────────────────────────────────────────────
animacoes       = carregar_spritesheet('C:\\Users\\FATEC\\Documents\\animacaoCachorro\\sprites\\shadow_dog.png')
cachorro        = CachorroSombra(animacoes)
grupo_sprites   = pygame.sprite.Group()
grupo_sprites.add(cachorro)

fonte   = pygame.font.SysFont('monospace', 16)
relogio = pygame.time.Clock()

# ── Loop principal ─────────────────────────────────────────────────────────────
while True:
    relogio.tick(38)  # controla a taxa de atualização (FPS)
    tela.fill(preto)

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()

        # Teclas 0–9 trocam a animação
        if event.type == KEYDOWN:
            if pygame.K_0 <= event.key <= pygame.K_9:
                cachorro.trocar_animacao(event.key - pygame.K_0)
            # Setas também trocam (esquerda/direita)
            elif event.key == pygame.K_RIGHT:
                nova = (cachorro.anim_atual + 1) % len(animacoes)
                cachorro.trocar_animacao(nova)
            elif event.key == pygame.K_LEFT:
                nova = (cachorro.anim_atual - 1) % len(animacoes)
                cachorro.trocar_animacao(nova)

    grupo_sprites.update()
    grupo_sprites.draw(tela)

    # HUD: mostra qual animação está tocando
    nome    = NOMES_ANIMACAO[cachorro.anim_atual]
    n_frames = FRAMES_POR_LINHA[cachorro.anim_atual]
    hud     = fonte.render(
        f'Animação: {cachorro.anim_atual} | {nome} | {n_frames} frames  '
        f'| ← → ou 0-9 para trocar',
        True, branco
    )
    tela.blit(hud, (10, 10))

    pygame.display.flip()