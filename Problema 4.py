películas=[
    ["Cómo entrenar a tu dragón", 2010, 9, "Animación"],
    ["El código Da Vinci", 2006, 8, "Misterio"],
    ["Las crónicas de Narnia", 2005, 9, "Fantasía"],  
    ["Colombiana", 2011, 8, "Acción"],
    ["Your name", 2016, 10, "Anime"],
    ["La dama y el vagabundo", 1955, 8, "Animación"],
    ["Siempre a tu lado", 2009, 10, "Drama"]
]

def contar_titulos(matriz, calificación_minima, año_limite):
    
    contador = 0
    
    for pelicula in matriz: 
        if pelicula[2] >= calificación_minima and int(pelicula[1]) >= año_limite:
            contador += 1
            
    return contador 

umbral_calificación = int(input("Ingrese el umbral de calificación mínima: "))

año = int(input("Ingrese el año límite: "))

resultado = contar_titulos(películas, umbral_calificación, año)
print(f"Número de películas que cumplen con los criterios: {resultado}")