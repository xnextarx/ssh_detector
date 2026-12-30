# que lea un registro de accesos y muestre las IP con 3 fallos o más, de mayor a menor número de fallos.

'''Los accesos OK no cuentan.
Las líneas en blanco no dan error (hay una en el ejemplo).
El límite es un parámetro con valor por defecto 3.
Una función cuenta los fallos, otra filtra y otra muestra.
Si ninguna IP llega al límite, no muestra nada. '''

def leer(archivo: str) -> list:

    with open(archivo, "r", encoding="utf-8") as f:

        texto = f.readlines()

    return texto

def contar(texto: list) -> dict:

    accesos_malos = {}

    for acceso in texto:

        if len(acceso.strip()) == 0:
            continue

        palabras = acceso.split()

        if palabras[0] != "FALLO":
            continue

        if palabras[2] not in accesos_malos:

            accesos_malos[palabras[2]] = 1

        else:
            accesos_malos[palabras[2]] += 1

    return accesos_malos


def filtrar(accesos_malos: dict, limite: int) -> dict:

    accesos_malos_filtrados = {}

    for k, v in accesos_malos.items():

        if v >= limite:
            accesos_malos_filtrados[k] = v

    return accesos_malos_filtrados


def ordenar(diccionario):
    return diccionario[1]


def mostrar(accesos_malos: dict):


    lista_accesos = sorted(accesos_malos.items(), key=ordenar, reverse=True)

    for acceso in lista_accesos:
        
        print(acceso[0] + ":", acceso[1])



def main():

    archivo: str = input("Nombre del archivo: ")

    num_limite = input("Límite de accesos: ")

    if (len(num_limite.strip()) == 0):
        num_limite = 3    

    lista = leer(archivo)

    mostrar(filtrar(contar(lista), int(num_limite)))

if __name__ == "__main__":
    main()

