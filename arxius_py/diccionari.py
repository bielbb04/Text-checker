from paraula import Paraula

class Diccionari:
    def __init__(self, nom):
        self.__dicc = {}
        with open(nom) as curro:
            paraula = Paraula.llegir_paraula_fitxer(curro)
            while not Paraula.final(paraula):
                self.__dicc[str(paraula)] = paraula
                paraula = Paraula.llegir_paraula_fitxer(curro)
            print(paraula)
# per a cada paraula del diccionari que llegeix la guarda a el diccionari(estructura de dades)

    def existeix(self, word):
        if word in self.__dicc:
            return True
        else:
            return False
# mira si la paraula està en el diccionari o no
    def alternatives(self, word, iteracions):
        llista = []
        rep = 1
        while rep <= iteracions:
            entrades_dicc = self.__dicc.keys()
            for i in entrades_dicc:
                if word.diferenci1(i) and self.__dicc.get(i) not in llista:
                    llista.append(self.__dicc.get(i))
                rep += 1
            for i in entrades_dicc:
                if word.desordenades(i) and self.__dicc.get(i) not in llista:
                    llista.append(self.__dicc.get(i))
                rep += 1
            for i in entrades_dicc:
                if word.uidos(i) and self.__dicc.get(i) not in llista:
                    llista.append(self.__dicc.get(i))
                rep += 1
            for i in entrades_dicc:
                if word.afegir_lletra(i) and self.__dicc.get(i) not in llista:
                    llista.append(self.__dicc.get(i))
                rep += 1
            for i in entrades_dicc:
                if word.llevar_lletra(i) and self.__dicc.get(i) not in llista:
                    llista.append(self.__dicc.get(i))
                rep += 1
        if llista == []:
            print("No hem trobat cap correcció.")
        return llista
# crea una llista de paraules en l'ordre dels mètodes establerts, compara la paraula indicada per paràmetre amb cada
# una de les paraules del diccionari




if __name__ == "__main__":
    print("Introdueix un text, i el corretgirem.")
    print("1-català")
    print("2-anglès")
    print("3-castellà")
    idioma = int(input("En quin idioma vols que treballem?"))
    fitxer = input(("D'acord, quin fitxer et ve de gust que en fagem la correcció?"))
    if idioma == 1:
        d = Diccionari("diccionari_catala.txt")
    elif idioma == 2:
        d = Diccionari("diccionari_eng.txt")
    else:
        d = Diccionari("diccionario_es.txt")


    with open('resultat.txt', 'w') as pixeris:

        with open(fitxer) as curro:
            p = Paraula.llegir_paraula_fitxer(curro)
            q = int(input("quantes opcions de correcció vols que et donem?"))
            while not p.final():
                print(p)

                if d.existeix(str(p)):
                    pixeris.write(str(p) + " ")
                    p = Paraula.llegir_paraula_fitxer(curro)
                else:
                    if q == 0:
                        pixeris.write(str(p) + " ")
                        p = Paraula.llegir_paraula_fitxer(curro)
                    else:
                        options = d.alternatives(p,q)
                        if len(options) == 0:
                            t = int(input("Si voleu canviar la paraula escrita manualment, escriviu un -1"))
                            if t == -1:
                                palabra = input("Que voleu escriure?")
                                pixeris.write(palabra + " ")
                                p = Paraula.llegir_paraula_fitxer(curro)
                            else:
                                pixeris.write(str(p) + " ")
                                p = Paraula.llegir_paraula_fitxer(curro)
                        else:
                            k = 1
                            for i in options:
                                if k <= q:
                                    print(k,i)
                                    k += 1
                            diff = q - len(options)
                            if diff > 0 and len(options) != 0:
                                print("No hem trobat cap correcció més.")
                            if len(options) > 0:
                                eleccio = int(input("quina t'agrada més? (si vols mantenir la paraula escriu un 0)"))
                                if eleccio > 0:
                                    pixeris.write(str(options[eleccio-1]) + " ")
                                else:
                                    pixeris.write(str(p) + " ")
                            p = Paraula.llegir_paraula_fitxer(curro)