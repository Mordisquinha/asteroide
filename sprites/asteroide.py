from random import uniform
from pgzero.actor import Actor

class Asteroide(Actor):
    def __init__(self, imagem:str, pos:tuple, nivel:int):
        super().__init__(imagem, pos)
        self.nivel = nivel

        self.explodindo = False
        self.tempo_explosao = 0

        # velocidade cresce suavemente com o nível
        base = 1.5
        fator = 0.5 * nivel   # aumenta 0.5 por nível
        
        self.velocidade = uniform(base, base + fator)

    def atualizar_asteroide(self, WIDTH, HEIGHT, asteroides):
        self.y += self.velocidade

        if self.x < 0 or self.x > WIDTH or self.y < 0 or self.y > HEIGHT:
            asteroides.remove(self)

        return asteroides
