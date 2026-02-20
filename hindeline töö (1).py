import math


class Calculator:

    def __init__(self, a: float, b: float = 0):
        self.a = a
        self.b = b



    def liitmine(self):

        return self.a + self.b

    def lahutamine(self):

        return self.a - self.b

    def korrutamine(self):

        return self.a * self.b

    def jagamine(self):

        if self.b == 0:
            raise ValueError("Nulliga jagamine ei ole lubatud!")
        return self.a / self.b

    def astendamine(self):

        return self.a ** self.b

    def ruutjuur(self):

        if self.a < 0:
            raise ValueError("Negatiivse arvu ruutjuur ei ole lubatud!")
        return math.sqrt(self.a)



    def jaak(self):

        return self.a % self.b

    def protsent(self):

        if self.b == 0:
            raise ValueError("Nulliga jagamine ei ole lubatud!")
        return (self.a / self.b) * 100

    def absoluut(self):

        return abs(self.a)


def menu():

    print("""
1 - Liitmine
2 - Lahutamine
3 - Korrutamine
4 - Jagamine
5 - Astendamine
6 - Ruutjuur
7 - Jääk
8 - Protsent
9 - Absoluutväärtus
0 - Välju
""")


def main():

    while True:
        menu()
        try:
            valik = int(input("Vali tehe: "))

            if valik == 0:
                print("Programm lõpetatud.")
                break


            if valik in [6, 9]:
                a = float(input("Sisesta arv: "))
                kalk = Calculator(a)

                if valik == 6:
                    print("Tulemus:", kalk.ruutjuur())
                elif valik == 9:
                    print("Tulemus:", kalk.absoluut())

            else:
                a = float(input("Sisesta esimene arv: "))
                b = float(input("Sisesta teine arv: "))
                kalk = Calculator(a, b)

                if valik == 1:
                    print("Tulemus:", kalk.liitmine())
                elif valik == 2:
                    print("Tulemus:", kalk.lahutamine())
                elif valik == 3:
                    print("Tulemus:", kalk.korrutamine())
                elif valik == 4:
                    print("Tulemus:", kalk.jagamine())
                elif valik == 5:
                    print("Tulemus:", kalk.astendamine())
                elif valik == 7:
                    print("Tulemus:", kalk.jaak())
                elif valik == 8:
                    print("Tulemus:", kalk.protsent())
                else:
                    print("Vale valik!")

        except ValueError as e:
            print("Viga:", e)


if __name__ == "__main__":
    main()