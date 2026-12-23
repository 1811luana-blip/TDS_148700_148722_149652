from pais import Pais
import csv

class GestorDados:
    def __init__(self):
        self.paises = {}

    def carregar_esperanca_vida(self):
        with open("data/esperanca_vida.csv", "r", encoding="utf-8") as ficheiro:
            leitor = csv.reader(ficheiro)

            next(leitor)

            for linha in leitor:
                nome = linha[0]
                codigo = linha[1]
                ano = int(linha[2])
                valor = float(linha[3])

                if codigo not in self.paises:
                    self.paises[codigo] = Pais(nome, codigo)

                self.paises[codigo].esperanca_vida[ano] = valor


    def carregar_despesa_saude(self):
        with open("data/despesa_saude.csv", "r", encoding="utf-8") as ficheiro:
            leitor = csv.reader(ficheiro)

            next(leitor)

            for linha in leitor:
                nome = linha[0]
                codigo = linha[1]
                ano = int(linha[2])
                valor = float(linha[3])

                if codigo not in self.paises:
                    self.paises[codigo] = Pais(nome, codigo)

                self.paises[codigo].despesa[ano] = valor


    def carregar_medicos(self):
        with open("data/medicos.csv", "r", encoding="utf-8") as ficheiro:
            leitor = csv.reader(ficheiro)

            next(leitor)

            for linha in leitor:
                nome = linha[0]
                codigo = linha[1]
                ano = int(linha[2])
                valor = float(linha[3])

                if codigo not in self.paises:
                    self.paises[codigo] = Pais(nome, codigo)

                self.paises[codigo].medicos[ano] = valor

    def carregar_todos(self):
        self.carregar_esperanca_vida()
        self.carregar_despesa_saude()
        self.carregar_medicos()

        return list(self.paises.values())