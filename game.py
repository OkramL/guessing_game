"""
Arva ära mängu loogika.

Sisaldab klassi Game, mis vastutab juhusliku arvu
genereerimise, kasutaja sisestuse kontrollimise,
arvude võrdlemise ja mängu oleku eest.
"""

import random


class Game:
    """
    Arva ära mängu kirjeldav klass.

    Mängu eesmärk on ära arvata arvuti genereeritud
    juhuslik täisarv vahemikus 1-100 (kaasa arvatud).

    Iga uus Game objekt tähistab uut mängu.

    Attributes:
        secret_number (int): Arvuti genereeritud juhuslik arv.
        game_over (bool): Näitab, kas mäng on lõppenud.
    """

    def __init__(self):
        """
        Valmistab ette uue mängu.

        Genereerib juhusliku täisarvu vahemikus 1-100
        ja määrab mängu olekuks False ehk mäng ei ole lõppenud.
        """
        self.secret_number = random.randint(1, 100)
        self.game_over = False

    def get_number(self):
        """
        Küsib kasutajalt täisarvu ja kontrollib sisestust.

        Kontrollib, kas sisestatud väärtus on täisarv
        ning jääb vahemikku 1-100 (kaasa arvatud).

        Vigase sisestuse korral kuvatakse veateade
        ja küsitakse kasutajalt uut väärtust.

        Returns:
            int: Kasutaja sisestatud korrektne täisarv.
        """
        while True:
            user_input = input('Sisesta number: ')

            try:
                number = int(user_input)

                if 1 <= number <= 100:
                    return number

                print('Number peab olema vahemikus 1-100!')

            except ValueError:
                print('Palun sisesta täisarv!')

    def check_number(self, number):
        """
        Võrdleb kasutaja sisestatud arvu salajase arvuga.

        Kuvab kasutajale teate, kas sisestatud arv on
        liiga väike, liiga suur või õige.

        Õige arvu korral määratakse mängu olekuks True
        ehk mäng on lõppenud.

        Args:
            number (int): Kasutaja sisestatud täisarv.
        """
        if number < self.secret_number:
            print('Liiga väike!')

        elif number > self.secret_number:
            print('Liiga suur!')

        else:
            print('Õige! Arvasid numbri ära!')
            self.game_over = True

    def start(self):
        """
        Käivitab mängu ja juhib selle käiku.

        Küsib kasutajalt arvu ning võrdleb seda arvuti
        genereeritud salajase arvuga.

        Mäng kestab seni, kuni game_over väärtus on False.
        Õige arvu äraarvamisel lõppeb mängutsükkel
        ja kuvatakse mängu lõppemise teade.
        """
        print('Arva ära number vahemikus 1-100!')

        while not self.game_over:
            number = self.get_number()
            self.check_number(number)

        print('Mäng lõppes!')