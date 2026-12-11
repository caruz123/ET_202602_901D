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
menu()
leer_opcion()