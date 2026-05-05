pacientes=[] #aqui ta a lista de pacientes

def adicionar_paciente():#função para adicionar os pacientes na lista
    nome=input("Qual o nome do paciente?\n")

# aqui eu to fazendo com que só aceite respostas dentro dos parametros por causa di while
    while True:
        try:
            idade=int(input("Qual a idade do paciente?\n"))
            if idade<0:
                print("Nasceu de uma semana foi? (Apenas idades entre 0 a 120 anos)")
            elif idade>120:
                print("Quem trabalha com fossis é paleontologos. (apenas idades entre 0 a 120 anos)")
            else:
                break
        except ValueError:
            print("Eu acredito em tu carinha, só numeros na idade.")

# mesma coisa, limitar o que o usuario pode responder e fazer um loop enquanto a resposta estiver errada
    while True:
        try:
            consultas=int(input("Qual o número de consultas (Minimo de 1 e maximo de 4)\n"))
            if consultas<1 or consultas>4:
                print("número de consultas indiponiveis, apenas 1 a 4 consultas podem ser marcadas por paciente")
            else:
                break
        except ValueError:
            print("SÓ NÚMEROS")

# enquanto o valor das consultas não estiverem dentro das normas, o codigo não vai para frente
    valor_consultas=[]
    for i in range (1,consultas+1):
        while True:
            try:
                preco=float(input(f"qual o valor da {i} consulta:\n"))
                if preco<50:
                    print("tá muito barato isso ai. Valor minimo de R$50,00\n")
                elif preco>1500:
                    print("Quer falir o irmão? Valor maximo de R$1500,00\n")
                else:
                    valor_consultas.append(preco)
                break
            except ValueError:
                print("Sabe digitar não? (SÓ NÚMEROS)")

    media_gastos=sum(valor_consultas)/len(valor_consultas)

# dicionario sobre cada paciente
    paciente={
        "nome": nome,
        "idade": idade,
        "consultas": valor_consultas,
        "media_gastos": media_gastos,
    }
    pacientes.append(paciente) #adicionando o dicionario na lista vazia la em cima

    print("\nPaciente adicionado :)\n") #só uma confirmação para o usuario que tudo deu certo


def listar_pacientes():# essa def deve listar cada um dos dicionario paciente já criados
    if len(pacientes)==0:
        print("não há pacientes registrados")
    else:
        for i in (pacientes):
            print(f"nome:{i['nome']} | idade:{i['idade']} | media de gastos:{i['media_gastos']:.2f}\n")


def ordenar_pacientes():#não muito oq falar, só to ordenando os pacientes com o sort
    if len(pacientes)==[]:
        print("não há pacientes registrados\n")
    else:
        pacientes.sort(key=lambda paciente: paciente["media_gastos"], reverse=True)
        print("pacientes por media de gastos")
        listar_pacientes()


def salvar_arquivos():#salvando os dados como .txt
    try:
        with open("pacientes.txt","w", encoding="utf-8") as arquivo:
            for i in pacientes:
                arquivo.write(f"{i['nome']},{i['idade']},{i['media_gastos']:.2f}")
        print("Tudo em riba padrin\n")
    except:
        ("Nada em riba, alguma coisa deu errado\n")

# aqui era pra ler o arquivo já salvo
def carregar_arquivo():
    try:
        with open("pacientes.txt","r") as i:
            pacientes.clear()
            for linha in i:
                nome, idade, media=linha.strip().split(",")
                pacientes.append({
                    "nome": nome,
                    "idade": int(idade),
                    "media_gastos": float(media)
                })
            print("dados carregados com sucesso\n")
    except FileNotFoundError:
        print("arquivo não encontrado\n")

#essa é a area que deve conectar todas as outras defs, servindo como o painel para o usuario fazer todas as operações a partir dela
def menu():
    while True:

        #todas as opções que a pessoa pode ter
        print("1. Adicionar paciente\n2. Listar pacientes\n3. Ordenar pacientes por gastos\n4. Salvar dados\n5. Carregar dados\n6. Sair")
        
        opcao=input("\n") # é o que vai servir para linkar essa def com as outras dependendo do valor

        if opcao=="1":
            adicionar_paciente()

        elif opcao=="2":
            listar_pacientes()

        elif opcao=="3":
            ordenar_pacientes()

        elif opcao=="4":
            salvar_arquivos()

        elif opcao=="5":
            carregar_arquivo()

        elif opcao=="6":
            salvar=input("Salvar as alteraçõe? s/n\n ").lower()
            if salvar=="s":
                salvar_arquivos()
                print("alterações salvas com sucesso")
                break
            elif salvar=="n":
                print("Não vai se arrepender depois em")
                break
            else:
                print("opção invalida")
                break
        else:
            print("Opção Invalida")
menu()
