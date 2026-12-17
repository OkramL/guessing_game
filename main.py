"""
Arva ära mängu käivitusfail.

Kuvab kasutajale peamenüü, võimaldab alustada uut mängu,
vaadata edetabelit ja lõpetada rakenduse töö.

Edetabeli funktsionaalsus on veel arendamisel.
"""

from game import Game


def show_menu():
    """
    Kuvab kasutajale rakenduse peamenüü.

    Menüü sisaldab kolme valikut:
    1. Alusta mängu
    2. Edetabel
    3. Välju mängust
    """
    print('\n--- ARVA ÄRA MÄNG ---')
    print('1. Alusta mängu')
    print('2. Edetabel')
    print('3. Välju mängust')


def main():
    """
    Juhib rakenduse tööd.

    Kuvab peamenüü ja töötleb kasutaja valikut.
    Uue mängu alustamisel luuakse uus Game objekt.
    Pärast mängu lõppemist kuvatakse uuesti peamenüü.
    Rakenduse töö lõppeb, kui kasutaja valib menüüst 3.
    """
    while True:
        show_menu()
        choice = input('Tee valik: ').strip()

        if choice == '1':
            game = Game()
            game.start()

        elif choice == '2':
            print('Edetabel on arendamisel!')

        elif choice == '3':
            print('Täname mängimast!')
            break

        else:
            print('Vigane valik! Palun vali 1, 2 või 3.')


if __name__ == '__main__':
    main()