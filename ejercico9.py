magnitud = float (input("Introduce la magnitud del terremoto"))

if magnitud < 3:
    print("Muy leve")
if magnitud < 4:
    print ("Leve")
if magnitud < 5:
    print("Moderado")
if magnitud < 6:
    print("Fuerte")
if magnitud < 7:
    print("Muy fuerte")
else: 
    print("Extremo")