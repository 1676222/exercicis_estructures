class GrafHash:
    """graf no dirigit i ponderat amb diccionaris"""

    class Vertex:
        __slots__ = '_valor'

        def __init__(self, x):
            self._valor = x

        def __str__(self):
            return str(self._valor)


    def __init__(self, ln=None, lv=None, lp=None):
        self._nodes = {}  # aqui guardo tots els vertex
        self._out = {}# per cada node un diccionari amb els veins i el pes
        self._narestes = 0      # contador darestes aixi no haig de recorrer tot

        if ln != None:          # si no em passen nodes ho deixo buit
            for n in ln:
                self.insert_vertex(n)
        if lv != None:
            if lp == None:      # si no hi ha pesos tot val 1
                for v in lv:
                    self.insert_edge(v[0], v[1])
            else:
                for vA, pA in zip(lv, lp):
                    self.insert_edge(vA[0], vA[1], pA)

    def getOut(self):
        return self._out

    def insert_vertex(self, x):
        if x not in self._nodes: # si ja hi es no faig res i em quedo les arestes
            self._nodes[x] = self.Vertex(x)
            self._out[x] = {}

    def insert_edge(self, n1, n2, p=1):
        if n2 in self._out[n1]:  # si larista ja existeix nomes canvio el pes
            self._out[n1][n2] = p
            self._out[n2][n1] = p
        else:
            self._out[n1][n2] = p  # com es no dirigit la poso als dos costats
            self._out[n2][n1] = p
            self._narestes = self._narestes + 1     # es nova aixi que sumo 1

    def remove_edge(self, n1, n2):
        if n1 in self._out and n2 in self._out[n1]:     # nomes si existeix
            del self._out[n1][n2]
            del self._out[n2][n1]
            self._narestes = self._narestes - 1

    def remove_vertex(self, x):
        if x in self._nodes:
            for vei in self._out[x]: # recorrer nomes els veins de x no tot el graf
                del self._out[vei][x] # borro la x de veins
                self._narestes = self._narestes - 1
            del self._out[x]
            del self._nodes[x]

    def has_edge(self, n1, n2):
        if n1 in self._out and n2 in self._out[n1]: 
            return True
        else:
            return False

    def weight(self, n1, n2):
        if self.has_edge(n1, n2):
            return self._out[n1][n2]
        else:
            return None

    def degree(self, x):
        return len(self._out[x])
    def num_vertices(self):
        return len(self._nodes)

    def num_edges(self):
        return self._narestes
    def vertices(self):
        return self._nodes.__iter__()

    def edges(self, x):
        return self._out[x].__iter__()

    def __str__(self):
        cad = "===============GRAF===================\n"

        for it in self._out.items():
            cad1 = "__________________________________________________________________________________\n"
            cad1 = cad1 + str(it[0]) + " : "
            for valor in it[1].items():
                cad1 = cad1 + str(str(valor[0]) + "(" + str(valor[1]) + ")" + " , ")

            cad = cad + cad1 + "\n"

        return cad


if __name__ == "__main__":
    # provo una mica amb lexemple de lenunciat
    g = GrafHash(["Sants Est.", "Pl. Sants", "Hostafr."],
                 [["Sants Est.", "Pl. Sants"], ["Pl. Sants", "Hostafr."]],
                 [1585, 511])
    print(g.has_edge("Pl. Sants", "Sants Est."))    # True
    print(g.weight("Sants Est.", "Pl. Sants"))      # 1585
    print(g.degree("Pl. Sants"))                    # 2

    g.insert_vertex("Esp.")
    g.insert_edge("Hostafr.", "Esp.")               # sense pes posa 1
    print(g.weight("Esp.", "Hostafr."))             # 1
    print(g.num_edges())                            # 3
    print(sorted(g.edges("Hostafr.")))              # Esp. i Pl. Sants

    g.remove_vertex("Pl. Sants")
    print(g.has_edge("Sants Est.", "Pl. Sants"))    # False
    print(g.num_edges())                            # 1
    print(g.degree("Sants Est."))                   # 0
    print(sorted(g.vertices()))

    # alguna cosa rara arista de pes 0 i el node 0
    g2 = GrafHash()
    g2.insert_vertex(0)
    g2.insert_vertex(1)
    g2.insert_edge(0, 1, 0)         # pes 0 pero larista existeix igual
    print(g2.has_edge(0, 1))        # True
    print(g2.weight(0, 1))          # 0
    print(g2.weight(1, 99))         # None
