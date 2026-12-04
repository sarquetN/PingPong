
# pong.py

import tkinter as tk
import random

from ball import ColoredBall
from schlaeger import SpielerinnenSchlaeger, ComputerSchlaeger
from einstellungen import *


# Klasse fuer das Spiel
class Spiel:
    def __init__(self):
        self.fenster = tk.Tk()
        self.fenster.title("Pong")

        # Spielfeld erstellen
        self.feld = tk.Canvas(
            self.fenster,
            width=BREITE,
            height=HOEHE,
            bg="black",
            highlightthickness=0
        )
        self.feld.pack()

        # Roter Ball
        self.ball = ColoredBall(
            BREITE / 2,
            HOEHE / 2,
            BALL_GESCHWINDIGKEIT,
            ColoredBall.rot
        )

        # Gruener Schlaeger
        self.spieler = SpielerinnenSchlaeger(
            20,
            HOEHE / 2,
            SPIELER_GESCHWINDIGKEIT,
            ColoredBall.gruen
        )

        # Blauer Computerschlaeger
        self.computer = ComputerSchlaeger(
            BREITE - 32,
            HOEHE / 2,
            COMPUTER_GESCHWINDIGKEIT,
            ColoredBall.blau
        )

        # Punktestand
        self.punkte = 0
        self.computer_punkte = 0

        # Spielstatus
        self.laueft = False
        self.gewinner = ""

        # Steuerung
        self.feld.bind("<Motion>", self.maus_bewegen)
        self.fenster.bind("<space>", self.start_neu)
        self.fenster.bind("<Escape>", self.beenden)

    # Spieler mit der Maus bewegen
    def maus_bewegen(self, ereignis):
        self.spieler.maus_bewegen(ereignis.y)

    # Spiel beenden
    def beenden(self, ereignis):
        self.fenster.destroy()

    # Ball in die Mitte setzen
    def ball_zuruecksetzen(self):
        self.ball.x = BREITE / 2
        self.ball.y = HOEHE / 2

        self.ball.richtung_x = random.choice([-1, 1])
        self.ball.richtung_y = random.choice([-1, 1])

    # Spiel starten oder neu starten
    def start_neu(self, ereignis):
        if self.gewinner != "":
            self.punkte = 0
            self.computer_punkte = 0
            self.gewinner = ""

        if not self.laueft:
            self.ball_zuruecksetzen()
            self.laueft = True

    # Pruefen, ob der Ball einen Schlaeger trifft
    def treffer(self, schlaeger):
        return (
            self.ball.x < schlaeger.x + SCHLAEGER_BREITE
            and self.ball.x + BALL_GROESSE > schlaeger.x
            and self.ball.y < schlaeger.y + SCHLAEGER_HOEHE
            and self.ball.y + BALL_GROESSE > schlaeger.y
        )

    # Spiel aktualisieren
    def aktualisieren(self):

        if self.laueft:
            self.ball.bewegen()
            self.computer.computer_bewegen(self.ball)

            # Obere Wand
            if self.ball.y <= 0:
                self.ball.y = 0
                self.ball.richtung_y = 1

            # Untere Wand
            if self.ball.y + BALL_GROESSE >= HOEHE:
                self.ball.y = HOEHE - BALL_GROESSE
                self.ball.richtung_y = -1

            # Ball trifft den Spieler
            if self.ball.richtung_x < 0:
                if self.treffer(self.spieler):
                    self.ball.richtung_x = 1
                    self.ball.x = (
                        self.spieler.x + SCHLAEGER_BREITE
                    )

            # Ball trifft den Computer
            if self.ball.richtung_x > 0:
                if self.treffer(self.computer):
                    self.ball.richtung_x = -1
                    self.ball.x = (
                        self.computer.x - BALL_GROESSE
                    )

            # Computer bekommt einen Punkt
            if self.ball.x + BALL_GROESSE < 0:
                self.computer_punkte += 1
                self.ball_zuruecksetzen()

            # Spieler bekommt einen Punkt
            if self.ball.x > BREITE:
                self.punkte += 1
                self.ball_zuruecksetzen()

            # Gewinner pruefen
            if self.punkte >= MAX_PUNKTE:
                self.gewinner = "Du hast gewonnen!"
                self.laueft = False

            if self.computer_punkte >= MAX_PUNKTE:
                self.gewinner = "Computer hat gewonnen!"
                self.laueft = False

        self.zeichnen()

        # Spiel alle 20 Millisekunden aktualisieren
        self.fenster.after(20, self.aktualisieren)

    # Alles auf dem Spielfeld zeichnen
    def zeichnen(self):
        self.feld.delete("all")

        # Mittellinie
        self.feld.create_line(
            BREITE / 2, 0,
            BREITE / 2, HOEHE,
            fill="white",
            dash=(10, 10)
        )

        # Ball
        self.feld.create_rectangle(
            self.ball.x,
            self.ball.y,
            self.ball.x + BALL_GROESSE,
            self.ball.y + BALL_GROESSE,
            fill="red",
            outline="red"
        )

        # Spieler
        self.feld.create_rectangle(
            self.spieler.x,
            self.spieler.y,
            self.spieler.x + SCHLAEGER_BREITE,
            self.spieler.y + SCHLAEGER_HOEHE,
            fill="green",
            outline="green"
        )

        # Computer
        self.feld.create_rectangle(
            self.computer.x,
            self.computer.y,
            self.computer.x + SCHLAEGER_BREITE,
            self.computer.y + SCHLAEGER_HOEHE,
            fill="blue",
            outline="blue"
        )

        # Punkte des Spielers
        self.feld.create_text(
            BREITE / 4,
            35,
            text=str(self.punkte),
            fill="white",
            font=("Arial", 30)
        )

        # Punkte des Computers
        self.feld.create_text(
            BREITE * 3 / 4,
            35,
            text=str(self.computer_punkte),
            fill="white",
            font=("Arial", 30)
        )

        # Startbildschirm oder Gewinner anzeigen
        if not self.laueft:
            if self.gewinner != "":
                nachricht = self.gewinner
            else:
                nachricht = "PONG"

            self.feld.create_text(
                BREITE / 2,
                HOEHE / 2 - 40,
                text=nachricht,
                fill="white",
                font=("Arial", 28)
            )

            self.feld.create_text(
                BREITE / 2,
                HOEHE / 2 + 10,
                text="Leertaste zum Starten",
                fill="white",
                font=("Arial", 16)
            )

    # Spiel starten
    def starten(self):
        self.aktualisieren()
        self.fenster.mainloop()
