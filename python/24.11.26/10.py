# as variáveis globais são usáveis em qualquer parte do código
# exemplo de variável global abaixo:
i = 0
# a variável "i" pode ser usado como contador, por exemplo, quando se usar o while:
while i < 10:
    print("i está menor que 10")
    i+=1 # aqui temos um incrementador para continuar a contagem a cada loop

# já as variáveis locais servem apenas dentro de uma parte do código, sendo a função.
#elas não podem ser usadas fora da função e seram consideradas "não declaradas"

#exemplo abaixo:
def funçãoExemplo():
    w = "exemplo"
print(w)
# apesar da variável existir, o código só vai ler ela quando estiver lendo a função.
print(funçãoExemplo())
# agora que o código está lendo a função, a variável "w" será lida normalmente.