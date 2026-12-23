from gestorDados import GestorDados

class Gestor:
    def __init__(self):
        self.gestor_dados = GestorDados()
        self.lista_paises = []
        self.lista_metas = []



    def carregar_datasets(self):
        self.lista_paises = self.gestor_dados.carregar_todos()

        print("Datasets carregados com sucesso!")
        print(f"Foram carregados {len(self.lista_paises)} países.")

        input("Prima ENTER para voltar ao menu...")

    def listar_paises(self):
        if len(self.lista_paises) == 0:
            print("É necessário carregar primeiro os datasets.")
        else:
            print("Lista de países:")
        
            for pais in self.lista_paises:
                print(pais.nome)

        input("Prima ENTER para voltar ao menu...")


    def consultar_indicadores(self):
        
        if len(self.lista_paises) == 0:
            print("É necessário carregar primeiro os datasets.")
            input("Prima ENTER para voltar ao menu...")
            return

        codigo = input("Introduza o código do país: ")
        while True:
            try:
                ano = int(input("Introduza o ano: "))
                break
            except ValueError:
                print("Ano inválido. Por favor insira um número inteiro.")
               

        encontrado = False

        for pais in self.lista_paises:
            if pais.codigo == codigo:
                pais.mostrar_indicadores(ano)
                encontrado = True
                break

        if not encontrado:
            print("País não encontrado.")

        input("Prima ENTER para voltar ao menu...")


    def comparar_paises(self):
        if len(self.lista_paises) == 0:
            print("É necessário carregar primeiro os datasets.")
            input("Prima ENTER para voltar ao menu...")
            return

        codigo1 = input("Introduza o código do primeiro país: ")
        codigo2 = input("Introduza o código do segundo país: ")
        while True:
            try:
                ano = int(input("Introduza o ano: "))
                break
            except ValueError:
                print("Ano inválido. Por favor insira um número inteiro.")

        pais1 = None
        pais2 = None

        for pais in self.lista_paises:
            if pais.codigo == codigo1:
                pais1 = pais

            if pais.codigo == codigo2:
                pais2 = pais


        if pais1 is None or pais2 is None:
            print("Um dos países não foi encontrado.")
        else:
            print("\nComparação:")
            print("Ano:", ano)

            print("\n", pais1.nome)
            print("Esperança de vida:", pais1.esperanca_vida.get(ano, "sem dados"))
            print("Despesa saúde:", pais1.despesa.get(ano, "sem dados"))
            print("Médicos:", pais1.medicos.get(ano, "sem dados"))

            print("\n", pais2.nome)
            print("Esperança de vida:", pais2.esperanca_vida.get(ano, "sem dados"))
            print("Despesa saúde:", pais2.despesa.get(ano, "sem dados"))
            print("Médicos:", pais2.medicos.get(ano, "sem dados"))

        input("Prima ENTER para voltar ao menu...")


    def criar_meta(self):
        nome = input("Nome da meta: ")
        indicador = input("Indicador (esperança/despesa/médicos): ").lower()
        while indicador not in ["esperança", "despesa", "médicos"]:
            print("Indicador inválido.")
            indicador = input("Indicador (esperança/despesa/médicos): ").lower()
        while True:
            try:
                valor = float(input("Valor pretendido: "))
                break
            except ValueError:
                print("Valor inválido. Por favor insira um número.")
        
        meta = {
            "nome": nome,
            "indicador": indicador,
            "valor": valor
        }

        self.lista_metas.append(meta)

        print("Meta criada com sucesso!")

        input("Prima ENTER para voltar ao menu...")


    def listar_metas(self):
        if len(self.lista_metas) == 0:
            print("Não existem metas criadas.")
        else:
            print("Lista de metas:")

            for i, meta in enumerate(self.lista_metas):
                print("\nMeta", i+1)
                print("Nome:", meta["nome"])
                print("Indicador:", meta["indicador"])
                print("Valor:", meta["valor"])

        input("Prima ENTER para voltar ao menu...")


    def editar_meta(self):
        if len(self.lista_metas) == 0:
            print("Não existem metas para editar.")
        else:
            for i, meta in enumerate(self.lista_metas):
                print(i + 1, "-", meta["nome"])

            while True:
                try:
                    escolha = int(input("Escolha a meta a editar: "))
                    break
                except ValueError:
                    print("Escolha inválida. Por favor insira um número.")

            if escolha > 0 and escolha <= len(self.lista_metas):

                meta = self.lista_metas[escolha - 1]

                meta["nome"] = input("Novo nome: ")
                meta["indicador"] = input("Novo indicador: ").lower()
                while meta["indicador"] not in ["esperança", "despesa", "médicos"]:
                    print("Indicador inválido.")
                    meta["indicador"] = input("Novo indicador: ").lower()
                while True:
                    try:
                        meta["valor"] = float(input("Novo valor: "))
                        break
                    except ValueError:
                        print("Valor inválido. Por favor insira um número.")

                print("Meta editada com sucesso!")

            else:
                print("Meta inválida.")

        input("Prima ENTER para voltar ao menu...")


    def apagar_meta(self):
        if len(self.lista_metas) == 0:
            print("Não existem metas para apagar.")
        else:
            for i, meta in enumerate(self.lista_metas):
                print(i + 1, "-", meta["nome"])

            while True:
                try:
                    escolha = int(input("Escolha a meta a apagar: "))
                    break
                except ValueError:
                    print("Escolha inválida. Por favor insira um número.")

            if escolha > 0 and escolha <= len(self.lista_metas):
                self.lista_metas.pop(escolha - 1)
                print("Meta apagada com sucesso!")
            else:
                print("Meta inválida.")

        input("Prima ENTER para voltar ao menu...")


    def visualizar_paises_cumprem_meta(self):
        if len(self.lista_metas) == 0:
            print("Não existem metas criadas.")
            input("Prima ENTER para voltar ao menu...")
            return


        for i, meta in enumerate(self.lista_metas):
            print(i + 1, "-", meta["nome"])


        while True:
            try:
                escolha = int(input("Escolha a meta: "))
                break
            except ValueError:
                print("Escolha inválida. Por favor insira um número.")

        if escolha <= 0 or escolha > len(self.lista_metas):
            print("Meta inválida.")
        else:

            meta = self.lista_metas[escolha - 1]

            print("Países que cumprem a meta:")

            for pais in self.lista_paises:

                valores = {}

                if meta["indicador"] == "esperança":
                    valores = pais.esperanca_vida

                elif meta["indicador"] == "despesa":
                    valores = pais.despesa

                elif meta["indicador"] == "médicos":
                    valores = pais.medicos


                for ano, valor in valores.items():

                    if valor >= meta["valor"]:
                        print(pais.nome, "-", ano, "-", valor)
                        break


        input("Prima ENTER para voltar ao menu...")








