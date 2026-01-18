# 📊 Pipeline ETL - Análise de Marketing Bancário

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Pandas](https://img.shields.io/badge/Library-Pandas-150458)
![Status](https://img.shields.io/badge/Status-Concluído-green)

Este projeto é um desafio prático de **Engenharia de Dados** e **Ciência de Dados**, focado na construção de um pipeline **ETL** (Extração, Transformação e Carregamento).

O objetivo é processar uma base de dados de clientes bancários para gerar mensagens de marketing personalizadas, simulando o trabalho de uma IA generativa através de regras de negócio em Python.

## 🚀 O Desafio

O projeto resolve o seguinte fluxo de dados:

1.  **Extract (Extração):** Leitura de dados brutos de um arquivo CSV (`clientes.csv`).
2.  **Transform (Transformação):** Aplicação de lógica de negócios para segmentar clientes (Standard, Gold, Platinum) e gerar mensagens personalizadas de upsell.
3.  **Load (Carregamento):** Armazenamento dos dados enriquecidos em um novo arquivo (`clientes_processados.csv`) pronto para uso pelo time de Marketing.

## 🛠️ Tecnologias Utilizadas

* **Python**: Linguagem principal.
* **Pandas**: Para manipulação e análise de dados tabulares.
* **CSV**: Formato de armazenamento de dados.

## 📂 Estrutura do Projeto

```bash
├── clientes.csv             # Arquivo de entrada (Dados simulados)
├── etl_script.py            # Script Python com a lógica do ETL
├── clientes_processados.csv # Arquivo de saída (Gerado automaticamente)
└── README.md                # Documentação do projeto