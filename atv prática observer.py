class Observador:
    def update(self, valor1, valor2):
        pass

class Sujeito:
    def __init__(self):
        self.observadores = []
        self.valor1 = 0
        self.valor2 = 0

    def adicionar_observador(self, observador):
        self.observadores.append(observador)

    def remover_observador(self, observador):
        self.observadores.remove(observador)

    def notificar_observadores(self):
        for observador in self.observadores:
            observador.update(self.valor1, self.valor2)

    def set_valores(self, valor1, valor2):
        self.valor1 = valor1
        self.valor2 = valor2
        self.notificar_observadores()

class DivisaoObservador(Observador):
    def update(self, valor1, valor2):
        if valor2 != 0:
            print(f"Divisão: {valor1} / {valor2} = {valor1 // valor2}")
            print(f"Resto: {valor1} % {valor2} = {valor1 % valor2}")
        else:
            print("Divisão por zero não é permitida.")

class MultiplicacaoObservador(Observador):
    def update(self, valor1, valor2):
        print(f"Multiplicação: {valor1} * {valor2} = {valor1 * valor2}")

sujeito = Sujeito()
sujeito.adicionar_observador(DivisaoObservador())
sujeito.adicionar_observador(MultiplicacaoObservador())

sujeito.set_valores(10, 2)
sujeito.set_valores(15, 0)

class CanalDeNoticias:
    def update(self, noticia):
        pass

class Reuters:
    def __init__(self):
        self.observadores = []
        self.noticia_atual = ""

    def adicionar_observador(self, observador):
        self.observadores.append(observador)

    def remover_observador(self, observador):
        self.observadores.remove(observador)

    def notificar_observadores(self):
        for observador in self.observadores:
            observador.update(self.noticia_atual)

    def nova_noticia(self, noticia):
        self.noticia_atual = noticia
        self.notificar_observadores()

class FoxNews(CanalDeNoticias):
    def update(self, noticia):
        print(f"Fox News: Nova notícia recebida: {noticia}")

class CNN(CanalDeNoticias):
    def update(self, noticia):
        print(f"CNN: Nova notícia recebida: {noticia}")

reuters = Reuters()
fox_news = FoxNews()
cnn = CNN()

reuters.adicionar_observador(fox_news)
reuters.adicionar_observador(cnn)

reuters.nova_noticia("Terremoto de magnitude 7.0 atinge a costa.")
