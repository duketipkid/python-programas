lista = [1,5,2,5,12,3,20,7,12]

lista.sort()    
lista.append([1,2,3,4,5,6])

for i in lista:
    print(i)

print(lista)

lista.extend([100,200,300,400])
print(lista)
print(lista.pop())
print(lista)
lista.reverse()
print(lista)
lista.reverse()