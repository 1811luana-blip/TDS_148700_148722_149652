from gestor import Gestor

def mostrar_menu():
    print("="*55)
    print("Plataforma de Monitorização de Indicadores de Saúde")
    print("="*55)
    
    print("1. Carregar datasets")
    print("2. Listar países")
    print("3. Consultar indicadores de um país / ano")
    print("4. Comparar indicadores entre países")
    print("5. Criar meta de saúde")
    print("6. Listar metas")
    print("7. Editar meta")
    print("8. Apagar meta")
    print("9. Visualizar países que cumprem uma meta selecionada")
    print("0. Sair")
    print("="*55)

gestor = Gestor()
#criar um objeto
while True:
    mostrar_menu()
    try:
        opção= int(input("Escolha uma opção: "))
    except ValueError:
        print("Opção inválida. Por favor insira um número de 0 a 9.") 
        input("Prima ENTER para voltar ao menu...")
        continue

    if opção == 1:
        gestor.carregar_datasets()

    elif opção == 2:
        gestor.listar_paises()

    elif opção == 3:
        gestor.consultar_indicadores()

    elif opção == 4:
        gestor.comparar_paises()

    elif opção == 5:
        gestor.criar_meta()

    elif opção == 6:
        gestor.listar_metas()

    elif opção == 7:
        gestor.editar_meta()

    elif opção == 8:
        gestor.apagar_meta()

    elif opção == 9:
        gestor.visualizar_paises_cumprem_meta()

    elif opção == 0:
        print("A sair...")
        break
    else:
        print("Opção inválida. Por favor insira um número de 0 a 9.")
        input("Prima ENTER para voltar ao menu...")