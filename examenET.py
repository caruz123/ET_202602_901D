albumes={
    'AL001':['Tierra y Mar', 'Los Porteños', 'rock',2018,
'SonidoSur', True],
    'AL002': ['NocheEterna', 'Dark Room', 'metal', 2020,
'NightLabel', False],
    'AL003': ['Pop Hits 2022', 'Varios', 'pop', 2022, 'GlobalBeats', 
False],
    'AL004': ['Alma Latina', 'c. Reyes', 'salsa', 2019, 'RitmoVivo',
True],
    'AL005': ['Jazz en Casa', 'The Blue Trio', 'Jazz', 2021,
'BlueNote', False],
    'AL006': ['Electronica 5.0', 'DJ Phantom', 'electronica', 2023,
'WaveSound', False],
}

catalogo= {
    'AL001': [9990, 8],
    'AL002': [11990, 0],
    'AL003': [7990, 15],
    'AL004': [9990, 4],
    'AL005': [13990, 2],
    'AL006': [8990, 7],
}




def menu():
    print(""" MENU  
          1. Copia por género
          2. Búsqueda de album por rango de precio
          3. Actualizar precio de álbum
          4. Agregar álbum
          5. Eliminar álbum
          6. Salir
           """)
def leer_opcion():
    while True:
        try:
            opc=int(input('Ingrese una opción: '))
            if 1<= opc <=6:
                return opc
        except ValueError:
            pass
        print('error al ingresar el digito')


#validar campos de la tabla 
def validar_codigo():
    while True: 
        codigo=input('ingrese codigo de album: ').strip()
        if codigo !="":
            break
        else:
            return False
def validar_titulo():
    while True:
        tiutlo=input('ingrese codigo de album: ').strip()
        if tiutlo !="":
            break
        else:
            return False
def validar_artista():
    while True:
        tiutlo=input('ingrese codigo de album: ').strip()
        if tiutlo !="":
            break
        else:
            return False
def validar_genero():
    while True:
        genero=input('ingrese codigo de album: ').strip()
        if genero !="":
            break
        else:
            return False
def validar_año_lanzamiento():
    while True:
        año=int(input('ingrese año de lanzamiento: '))
        if año>0:
            break
        else:
            print('tiene que ingresar un numero entero mayor a cero ')
def validar_sello_discografico():
    while True:
        sello=input('ingrese codigo de album: ').strip()
        if sello !="":
            break 
def es_nacional(valor ):
    return valor == "s" or valor == "n"
def validar_precio():
    while True:
        precio=int(input('ingrese el precio: '))
        if precio>0:
            break
        else:
            print('tiene que ingresar un numero entero mayor a cero ')
def validar_copias():
    while True:
        precio=int(input('ingrese cantidad de copias: '))
        if precio>=0:
            break
        else:
            print('tiene que ingresar un numero entero o igual a cero ')
            return False

#aqui comienzan las opciones de menu de 1 a la 6 
def copias_genero(albumes, catalogo):
    total=0
    for catalogo in albumes:
        if albumes[catalogo][0].lower():
            print("total de generos:",total)


def buscar_codigo(albumes, catalogo):
    genero=input('ingrese nombre de genero musical: ')
    for catalogo in albumes:
        if catalogo == genero:
            return True
    return False

while True:
    menu()
    opc=leer_opcion()
    try:
        if opc ==1:
            print('copias de genero: ')
            copias_genero(albumes, catalogo)
        elif opc== 6:
            print('programa finalizado')
            break   
    except ValueError:
        print('error al ingresar datos')









#para recorrer es for ............ items  
# key,value
