import random
import time
import tracemalloc
import csv

from guloso import guloso
from bottom_up import bottom_up


def medir_tempo(algoritmo, precos):
    tempos = []

    for _ in range(10):
        inicio = time.perf_counter()
        algoritmo(precos)
        fim = time.perf_counter()

        tempos.append(fim - inicio)

    return sum(tempos) / len(tempos)


def medir_memoria(algoritmo, precos):
    memorias = []

    for _ in range(10):
        tracemalloc.start()

        algoritmo(precos)

        atual, pico = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        memorias.append(pico / 1024)

    return sum(memorias) / len(memorias)


random.seed(42)

tamanhos = [100, 1000, 5000, 10000, 50000, 100000, 1000000]

with open("resultados.csv", "w", newline="") as arquivo:
    escritor = csv.writer(arquivo)

    escritor.writerow([
        "Tamanho",
        "Tempo Guloso",
        "Tempo Bottom-up",
        "Memoria Guloso",
        "Memoria Bottom-up"
    ])

    for n in tamanhos:
        precos = [random.randint(1, 1000) for _ in range(n)]

        tempo_guloso = medir_tempo(guloso, precos)
        tempo_dp = medir_tempo(bottom_up, precos)

        memoria_guloso = medir_memoria(guloso, precos)
        memoria_dp = medir_memoria(bottom_up, precos)

        print(f"\nTamanho da entrada: {n}")
        print(f"Tempo Guloso: {tempo_guloso:.8f} s")
        print(f"Tempo Bottom-up: {tempo_dp:.8f} s")
        print(f"Memória Guloso: {memoria_guloso:.2f} KiB")
        print(f"Memória Bottom-up: {memoria_dp:.2f} KiB")
        print("-" * 40)

        escritor.writerow([
            n,
            tempo_guloso,
            tempo_dp,
            memoria_guloso,
            memoria_dp
        ])

print("\nResultados salvos em resultados.csv")