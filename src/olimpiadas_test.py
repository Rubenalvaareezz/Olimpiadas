from olimpiadas import *
ruta = "C:/Users/ruben/OneDrive/Escritorio/UNIVERSIDAD/PROGRAMACIIÓN/Olimpiadas/data/CSV de la sesión 1"
#Ejercicio1
lectura = lee_registros_olimpiadas(ruta)
print(f"Se han leido {len(lectura)} registros")

print(f"---Los dos primeros son---")
for e in lectura[:2]:
    print(e)
    
print(f"---Los dos ultimos---")
for e in lectura[-2:]:
    print(e)
    
#Ejercicio2
deportes = deportes_ambos_generos(lectura,1984)
print(deportes)

#Ejercicio3
frecuencia = deportes_mas_frecuentes(lectura, n=5, genero = "MUJER")
print(f"Los 5 deportes más frecuentes para el género MUJER son: {frecuencia}")

#Ejercicio 4
medallas = deporte_con_mas_paises_distintos_con_oro(lectura, "HOMBRE")
print(medallas)


#Ejercicio 5
participacion = deportes_mas_participantes_de_genero_por_juego(lectura,"ESPAÑA","MUJER")
for e in participacion.items():
    print(e)
    
ejercicio6 = deporte_con_todos_los_paises(lectura)
print(ejercicio6)


ejercicio7 = anyo_con_mayor_incremento_participantes_de_pais(lectura, "ESPAÑA")
print(ejercicio7)