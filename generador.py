import random
import string

def crear_lista_caracteres(mayus, numeros, simbolos):
    caracteres = string.ascii_lowercase

    if mayus:
        caracteres = caracteres + string.ascii_uppercase
    if numeros:
        caracteres = caracteres + string.digits
    if simbolos:
        caracteres = caracteres + "!@#$%&*"

    return caracteres


def crear_contrasena(longitud, caracteres):
    contrasena = ""
    for i in range(longitud):
        letra = random.choice(caracteres)
        contrasena = contrasena + letra
    return contrasena