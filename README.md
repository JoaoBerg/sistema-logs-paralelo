# Sistema Paralelo de Análise de Logs

## Visão Geral

Este projeto implementa um sistema de análise de logs de segurança utilizando **processamento paralelo em Python**.

O objetivo é demonstrar como a divisão de tarefas e o uso de múltiplos processos podem reduzir o tempo de execução no processamento de grandes volumes de dados.

O sistema simula um ambiente de monitoramento de segurança com detecção de:

- Tentativas de login falhas
- Endereços IP suspeitos
- Comandos maliciosos (wget, curl)
- Eventos de firewall

## Tecnologias Utilizadas

- Python 3.10+
- multiprocessing (processos paralelos)
- queue (comunicação entre processos)
- matplotlib (visualização de desempenho)

## Dependências

Antes de executar o projeto, instale as dependências:
execute:
pip install matplotlib

## Resultado
O sistema demonstra ganho de performance significativo com paralelismo.

## Como executar
execute:
python main.py

## Sistema-Analise-Logs-Paralelo/
│
├── main.py            # Execução principal e comparação serial/paralela
├── worker.py          # Processos paralelos (workers)
├── analisador.py      # Lógica de análise dos logs
├── logs/              # Arquivos de log utilizados no teste
└── README.md


