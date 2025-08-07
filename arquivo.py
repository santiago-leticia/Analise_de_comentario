'''Leticia Santiago e Silva | RM: 565799'''

def exibirComentarios(lista):
    print(f"Comentarios: {lista}")

def adicionarCometario(lista:list, cometario:str)->None:
    lista.append(cometario)
    print(f"Cometario adicionador: {cometario}")


def quantidadeNegativa(lista: list[str], n: list[str]) -> int:
    totalNegativo = 0
    negativas = [negativa.lower() for negativa in n]
    for frase in lista:
        diminuir = frase.lower()
        divide = diminuir.split()
        for palavraNegativas in divide:
            if palavraNegativas in negativas:
                totalNegativo += 1   
    return totalNegativo


def quantidadePositiva(lista: list[str], p: list[str]) -> list:
    totalPositiva = 0
    positiva = [positivo.lower() for positivo in p]
    for frase in lista:
        diminuir = frase.lower()
        divide = diminuir.split()
        for palavraPositiva in divide:
            if palavraPositiva in positiva:
                totalPositiva += 1   
    return totalPositiva

def palavraUteis(lista: list[str], comuns:list[str])->int:
    total=0
    palavraComum=[normal.lower() for normal in comuns]
    for letra in lista:
        diminuir=letra.lower()
        divide=diminuir.split()
        total+=len(letra)
        for palavrasUteis in divide:
            if palavrasUteis in palavraComum:
                total-=len(letra)
    return total  

def exibirAnalise(p, n, u):
    print(f"Comentários positivos: {p}"),   
    print(f"Comentários negativos: {n}"),
    print(f"Total de palavras úteis analisadas: {u}"),
    

import os
os.system("clear")
comentarios=[
    "O produto é excelente e muito bom!", 
    "pessimo atendimento. horrivel !", 
    "A entrega foi ruim, mas o produto é bom", 
    "Ótimo custo-benefício", 
    "Não gostei, é horrível",
    "pessimo"
    ]
palavrasComuns=['o','a','de','e','c']

palavrasPositivos=["bom","ótimo","excelente"]
palavrasNegativas=["ruim","pessimo","horrivel"]
while True:
    print("- Menu -")
    print("1. Exibir comentários")
    print("2. Adicionar novo comentários")
    print("3. Analisar comentarios")
    print("4. Sair")
    escolha= input("Escolha uma opção: ")

    match escolha:
        case '1':
            exibirComentarios(comentarios)
        case '2':
            comentarioNovo=input("Digite o comentario: ")
            adicionarCometario(comentarios, comentarioNovo)
        case '3':
            print("===== RESULTADO DA ANÁLISE =====") 
            listaPositivos=quantidadePositiva(comentarios, palavrasPositivos)
            listaNegativas=quantidadeNegativa(comentarios,palavrasNegativas)
            listaDePalavras=palavraUteis(comentarios,palavrasComuns)
            exibirAnalise(listaPositivos,listaNegativas,listaDePalavras)
        case '4':
            print("Finalizando")
            break
    input("Pressione alguma tecla para continuar . . .")       

