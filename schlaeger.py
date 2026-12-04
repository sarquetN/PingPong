
# schlaeger.py

from einstellungen import SCHLAEGER_HOEHE, HOEHE, BALL_GROESSE


# Klasse fuer beide Schlaeger
class Schlaeger:
    def __init__(self, x, y, geschwindigkeit, farbe):
        self.x = x
        self.y = y
        self.geschwindigkeit = geschwindigkeit
        self.farbe = farbe

    # Schlaeger nach oben oder unten bewegen
    def bewegen(self, richtung):
        self.y += richtung * self.geschwindigkeit

        # Schlaeger darf nicht ueber den oberen Rand
        if self.y < 0:
            self.y = 0

        # Schlaeger darf nicht ueber den unteren Rand
        if self.y > HOEHE - SCHLAEGER_HOEHE:
            self.y = HOEHE - SCHLAEGER_HOEHE


# Linker Schlaeger (Spieler)
class SpielerinnenSchlaeger(Schlaeger):

    # Schlaeger mit der Maus bewegen
    def maus_bewegen(self, maus_y):
        self.y = maus_y - SCHLAEGER_HOEHE / 2

        # Obere Grenze
        if self.y < 0:
            self.y = 0

        # Untere Grenze
        if self.y > HOEHE - SCHLAEGER_HOEHE:
            self.y = HOEHE - SCHLAEGER_HOEHE


# Rechter Schlaeger (Computer)
class ComputerSchlaeger(Schlaeger):

    # Computer folgt dem Ball
    def computer_bewegen(self, ball):

        # Mitte des Computerschlaegers
        mitte = self.y + SCHLAEGER_HOEHE / 2

        # Mitte des Balls
        ball_mitte = ball.y + BALL_GROESSE / 2

        # Abstand zwischen Ball und Schlaeger
        abstand = ball_mitte - mitte

        # Computer bewegt sich zum Ball
        if abs(abstand) > self.geschwindigkeit:

            if abstand > 0:
                self.bewegen(1)

            else:
                self.bewegen(-1)

        else:
            # Kleine Abstaende direkt ausgleichen
            self.y += abstand
