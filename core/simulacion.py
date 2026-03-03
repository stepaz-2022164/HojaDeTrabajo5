import simpy
import random


def proceso(env, nombre, ram, cpu, velocidadCpu, tiemposEjecucion):
    tiempoLlegada = env.now

    memoriaNecesaria = random.randint(1, 10)
    
    yield ram.get(memoriaNecesaria)
    
    instruccionesPendientes = random.randint(1, 10)
    
    while instruccionesPendientes > 0:
        with cpu.request() as req:
            yield req
            
            yield env.timeout(1)

            instruccionesEjecutadas = min(instruccionesPendientes, velocidadCpu)
            instruccionesPendientes -= instruccionesEjecutadas

            if instruccionesPendientes > 0:
                decision = random.randint(1, 21)
                
                if decision == 1:
                    yield env.timeout(1) 
                elif decision == 2:
                    pass 

    yield ram.put(memoriaNecesaria)
    
    tiempoSalida = env.now
    tiempoTotal = tiempoSalida - tiempoLlegada
    tiemposEjecucion.append(tiempoTotal)


def generadorProcesos(env, numProcesos, intervalo, ram, cpu, velocidadCpu, tiemposEjecucion):
    for i in range(numProcesos):
        env.process(proceso(env, f"Proceso-{i}", ram, cpu, velocidadCpu, tiemposEjecucion))
        tiempoEspera = random.expovariate(1.0 / intervalo)
        yield env.timeout(tiempoEspera)


def correrSimulacion(numProcesos, intervalo, capacidadRam=100, velocidadCpu=3, numCpus=1, semilla=42):
    random.seed(semilla)
    env = simpy.Environment()
    
    ram = simpy.Container(env, init=capacidadRam, capacity=capacidadRam)
    cpu = simpy.Resource(env, capacity=numCpus)
    
    tiemposEjecucion = []

    env.process(generadorProcesos(env, numProcesos, intervalo, ram, cpu, velocidadCpu, tiemposEjecucion))

    env.run()
    
    return tiemposEjecucion