from validaciones import pedir_longitud, pedir_si_no
from generador import crear_lista_caracteres, crear_contrasena

print("GENERADOR DE CONTRASEÑAS")
print("------------------------")

longitud = pedir_longitud()

print("\nQue quieres incluir en tu contraseña?")
mayus = pedir_si_no("Mayusculas? (s/n): ")
numeros = pedir_si_no("Numeros? (s/n): ")
simbolos = pedir_si_no("Simbolos? (s/n): ")

caracteres = crear_lista_caracteres(mayus, numeros, simbolos)
contrasena = crear_contrasena(longitud, caracteres)

print("\nTu contraseña es:", contrasena)

copiar = pedir_si_no("\nQuieres copiarla al portapapeles? (s/n): ")
if copiar:
    try:
        import pyperclip
        pyperclip.copy(contrasena)
        print("Copiada!")
    except:
        print("No se pudo copiar, instala pyperclip")