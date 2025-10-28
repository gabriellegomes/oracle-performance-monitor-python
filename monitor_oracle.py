# ==========================================
# MONITORAMENTO DE PERFORMANCE ORACLE
# Autor: Gabrielle Gomes
# ==========================================

import oracledb
import pandas as pd
import matplotlib.pyplot as plt
import requests

# ==========================================
# 1️⃣ Conexão com o Oracle
# ==========================================
try:
    dsn = oracledb.makedsn("Billy", 1521, service_name="XEPDB1")
    conn = oracledb.connect(user="monitor", password="senha123", dsn=dsn)
    print("✅ Conexão estabelecida com sucesso!")
except Exception as e:
    print("❌ Erro ao conectar:", e)
    exit()

# ==========================================
# 2️⃣ Consulta de métricas de performance
# ==========================================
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
    df = pd.read_sql(query, conn)
    print("📊 Dados coletados com sucesso!")
except Exception as e:
    print("❌ Erro ao executar a query:", e)
    conn.close()
    exit()

# ==========================================
# 3️⃣ Exibição dos resultados
# ==========================================
print("\n🔹 Top 10 Consultas Mais Lentas:\n")
print(df)

# ==========================================
# 4️⃣ Geração do gráfico
# ==========================================
plt.figure(figsize=(10,6))
plt.barh(df['SQL_ID'], df['AVG_EXEC_TIME_S'], color='orange')
plt.xlabel('Tempo médio por execução (s)')
plt.ylabel('SQL_ID')
plt.title('Top 10 Consultas Mais Lentas no Oracle')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# ==========================================
# 5️⃣ Envio de alertas via Webhook
# ==========================================
WEBHOOK_URL = "https://webhook.site/a95f9f78-2324-4c8d-a89b-79546d73880e"  # 🔗 Substitua pelo seu link
LIMITE = 5  # segundos

def enviar_alerta(sql_id, tempo):
    """Função para enviar alerta via webhook (webhook.site, Teams, Slack, etc.)"""
    mensagem = {
        "text": f"🚨 Consulta lenta detectada!\nSQL_ID: {sql_id}\nTempo médio: {tempo:.2f} segundos"
    }
    try:
        response = requests.post(WEBHOOK_URL, json=mensagem)
        if response.status_code == 200:
            print(f"✅ Alerta enviado com sucesso para SQL_ID {sql_id}")
        else:
            print(f"⚠️ Erro ao enviar alerta: código {response.status_code}")
    except Exception as e:
        print(f"❌ Falha ao enviar alerta: {e}")

# ==========================================
# 6️⃣ Verificação e envio de alertas
# ==========================================
alertas = df[df['AVG_EXEC_TIME_S'] > LIMITE]

if not alertas.empty:
    print(f"\n⚠️ Consultas com tempo médio acima de {LIMITE} segundos:")
    print(alertas[['SQL_ID', 'AVG_EXEC_TIME_S']])

    for _, row in alertas.iterrows():
        enviar_alerta(row['SQL_ID'], row['AVG_EXEC_TIME_S'])
else:
    print(f"\n✅ Nenhuma consulta acima do limite de {LIMITE} segundos.")

# ==========================================
# 7️⃣ Exportação opcional
# ==========================================
df.to_excel("monitoramento_oracle.xlsx", index=False)
print("\n📁 Relatório salvo em 'monitoramento_oracle.xlsx'.")

# ==========================================
# 8️⃣ Encerramento da conexão
# ==========================================
conn.close()
print("\n🔒 Conexão encerrada.")
