i=0
listanum = []
listapares = []
def filtro(listanum):
    i=0
    for x in listanum:
        if(listanum[i] % 2 == 0):
            listapares.append(listanum[i])
        i+=1
    return listapares
for x in range(0, 10):
    listanum.append(int(input("digite dez números:\n>")))
print(f"os números pares da sua lista:\n> {filtro(listanum)}")