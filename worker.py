from analisador import analisar_log
import random
import time


def worker(arquivo, fila):
    """
    Worker com simulação de falhas reais
    """

    try:
        # simula tempo variável de processamento
        time.sleep(random.uniform(0.1, 0.6))

        # 🔥 SIMULA FALHA ALEATÓRIA (10% chance de crash)
        if random.random() < 0.1:
            raise Exception("Worker falhou durante processamento")

        resultado = analisar_log(arquivo)

        fila.put({
            "status": "ok",
            "data": resultado
        })

    except Exception as e:
        fila.put({
            "status": "erro",
            "arquivo": arquivo,
            "erro": str(e)
        })