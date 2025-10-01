from taula_freq import Taulafreq

class Paraula:
    __separadors = ['-', '_', ';', ',', ' ', '?', '""']
    __lletra = " "

    def __init__(self):
        self.__paraula = []
        self.__tf = Taulafreq()
        Paraula.__lletra = " "

    @staticmethod
    def __botar_blancs(x):
        separadors = Paraula.__separadors
        while Paraula.__lletra != "" and (Paraula.__lletra in separadors or ord(Paraula.__lletra) == 10 or Paraula.__lletra == "."):

            Paraula.__lletra = x.read(1)



    @staticmethod
    def llegir_paraula_fitxer(x):
        p = Paraula()
        Paraula.__botar_blancs(x)
        while (Paraula.__lletra != "") and (Paraula.__lletra not in Paraula.__separadors) and (Paraula.__lletra != ".") and (ord(Paraula.__lletra) != 10):
            p.__tf.actualitzar(Paraula.__lletra)
            p.__paraula.append(Paraula.__lletra)
            Paraula.__lletra = x.read(1)
        return p
# llegeix les lletre de una paraula que va afegint a una llista, a més omple la taula de freqüències d'aquella paraula.

    def final(self):
        return len(self.__paraula) == 0
# serveix per indicar el final d'un fitxer.

    def __eq__(self, other):
        if len(self.__paraula) != len(other.__paraula):
            return False
        idx = 0
        while (self.__paraula[idx] == other.__paraula[idx]) and (idx < len(self.__paraula) - 1):
            idx = idx + 1
        if self.__paraula[idx] == other.__paraula[idx]:
            return True
        else:
            return False

    def diferenci1(self,word):
        if len(self.__paraula) == len(word):
            suma = 0
            for i in range(len(self.__paraula)):
                if self.__paraula[i] != word[i]:
                    suma += 1
            if suma == 1:
                return True
            else:
                return False
        else:
            return False
# primer mètode que ens dius si les lletres estàn en mateix ordre, però n'hi ha una canviada
    def desordenades(self, word):
        if self.__tf.diferencies(str(word)) == 0:
            return True
        else:
            return False
# segon mètode que mira si les lletres són les mateixes però en distint ordre

    def uidos(self, word):
        suma = 0
        if len(self.__paraula) == len(str(word)):
            suma += self.__tf.diferencies(str(word))
            if suma == 2 and not self.diferenci1(word):
                return True
            else:
                return False
        else:
            return False
# aquest és una combinació de els dos primers que mira si les lletres estàn desordenades, poguent ser una diferent.
    def afegir_lletra(self, word):
        resultat = False
        if len(self.__paraula) - len(str(word)) == 1:
            if self.__tf.diferencies(str(word)) == 1:
                for i in range(len(str(word))):
                    if list(word)[i] == self.__paraula[i] or self.__paraula[i+1] == list(word)[i]:
                        resultat = True
                    else:
                        resultat = False
                return resultat
        else:
            return resultat
# mira si hi ha alguna paraula al diccionari amb ordre similar però que tengui una lletra més
    def llevar_lletra(self, word):
        resultat = False
        if len(str(word)) - len(self.__paraula) == 1:
            if self.__tf.diferencies(str(word)) == 1:
                for i in range(len(self.__paraula)):
                    if list(word)[i] == self.__paraula[i] or list(word)[i + 1] == self.__paraula[i]:
                        resultat = True
                    else:
                        resultat = False
                return resultat
        else:
            return resultat
# al contrari que l'anterior, mira si en el diccionari hi ha alguna paraula amb una lletra menys
    def __str__(self):
        cadena = ""
        for lletra in self.__paraula:
            cadena += lletra
        return cadena


if __name__ == "__main__":

    with open("diccionari_eng.txt") as biel:
        p = Paraula.llegir_paraula_fitxer(biel)
        print(p)
        print(p.desordenades("araon"))