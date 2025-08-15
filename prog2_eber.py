
nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))


p1 = nota1 * 0.30
p2 = nota2 * 0.30
p3 = nota3 * 0.40


nf = p1 + p2 + p3


if nf >= 1 and nf <= 1.9:
    print("La nota es deficiente")
elif nf >= 2 and nf <= 2.9:
    print("La nota es insuficiente")
elif nf >= 3 and nf <= 4:
    print("Aprobado")
else:
    print("Destacado")
