# 🧠 Monitoramento de Performance de Consultas Oracle com Python

## 📋 Descrição do Projeto

Este projeto realiza o **monitoramento automático de performance de consultas SQL** no Oracle Database.  
A aplicação se conecta ao banco usando **um usuário comum**, coleta métricas de tempo e consumo de recursos, identifica as consultas mais lentas e gera **relatórios e gráficos automáticos**.

É uma solução para quem desejam acompanhar gargalos de performance sem depender de ferramentas pagas.

---

## ⚙️ Tecnologias utilizadas

- 🐍 Python 3.14  
- 🗄️ Oracle Database  
- 📦 Bibliotecas Python:
  - `oracledb`  
  - `pandas`  
  - `matplotlib`  
  - `openpyxl` 

---

## 🚀 Funcionalidades

- Conexão direta com o Oracle Database.
- Coleta automática das **10 consultas mais lentas** (`V$SQL`).
- Cálculo do tempo médio por execução.
- Geração de **gráficos de performance**.
- Exportação de relatório em **Excel** (`monitoramento_oracle.xlsx`).
- Pode ser configurado para alertas automáticos em consultas acima de um limite.

---

## 🧩 Como usar

1. Clone este repositório:


git clone https://github.com/seuusuario/oracle-query-monitor-python.git
cd oracle-query-monitor-python

2. Instale as dependências:

pip install oracledb pandas matplotlib openpyxl

3.Configure as credenciais de conexão no script monitor_oracle.py:

import oracledb

conn = oracledb.connect(
    user="user",
    password="pwd",
    dsn="host:1521/service_name"
)

4.Execute o script:

python monitor_oracle.py

5.Confira o gráfico gerado e o relatório monitoramento_oracle.xlsx.


📈 Exemplo de Saída

Top 10 Consultas Mais Lentas:

SQL_ID	EXECUTIONS	AVG_EXEC_TIME_S
b2xkq2cf7d…	1214	6.83
8dtx09k12h…	78	5.92

