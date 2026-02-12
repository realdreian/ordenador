with open('nomes_ficticios.txt', 'r', encoding='utf-8') as enter_list:
    nome = enter_list.readlines()

    nome.sort()

with open('nomes_tratados.txt', 'w', encoding='utf-8') as arq_saida:
    for nomes in nome:
        arq_saida.write(nomes.lower())

print('ARQUIVO GERADO')

