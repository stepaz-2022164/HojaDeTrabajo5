import statistics
from core.simulacion import correrSimulacion
# from utils.graficador import generarGraficas

def ejecutarEscenario(nombreEscenario, intervalos, listaProcesos, capacidadRam, velocidadCpu, numCpus):
    print(f"\n{'='*50}")
    print(f" Ejecutando: {nombreEscenario} ")
    print(f"{'='*50}")
    
    resultadosEscenario = {}
    
    for intervalo in intervalos:
        print(f"\n>> Intervalo de llegada: {intervalo}")
        tiemposPromedio = []
        
        for numProcesos in listaProcesos:
            tiempos = correrSimulacion(
                numProcesos=numProcesos, 
                intervalo=intervalo, 
                capacidadRam=capacidadRam, 
                velocidadCpu=velocidadCpu, 
                numCpus=numCpus
            )
            
            promedio = statistics.mean(tiempos)
            desviacion = statistics.stdev(tiempos) if len(tiempos) > 1 else 0.0
            tiemposPromedio.append(promedio)
            
            print(f"Procesos: {numProcesos:3} | Tiempo Promedio: {promedio:6.2f} | Desviación Estándar: {desviacion:6.2f}")
            
        resultadosEscenario[intervalo] = tiemposPromedio
        
    return resultadosEscenario

if __name__ == "__main__":
    listaProcesos = [25, 50, 100, 150, 200]
    intervalos = [10, 5, 1]
    
    datosCompletos = {}

    datosCompletos["Caso Base"] = ejecutarEscenario(
        "Caso Base (RAM=100, Vel=3, CPU=1)", 
        intervalos, listaProcesos, 
        capacidadRam=100, velocidadCpu=3, numCpus=1
    )
    
    datosCompletos["Estrategia A - RAM 200"] = ejecutarEscenario(
        "Estrategia A (RAM=200, Vel=3, CPU=1)", 
        intervalos, listaProcesos, 
        capacidadRam=200, velocidadCpu=3, numCpus=1
    )
    
    datosCompletos["Estrategia B - CPU Rápido"] = ejecutarEscenario(
        "Estrategia B (RAM=100, Vel=6, CPU=1)", 
        intervalos, listaProcesos, 
        capacidadRam=100, velocidadCpu=6, numCpus=1
    )
    
    datosCompletos["Estrategia C - 2 CPUs"] = ejecutarEscenario(
        "Estrategia C (RAM=100, Vel=3, CPU=2)", 
        intervalos, listaProcesos, 
        capacidadRam=100, velocidadCpu=3, numCpus=2
    )
    