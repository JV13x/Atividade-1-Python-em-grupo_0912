assentos = [0]*120
reservados = 0
nao_reservados = 0
valor = 25

while True:
    fila = int(input('Digite a fila: '))
    coluna = int(input('Digite a coluna: '))
    if coluna < 0 or fila < 0:
        print(f'O total arrecadado: R${reservados*valor},00')
        print(f'Quantidade de assentos reservados:{reservados} e não reservados:{len(assentos) - reservados}')
        nao_reservados = len(assentos)-reservados
        print(f'Porcentagem de assentos reservados:{reservados/len(assentos)*100}% e não reservados:{nao_reservados/len(assentos)*100}%')
        break
    elif fila < 1 or fila > 10 or coluna < 1 or coluna > 12:
        print('Assento indisponível!')
    else:
        
        posicao = (fila - 1) * 12 + (coluna - 1)

        
        if assentos[posicao] == 1:
            print("Esse assento já está reservado!")

        else:
            assentos[posicao] = 1
            reservados = reservados + 1
            print("Assento reservado com sucesso!")

    
    print("\nMapa da sala:")

    for i in range(10):
        for j in range(12):
            posicao = i * 12 + j
            print(assentos[posicao], end=" ")
        print()




#deverá ser exibido a quantidade e o percentual de assentos que
#foram reservados e não reservados.