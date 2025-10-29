# 🧠 Monitoramento de Performance de Consultas Oracle com Python

## 📋 Descrição do Projeto

Este projeto realiza o **monitoramento automático de performance de consultas SQL** no Oracle Database.  
A aplicação se conecta ao banco usando um usuário comum, coleta métricas de tempo e consumo de recursos, identifica as consultas mais lentas e gera **relatórios, gráficos e alertas automáticos via webhook**.

É uma solução prática para quem deseja acompanhar gargalos de performance sem depender de ferramentas pagas.

---

## ⚙️ Tecnologias utilizadas

- 🐍 Python 3.14  
- 🗄️ Oracle Database  
- 📦 Bibliotecas Python:
  - `oracledb`
  - `pandas`  
  - `matplotlib`  
  - `openpyxl` 
  - `requests`

---

## 🚀 Funcionalidades

- Conexão direta com o Oracle Database.
- Coleta automática das **10 consultas mais lentas** (`V$SQL`).
- Cálculo do tempo médio por execução.
- Geração de **gráficos de performance**.
- Exportação de relatório em **Excel** (`monitoramento_oracle.xlsx`).
- **Envio de alertas automáticos via webhook** quando consultas ultrapassam o limite de tempo configurado.

---

## 🧩 Como usar

**1. Clone este repositório:**

git clone https://github.com/seuusuario/oracle-query-monitor-python.git
cd oracle-query-monitor-python


**2. Instale as dependências:**

python -m pip install -r requirements.txt


**3. Configure as credenciais do Oracle e o webhook no script monitor_oracle.py:**

dsn = oracledb.makedsn("HOST", 1521, service_name="XEPDB1")
conn = oracledb.connect(user="usuario", password="senha", dsn=dsn)

webhook_url = "https://webhook.site/SEU-UUID-AQUI"


**4. Execute o script:**

python monitor_oracle.py


**5. Veja os resultados:**

No terminal: tabela com as 10 consultas mais lentas e alertas enviados.

No Excel: arquivo monitoramento_oracle.xlsx com detalhes das consultas.

No Webhook: alerta JSON enviado quando consultas ultrapassam o limite configurado.


**📈 Exemplo de saída:**

Top 10 Consultas Mais Lentas:

SQL_ID	EXECUTIONS	AVG_EXEC_TIME_S
b6usrg82hwsa3	1214	6.83
8dtx09k12h...	78	5.92

Alerta enviado via webhook.

Gráfico gerado: Top 10 Consultas Mais Lentas no Oracle.
![alt text](image.png)