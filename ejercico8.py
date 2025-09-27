nombre = input ("Introduce tu nombre: ")
opcion = input("Elige una opcion (1:mayusculas , 2:minusculas, 3:primera mayuscula )")

if opcion == "1":
    print(nombre.upper())
elif opcion == "2":
    print(nombre.lower())
elif opcion == "3":
    print(nombre.title())
else:
    print("error")