class Pais:

    def __init__(self, nome, codigo):
        self.nome = nome
        self.codigo = codigo
        self.esperanca_vida = {}
        self.despesa = {}
        self.medicos = {}

    def mostrar_indicadores(self, ano):
        print("País:", self.nome)
        print("Ano:", ano)

        if ano in self.esperanca_vida:
            print("Esperança de vida:", self.esperanca_vida[ano])
        else:
            print("Esperança de vida: sem dados")

        if ano in self.despesa:
            print("Despesa de saúde:", self.despesa[ano])
        else:
            print("Despesa de saúde: sem dados")

        if ano in self.medicos:
            print("Número de médicos:", self.medicos[ano])
        else:
            print("Número de médicos: sem dados")



    
    
    
    
    
  
   