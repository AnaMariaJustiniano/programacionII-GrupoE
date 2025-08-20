edades=[12,18,25,16]
for edad in edades:
    if edad>=18:
        print(edad)
edades.append(22)
edades.remove(12)
for edad in edades:
    print (edad)