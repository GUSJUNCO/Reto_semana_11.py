import random
import matplotlib.pyplot as plt

def simular_canica(niveles=12):
    """
    Simula la caída de una canica.
    Retorna el número del contenedor final.
    """
    posicion = 0
    
    # Ciclo para decidir izquierda (0) o derecha (1)
    for i in range(niveles):
        direccion = random.choice([0, 1])
        if direccion == 1:
            posicion = posicion + 1
            
    contenedor_final = posicion + 1
    return contenedor_final


def graficar_resultados(lista_datos):
    """
    Recibe la lista con los resultados de las canicas y genera un histograma.
    """
    print("Generando el gráfico...")
    
    # Configuramos el tamaño y el título del gráfico
    plt.figure(figsize=(10, 6))
    plt.title("Distribución de Canicas por Contenedor")
    plt.xlabel("Número de Contenedor")
    plt.ylabel("Cantidad de Canicas")
    
    # Creamos el histograma. 
    # Usamos bins=range(1, 15) para que las barras representen los contenedores del 1 al 13
    plt.hist(lista_datos, bins=range(1, 15), align='left', color='skyblue', edgecolor='black')
    
    # Mostramos el gráfico en pantalla
    plt.show()


def main():
    print("Iniciando la simulación de las 3,000 canicas...")
    
    # Lista para guardar los resultados (igual que la semana pasada)
    lista_canicas = []
    
    for i in range(3000):
        resultado = simular_canica()
        lista_canicas.append(resultado)
        
    print("Simulación terminada. Preparando los datos...")
    
    # Llamamos a la función de graficar pasándole nuestra lista
    graficar_resultados(lista_canicas)


# Bloque de ejecución
if __name__ == "__main__":
    main()