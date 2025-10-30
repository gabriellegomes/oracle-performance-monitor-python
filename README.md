# 🧠 Monitoramento de Performance de Instruções Oracle com Python

## 📋 Descrição:

Realiza o monitoramento de performance de instruções SQL no Oracle Database.  
A app se conecta ao banco, faz a coleta das métricas de tempo de execução e de consumo de recursos.Posteriormente identifica as instruções mais lentas e gera um relatório excel, além de um gráfico e envia alerta, neste caso via webhook.

---

## ⚙️ Tecnologias:

- 🐍 Python 3.14  
- 🗄️ Oracle Database  
- 📦 Bibliotecas Python:
  - `oracledb` Conecta o Python ao banco de dados Oracle e executa as consultas SQL.
  - `pandas`  Realiza a leitura dos dados retornados do banco e organiza em tabelas (DataFrames) para análise.
  - `matplotlib`  Gera gráficos, neste caso o gráfico com as instruções mais lentas.
  - `openpyxl` Salva os dados em planilhas excel (performance_monitor_oracle.xlsx).
  - `requests` Envia mensagem HTTP para disparar alertas pelo Webhook (Poderia ser pelo teams, email e slack também).

---

## 🚀 Funcionalidades:

- Conexão direta com o Oracle Database.
- Coleta automática das **10 instruções mais lentas** (` via V$SQL`).
- Verifica o tempo médio por execução.
- Gera um gráfico de performance.
- Gera relatório em formato excel (`performance_monitor_oracle.xlsx`).
- Envia alertas automáticos via webhook quando houver instruções que ultrapassem o limite de tempo configurado, neste caso de 5 segundos.

---

## 🧩 Etapas:

**1. Clone este repositório:**

git clone https://github.com/seuusuario/oracle-query-monitor-python.git
cd oracle-query-monitor-python


**2. Instale todas as dependências:**

python -m pip install -r requirements.txt


**3. Configure o acesso ao banco e o webhook no script performance_monitor_oracle.py:**

dsn = oracledb.makedsn("HOST", 1521, service_name="seu_service_name")
conn = oracledb.connect(user="usuario", password="senha", dsn=dsn)

webhook_url = "https://webhook.site/seu-uuid"


**4. Execute o script:**

python monitor_oracle.py


**5. Consulte os resultados:**

No terminal: tabela com as 10 instruções mais lentas e alertas enviados.

No Excel: arquivo performance_monitor_oracle.xlsx com detalhes das instruções.

No Webhook: alerta JSON enviado quando instruções ultrapassarem o limite de tempo.


**📈 Exemplo de saída:**

Top 10 instruções com maior lentidão na base

SQL_ID	EXECUTIONS	AVG_EXEC_TIME_S
b6usrg82hwsa3	1214	6.83
8dtx09k12h...	78	5.92

Alerta enviado via webhook.

Gráfico gerado: Top 10 instruções com maior lentidão na base.
