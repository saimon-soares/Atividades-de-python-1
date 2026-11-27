def soma(x,y):
    t = x+y
    return t
def subtração(x,y):
    t = x-y
    return t
def multiplicação(x,y):
    t = x*y
    return t
def divisão(x,y):
    if (y == 0):
        return "nao da pra dividir por 0"
    else:
        t = x/y
    return t
x = int(input("fala o primeiro número: "))
y = int(input("fala o segundo número: "))
z = input("escolha umas das quatro operações: ")
def executar():
    if (z == "soma"):
        print(soma(x,y))
    if (z == "subtração"):
        print(subtração(x,y))
    if (z == "multiplicação"):
        print(multiplicação(x,y))
    if (z == "divisão"):
        print(divisão(x,y))
executar()