from collections import defaultdict
import csv
from typing import NamedTuple, Optional
from datetime import date, datetime
Medallas = NamedTuple('Medallas', [('oro', int), ( 'plata', int), ('bronce', int)])
Registro = NamedTuple('Registro', [
            ('ciudad_olimpica', str),
            ('fecha_inicio', date),
            ('pais', str),
            ('deporte', str),
            ('num_participantes', int),
            ('genero', str),
            ('medallas', Medallas),
            ('sede', bool)])

#Ejercicio 1
def lee_registros_olimpiadas(filename: str) -> list[Registro]:
    with open(filename, encoding="utf-8") as f:
        lector = csv.reader(f)
        next(lector)
        lista_final = []
        for ciudad_olimpica, fecha_incio, pais, deporte, num_participantes, genero, medallas, sede in lector:
            fecha_incio = datetime.strptime(fecha_incio, "%Y-%m-%d").date()
            num_participantes = int(num_participantes)
            medallas = parsea_medallas(medallas)
            sede = parsea_bool(sede)
            tupla = Registro(ciudad_olimpica, fecha_incio, pais, deporte, num_participantes, genero, medallas, sede)
            lista_final.append(tupla)
    return lista_final
            
def parsea_medallas(medallas:str)->int:
    divididas = medallas.split("-")
    
    tupla = Medallas(int(divididas[0]), int(divididas[1]), int(divididas[2]))
    return tupla

def parsea_bool(sede:str)->bool:
    if sede == "SI":
        sede = True
    else: 
        sede = False
    return sede

#Ejercicio 2
def deportes_ambos_generos(registros: list[Registro], anyo: int) -> set[str]:
    diccionario = defaultdict(set) 
    for e in registros:
        if e.fecha_inicio.year == anyo:
            diccionario[e.deporte].add(e.genero)
    resultado = set()
    for deporte, genero in diccionario.items():
        if len(genero) > 1:
            resultado.add(deporte)
    return  resultado

#Ejercicio 3
def deportes_mas_frecuentes(registros: list[Registro], n: int, genero: str)-> dict[str, list[tuple[str, int]]]:
    diccionario = defaultdict(int)
    for e in registros:
        if e.genero == genero:
            diccionario[e.deporte] += 1
    lista_ordenada = sorted(diccionario.items(), key = lambda t:t[1], reverse = True)[:n]
    
    return {genero: lista_ordenada}

#Ejercicio 4
def deporte_con_mas_paises_distintos_con_oro(registros: list[Registro],genero: Optional[str] = None) -> str:
    diccionario = defaultdict(set)
    for e in registros:                                                                                                             
        if genero == None or e.genero == genero:
            if e.medallas[0]>0:
                diccionario[e.deporte].add(e.pais)
    if not diccionario:
        return None
    orden = max(diccionario, key = lambda t:len(diccionario[t])) 
    return orden
                
                
#Ejercicio 5
def deportes_mas_participantes_de_genero_por_juego(registros: list[Registro],pais: str, genero: str) -> dict[str, list[str]]:
    diccionario = defaultdict(list)
    for e in registros:
        if e.pais == pais and e.genero == genero:
            anyo = str(e.fecha_inicio.year)[-2:]
            participacion_olimpica = e.ciudad_olimpica + anyo
            diccionario[participacion_olimpica].append((e.deporte,e.num_participantes))
    resultado = {}
    for deporte, lista_deporte in diccionario.items():
        ordenado = sorted(lista_deporte, key=lambda t:t[1], reverse= True)
        resultado[deporte] = ordenado[:3]
    return resultado

#Ejercicio 6
def deporte_con_todos_los_paises(registros: list[Registro]) -> bool:
    conjunto = set()
    diccionario = defaultdict(set)
    for e in registros:
        conjunto.add(e.pais)
        diccionario[e.deporte].add(e.pais)
    for lista_paises in diccionario.values():
        if conjunto == lista_paises:
            return True
        else:
            return False
        
    # for deporte, conjunto_paises in diccionario.items():
    #     if len(conjunto_paises) == len(conjunto):
    #         return True
    #     else:
    #         return False

#Ejercicio 7
def anyo_con_mayor_incremento_participantes_de_pais(registros: list[Registro],pais: str) -> tuple[int, int]:
    filtrado = []
    for e in registros:
        if e.pais == pais:
            filtrado.append((e.num_participantes, e.fecha_inicio.year))
    filtrado.sort(key=lambda t:t[1])
    lista = []
    for numero, año in filtrado:
        incremento = ((numero-(numero)[-1]),año)
        incremento_max = max(incremento, key=lambda t:t[0])
        total = (incremento_max,año)
        lista.append(total)
    return lista
        
   
    
        
    
        


    