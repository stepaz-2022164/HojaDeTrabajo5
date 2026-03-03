import matplotlib.pyplot as plt
import os

# Genera y guarda las gráficas de tiempo promedio vs cantidad de procesos
def generarGraficas(listaProcesos, intervalos, datosCompletos):
    
    if not os.path.exists('resultados'):
        os.makedirs('resultados')

    for nombreEscenario, datosIntervalo in datosCompletos.items():
        plt.figure(figsize=(10, 6))
        
        for intervalo in intervalos:
            tiempos = datosIntervalo[intervalo]
            plt.plot(listaProcesos, tiempos, marker='o', label=f'Intervalo {intervalo}')
            
        plt.title(f'Tiempo Promedio vs Cantidad de Procesos\n{nombreEscenario}')
        plt.xlabel('Cantidad de Procesos')
        plt.ylabel('Tiempo Promedio en el Sistema')
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.7)

        nombreArchivo = nombreEscenario.split('(')[0].strip().replace(' ', '_')
        rutaGuardado = f'resultados/{nombreArchivo}.png'
        
        plt.savefig(rutaGuardado)
        plt.close()
        print(f"Gráfica guardada exitosamente: {rutaGuardado}")

    plt.figure(figsize=(10, 6))
    for nombreEscenario, datosIntervalo in datosCompletos.items():
        tiemposEstres = datosIntervalo[1] 
        nombreCorto = nombreEscenario.split('(')[0].strip()
        plt.plot(listaProcesos, tiemposEstres, marker='s', label=nombreCorto)
        
    plt.title('Comparación de Estrategias con Alta Carga (Intervalo de Llegada = 1)')
    plt.xlabel('Cantidad de Procesos')
    plt.ylabel('Tiempo Promedio en el Sistema')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    
    plt.savefig('resultados/Comparacion_Alta_Carga.png')
    plt.close()
    print("Gráfica comparativa guardada exitosamente: resultados/Comparacion_Alta_Carga.png")