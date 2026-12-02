import csv
import matplotlib.pyplot as plt

tamanhos = []
tempo_guloso = []
tempo_dp = []
memoria_guloso = []
memoria_dp = []

with open("resultados.csv", "r") as arquivo:
    leitor = csv.DictReader(arquivo)

    for linha in leitor:
        tamanhos.append(int(linha["Tamanho"]))
        tempo_guloso.append(float(linha["Tempo Guloso"]))
        tempo_dp.append(float(linha["Tempo Bottom-up"]))
        memoria_guloso.append(float(linha["Memoria Guloso"]))
        memoria_dp.append(float(linha["Memoria Bottom-up"]))


# Gráfico de tempo de execução

plt.figure(figsize=(10, 6))

plt.plot(tamanhos, tempo_guloso, marker="o", label="Guloso")
plt.plot(tamanhos, tempo_dp, marker="s", label="Bottom-up")

plt.title("Comparação do tempo médio de execução")
plt.xlabel("Tamanho da entrada")
plt.ylabel("Tempo (segundos)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("grafico_tempo.png", dpi=300)


# Gráfico de consumo de memória

plt.figure(figsize=(10, 6))

plt.plot(tamanhos, memoria_guloso, marker="o", label="Guloso")
plt.plot(tamanhos, memoria_dp, marker="s", label="Bottom-up")

plt.title("Comparação do consumo de memória")
plt.xlabel("Tamanho da entrada")
plt.ylabel("Memória (KiB)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("grafico_memoria.png", dpi=300)

plt.show()