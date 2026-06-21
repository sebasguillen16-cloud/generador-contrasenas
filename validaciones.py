# Funciones para pedir datos al usuario y validarlos

def pedir_longitud():
    while True:
        dato = input("Cuantos caracteres quieres en tu contraseña (minimo 4): ")
        if dato.isdigit():
            longitud = int(dato)
            if longitud >= 4:
                return longitud
            else:
                print("Tiene que ser minimo 4")
        else:
            print("Eso no es un numero, intenta otra vez")


def pedir_si_no(pregunta):
    while True:
        resp = input(pregunta).lower()
        if resp == "s":
            return True
        elif resp == "n":
            return False
        else:
            print("Responde solo con s o n")