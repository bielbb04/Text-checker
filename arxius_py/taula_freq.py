class Taulafreq:

    def __init__(self):
        self.__freq = {}


    def actualitzar(self, lletra):
            if lletra in self.__freq:
                self.__freq[lletra] += 1
            else:
                self.__freq[lletra] = 1
# com rep una lletra per paràmetre, a cada lletra de la paraula crea una entrada al diccionari, si ja hi és el seu
# valor augmenta en un.

    def diferencies(self, word):
        dic2 = Taulafreq()
        for i in word:
            dic2.actualitzar(i)
        diferencies = 0
        for lletra in self.__freq:
            if lletra not in dic2.__freq:
                diferencies += self.__freq[lletra]
            else:
                diferencies += abs(self.__freq[lletra] - dic2.__freq[lletra])

        for lletra in dic2.__freq:
            if lletra not in self.__freq:
                diferencies += dic2.__freq[lletra]

        return diferencies

# aquest mètode compara els diccionaris de dues paraules i ens retorna el nombre de diferències.




if __name__ == "__main__":
    t = Taulafreq()
    t.actualitzar('a')
    t.actualitzar('a')
    t.actualitzar('r')
    t.actualitzar('o')
    t.actualitzar('n')
    print(t.diferencies(str("araon")))
