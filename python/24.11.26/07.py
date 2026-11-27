def notas (n1,n2,n3):
    media = (n1 + n2 + n3)/3
    if(media >= 7):
        return "aprovado"
    elif(media >=5):
        return "recuperação"
    else:
        return "reprovado"
n1 = float(input(f"escreva a primeira nota do aluno: "))
n2 = float(input(f"escreva a segunda nota do aluno: "))
n3 = float(input(f"escreva a terceira nota do aluno: "))
print(notas(n1,n2,n3))