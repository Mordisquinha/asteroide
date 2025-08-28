from pgzero.actor import Actor

class Laser(Actor):
    def __init__(self, imagem:str, pos:tuple):
        super().__init__(imagem, pos)
        
        self.velocidade = 10
        self.angle = 90

    def atualizar_laser(self, WIDTH, HEIGHT, lasers):
        self.y -= self.velocidade

        if self.x < 0 or self.x > WIDTH or self.y < 0 or self.y > HEIGHT:
            lasers.remove(self)

        return lasers