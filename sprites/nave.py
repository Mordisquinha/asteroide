from pgzero.actor import Actor
from sprites.laser import Laser

class Nave(Actor):
    def __init__(self, imagem:str, pos:tuple):
        super().__init__(imagem, pos)

        self.inercia = 0.99
        self.velocidade = 10

        self.lasers:list[Laser] = []


    def atualizar_nave(self, keyboard, WIDTH, HEIGHT):
        def limite_tela(v, lo, hi):
            if v < lo:
                return lo
            
            if v > hi:
                return hi
            
            return v
        

        velocidade_x = 0
        velocidade_y = 0

        if keyboard.left or keyboard.a:
            velocidade_x -= self.velocidade * self.inercia
        
        if keyboard.right or keyboard.d:
            velocidade_x += self.velocidade * self.inercia

        if keyboard.up or keyboard.w:
            velocidade_y -= self.velocidade * self.inercia

        if keyboard.down or keyboard.s:
            velocidade_y += self.velocidade * self.inercia
            
        # normalizar velocidade para não ficar mais rápido nas diagonais
        if velocidade_x != 0 and velocidade_y != 0:
            factor = (0.5 ** 0.5)  # 1/sqrt(2)

        else:
            factor = 1

        self.x += velocidade_x * factor 
        self.y += velocidade_y * factor

        # limites da tela (mantém a nave inteiramente dentro da janela)
        hw, hh = self.width / 2, self.height / 2
        self.x = limite_tela(self.x, hw, WIDTH - hw)
        self.y = limite_tela(self.y, hh, HEIGHT - hh)

    def atirar(self, sounds=None):
            pos_tiro = self.y - 100 # para o tiro sair da ponta da nave

            if sounds is not None:
                sounds.laser.play()

            laser = Laser('laser', (self.x, pos_tiro))
            self.lasers.append(laser)