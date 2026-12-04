class Ball:
    def __init__(self, x, y, geschwindigkeit):
        self.x = x
        self.y = y
        self.geschwindigkeit = geschwindigkeit
        self.richtung_x = -1
        self.richtung_y = -1

    # Bewegt den Ball
    def bewegen(self):
        self.x += self.richtung_x * self.geschwindigkeit
        self.y += self.richtung_y * self.geschwindigkeit


# Farbiger Ball 
class ColoredBall(Ball):

    # Farben im RGB-Format
    rot = (255, 0, 0)
    gruen = (0, 255, 0)
    blau = (0, 0, 255)

    def __init__(self, x, y, geschwindigkeit, farbe):
        super().__init__(x, y, geschwindigkeit)
        self.farbe = farbe