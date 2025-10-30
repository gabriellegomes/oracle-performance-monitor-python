# ======================================================
# Monitoramento de performance de banco de dados Oracle
# ======================================================

import oracledb
import pandas
import matplotlib.pyplot
import requests

# ==========================================
# 1️⃣ Conexão com o banco de dados
# ==========================================

try:
    dsn  = oracledb.makedsn("hostname", 1521, service_name="service_name")
    conn = oracledb.connect(user="user", password="pwd", dsn=dsn)
    print("✅ Conexão com o banco de dados estabelecida com sucesso!")
except Exception as e:
    print("❌ Erro ao conectar no banco de dados:", e)
    exit()

# ==========================================================================
# 2️⃣ Consulta de métricas de performance através da v$sqlarea (10 mais lentas)
# ==============================================================================

query = """
SELECT 
    sql_id,
    executions,
    elapsed_time/1000000 AS elapsed_time_s,
    cpu_time/1000000 AS cpu_time_s,
    buffer_gets,
    disk_reads,
    (elapsed_time/DECODE(executions,0,1,executions))/1000000 AS avg_exec_time_s
FROM v$sqlarea
WHERE executions > 0
ORDER BY avg_exec_time_s DESC
FETCH FIRST 10 ROWS ONLY
"""

try:
    df = pandas.read_sql(query, conn)
    print("📊 Dados coletados com sucesso!")
except Exception as e:
    print("❌ Erro ao executar a query:", e)
    conn.close()
    exit()

# ==========================================
# 3️⃣ Exibição dos resultados
# ==========================================

print("\n🔹 Top 10 instruções com maior tempo de execução:\n")
print(df)

# ==========================================
# 4️⃣ Geração do gráfico
# ==========================================

matplotlib.pyplot.figure(figsize=(21,8))
matplotlib.pyplot.barh(df['SQL_ID'], df['AVG_EXEC_TIME_S'], color='red')
matplotlib.pyplot.xlabel('Tempo médio por execução')
matplotlib.pyplot.ylabel('SQL_ID')
matplotlib.pyplot.title('Top 10 instruções com maior lentidão na base')
matplotlib.pyplot.gca().invert_yaxis()
matplotlib.pyplot.tight_layout()
matplotlib.pyplot.show()

# ==========================================
# 5️⃣ Envio de alertas via Webhook
# ==========================================

WEBHOOK_URL = "https://webhook.site/a95f9f78-2324-4c8d-a89b-79546d73880e"  #Teste realizado no webhook.site. Faça alteração para seu UUID
LIMITE = 5  # segundos
def enviar_alerta(sql_id, tempo):
    """Função que envia o alerta via Webhook"""
    mensagem = {
        "text": f"🚨Uma query lenta foi encontrada na base !\nSQL_ID: {sql_id}\nTempo médio de: {tempo:.2f} segundos!"
    }
    try:
        response = requests.post(WEBHOOK_URL, json=mensagem)
        if response.status_code == 200:
            print(f"✅ Alerta enviado com sucesso para o SQL_ID {sql_id}")
        else:
            print(f"⚠️ Ocorreu um erro ao enviar o  alerta: código do erro {response.status_code}")
    except Exception as e:
        print(f"❌ Falha ao enviar o alerta: {e}")

# ==========================================
# 6️⃣ Verificação e envio de alertas
# ==========================================

alertas = df[df['AVG_EXEC_TIME_S'] > LIMITE]

if not alertas.empty:
    print(f"\n⚠️ Instruções com tempo médio acima de {LIMITE} segundos:")
    print(alertas[['SQL_ID', 'AVG_EXEC_TIME_S']])

    for _, row in alertas.iterrows():
        enviar_alerta(row['SQL_ID'], row['AVG_EXEC_TIME_S'])
else:
    print(f"\n✅ Nenhuma query igual ou maior a {LIMITE} segundos!")

# ==========================================
# 7️⃣ Exportação para arquivo excel
# ==========================================

df.to_excel("performance_monitor_oracle.xlsx", index=False)
print("\n📁 Relatório salvo no arquivo ecel 'performance_monitor_oracle.xlsx'.")

# ==========================================
# 8️⃣ Encerramento da conexão com o banco
# ==========================================

conn.close()
print("\n🔒 Conexão encerrada!")
