import os
import multiprocessing
import time
import matplotlib.pyplot as plt

from worker import worker
from analisador import analisar_log


def listar_logs(pasta):
    return [
        os.path.join(pasta, f)
        for f in os.listdir(pasta)
        if f.endswith(".log")
    ]


def executar_serial(arquivos):
    inicio = time.time()

    for arquivo in arquivos:
        analisar_log(arquivo)

    fim = time.time()
    return fim - inicio


def executar_paralelo(arquivos):
    inicio = time.time()

    fila = multiprocessing.Queue()
    processos = []

    for arquivo in arquivos:
        p = multiprocessing.Process(target=worker, args=(arquivo, fila))
        processos.append(p)
        p.start()

    for p in processos:
        p.join()

    fim = time.time()
    return fim - inicio


def gerar_grafico(serial, paralelo):

    labels = ["Serial", "Paralelo"]
    tempos = [serial, paralelo]

    plt.figure(figsize=(6,4))
    plt.bar(labels, tempos)

    plt.title("Comparação de Performance")
    plt.ylabel("Tempo (segundos)")

    for i, v in enumerate(tempos):
        plt.text(i, v, f"{v:.2f}s", ha='center', va='bottom')

    plt.show()


def main():

    pasta_logs = "logs"
    arquivos = listar_logs(pasta_logs)

    print("\n=== EXECUÇÃO SERIAL ===")
    tempo_serial = executar_serial(arquivos)
    print(f"Tempo serial: {tempo_serial:.4f}s")

    print("\n=== EXECUÇÃO PARALELA ===")
    tempo_paralelo = executar_paralelo(arquivos)
    print(f"Tempo paralelo: {tempo_paralelo:.4f}s")

    print("\n=== GANHO DE PERFORMANCE ===")
    print(f"Speedup: {tempo_serial / tempo_paralelo:.2f}x")

    gerar_grafico(tempo_serial, tempo_paralelo)


if __name__ == "__main__":
    main()