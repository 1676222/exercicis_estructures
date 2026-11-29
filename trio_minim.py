class GrafMatriu:
    """graf no dirigit amb matriu dadjacencia per mirar els veins en O(1)"""

    def __init__(self, n):
        self._n = n
        # matriu de (n+1)x(n+1) pq els nodes van del 1 al n, la fila 0 no servir
        self._mat = [[False] * (n + 1) for _ in range(n + 1)]
        self._graus = [0] * (n + 1)  # aqui el grau de cada node

    def insert_edge(self, u, v):
        if not self._mat[u][v]:   # si laresta ja hi era no torno sumar grau un altre cop
            self._mat[u][v] = True
            self._mat[v][u] = True         # com que es no dirigit la poso als dos costats
            self._graus[u] = self._graus[u] + 1
            self._graus[v] = self._graus[v] + 1

    def son_veins(self, u, v):
        return self._mat[u][v]    # O(1) gracies a la matriu

    def grau(self, u):
        return self._graus[u]

    def num_nodes(self):
        return self._n


def minTrioDegree(n, edges):
    g = GrafMatriu(n)
    for u, v in edges:
        if u != v:   # per si de cas surt una aresta amb u==v me la salto
            g.insert_edge(u, v)

    # em guardo la matriu i els graus en locals pq sino el triple bucle amb n=400
    # i tants grafs va molt lent cridant metodes cada vegada
    mat = g._mat
    graus = g._graus

    minim = -1          # si no trobo cap trio es queda a -1
    # miro tots trios possibles i<j<k aixi no conto dos cops el mateix
    for i in range(1, n + 1):
        fila_i = mat[i]
        for j in range(i + 1, n + 1):
            if fila_i[j]:       # nomes segueixo si i i j son veins
                fila_j = mat[j]
                for k in range(j + 1, n + 1):
                    if fila_i[k] and fila_j[k]:
                        # aqui {i,j,k} ja es un trio. la pista de lenunciat: el grau
                        # del trio = suma dels graus dels 3 menys 6, pq les 3 arestes
                        # de dins les compto 2 cops cadascuna
                        grau = graus[i] + graus[j] + graus[k] - 6
                        if minim == -1 or grau < minim:
                            minim = grau
    return minim


if __name__ == "__main__":
    print(minTrioDegree(6, [[1, 2], [1, 3], [2, 3], [1, 4],
                            [2, 5], [3, 6], [4, 5], [5, 6]]))   # ha de donar 3

    print(minTrioDegree(7, [[1, 2], [2, 3], [3, 1], [3, 4],
                            [4, 5], [5, 6], [6, 4], [6, 7]]))     # ha de donar 1

    # un parell de casos limit, graf buit i un sense cap triangle
    print(minTrioDegree(4, []))                # -1
    print(minTrioDegree(3, [[1, 2], [2, 3]]))    # -1 pq el triangle no es tanca
