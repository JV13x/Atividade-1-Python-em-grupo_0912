

#função q cadastra os pacientes e confere se o nome n ta vazio
#aqui tbm define que se for consulta pega o nome e o telefone do dicionario, atriubui a especialide e adiciona td a lista consultas
#faz o msm com internaçao so que atribui a data e adicona tudo a lista pacientes (s no final)
def preencher_paciente(tipo):

    nome = input("Nome do paciente: ").strip()

    while nome == "":
        print("O nome não pode ficar vazio!")
        nome = input("Digite o nome novamente: ").strip()

    telefone = input("Telefone: ")

    paciente = {
        "nome": nome,
        "telefone": telefone
    }

    if tipo == "consulta":
        especialidade = input("Especialidade: ").strip()
        paciente["especialidade"] = especialidade

    elif tipo == "internacao":
        data = input("Data da internação: ")
        paciente["data"] = data

    return paciente

#funçao pra atribuir o "valor"(chave) a "consultas" vai pegar o dicionario paciente com nome e telefone e adicionar mais o valor 120 ou 150 dentro da lista consultas (retrona um dicionario dentro da lista)
#so conta se for pediatria se for qualquer coisa diferente desse nome vai atribuir 120 ao "valor"(chave)
#aqui atribui apenas o valor!!! a chave especialidade é atribuida na funçao de preencher o cadastro
def consulta_ambulatorial(consultas):

    print("\n===== CONSULTA AMBULATORIAL =====")

    paciente = preencher_paciente("consulta")

    if paciente["especialidade"].lower() == "pediatria":
        valor = 150
    else:
        valor = 120

    paciente["valor"] = valor

    consultas.append(paciente)

    print("Consulta cadastrada com sucesso!")
    print("Valor da consulta: R$", valor)

#Função de internação, no while verifica se o numero do quarto foi digitado corretamente
#execura a pergunta da data da internação
#pega o nome e o telefone (dicionario paciente) ja com a data preenchida da função (preencher_paciente)
#atribui a chave quarto e o valor numero do quarto ao dicionario criado dentro da lista pacientes ("s"no final)
# o numero -1 é pra tratar o indice q começa em 0
#aq tbm ja ta o contador de internações contando +1 no total_internaçoes td vez q a função tem numero valido
def internacao(quartos, pacientes, total_internacoes):

    print("\n===== INTERNAÇÃO =====")

    numero = int(input("Digite o número do quarto (1 a 20): "))

    while numero < 1 or numero > 20:
        print("Número de quarto inválido!")
        numero = int(input("Digite o número do quarto (1 a 20): "))

    if quartos[numero - 1] == True:
        print("Quarto Ocupado!")
    else:
        paciente = preencher_paciente("internacao")

        quartos[numero - 1] = True

        paciente["quarto"] = numero

        pacientes.append(paciente)

        total_internacoes = total_internacoes + 1

        print("Quarto reservado com sucesso!")

    return total_internacoes


#Funçao que exibe os 20 quartos e mostra se ta ocupado
#i + 1 é so pra n exibir "quarto 0"
def listar_quartos(quartos):

    print("\n===== QUARTOS DO HOSPITAL =====")

    for i in range(20):

        if quartos[i] == True:
            print("Quarto", i + 1, "- Ocupado")
        else:
            print("Quarto", i + 1, "- Disponível")

#Função da alta hospitalar, o paciente recebe a alta de acordo com seu numero de quarto
#tbm tem de novo a verificação do numero do quarto
#verificação se o quarto ja foi liberado e remove o paciente, o quarto volta a receber false(vazio)

def alta_hospitalar(quartos, pacientes):

    print("\n===== ALTA HOSPITALAR =====")

    numero = int(input("Digite o número do quarto (1 a 20): "))

    while numero < 1 or numero > 20:
        print("Número de quarto inválido!")
        numero = int(input("Digite o número do quarto (1 a 20): "))

    if quartos[numero - 1] == False:
        print("Esse quarto já está disponível!")
    else:
        quartos[numero - 1] = False

        for paciente in pacientes:
            if paciente["quarto"] == numero:
                pacientes.remove(paciente)
                break

        print("Alta hospitalar realizada com sucesso!")


#Pega a quantidade de consultas(quantidade de dicionarios criados dentro da lista consultas)
#cria a variavel total_consultas = 0 (iniciada em zero) talvez essa nem precise, mas to com sono.
#percorre com for a lista consultas e adiciona o valor de valor(chave) a variavel total_consultas
#pega o total de internações na variavel total_internacoes e armazena em total_internacoes_valor multiplicando por 500
#soma o total de consultas com o total de internaçoes geral um total de tudo
#depois só exibe tudo na tela com print
def faturamento(consultas, total_internacoes):

    print("\n===== FATURAMENTO =====")

    quantidade_consultas = len(consultas)

    total_consultas = 0

    for paciente in consultas:
        total_consultas = total_consultas + paciente["valor"]

    total_internacoes_valor = total_internacoes * 500

    total_geral = total_consultas + total_internacoes_valor

    print("Número de consultas:", quantidade_consultas)
    print("Número de internações:", total_internacoes)

    print("Total faturado em consultas: R$", total_consultas)
    print("Total faturado em internações: R$", total_internacoes_valor)

    print("Total geral arrecadado: R$", total_geral)


#main, pra definir o menu, numero de quartos iniciando como vazios(false)
#pacientes como uma lista vazia, consultas como uma lista vazia e total de internações como 0
#os casos apontando para cada função que vai ser executada

def main():

    quartos = [False] * 20

    pacientes = []
    consultas = []

    total_internacoes = 0

    while True:

        print('''
================================================
    HOSPITAL NÓS
================================================
1 - Consulta Ambulatorial
2 - Internação
3 - Alta Hospitalar
4 - Listar Quartos
5 - Faturamento
6 - Sair Programa
=================================================
''')
        opcao = int(input("Escolha uma opção: "))

        match opcao:

            case 1:
                consulta_ambulatorial(consultas)

            case 2:
                total_internacoes = internacao(
                    quartos, pacientes, total_internacoes
                )

            case 3:
                alta_hospitalar(quartos, pacientes)

            case 4:
                listar_quartos(quartos)

            case 5:
                faturamento(consultas, total_internacoes)

            case 6:
                print("Encerrando o programa...")
                break

            case _:
                print("Opção inválida!")


if __name__ == "__main__":
    main()







