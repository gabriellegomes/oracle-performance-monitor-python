# ==========================================
# MONITORAMENTO DE PERFORMANCE ORACLE
# Autor: Gabrielle Gomes
# ==========================================

import oracledb
import pandas as pd
import matplotlib.pyplot as plt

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
# 5️⃣ Alerta simples
# ==========================================
limite = 5  # segundos
alertas = df[df['AVG_EXEC_TIME_S'] > limite]

if not alertas.empty:
    print("\n⚠️ Consultas com tempo médio acima de", limite, "segundos:")
    print(alertas[['SQL_ID', 'AVG_EXEC_TIME_S']])
else:
    print("\n✅ Nenhuma consulta acima do limite de", limite, "segundos.")

# ==========================================
# 6️⃣ Exportação opcional
# ==========================================
df.to_excel("monitoramento_oracle.xlsx", index=False)
print("\n📁 Relatório salvo em 'monitoramento_oracle.xlsx'.")

# ==========================================
# 7️⃣ Encerramento da conexão
# ==========================================
conn.close()
print("\n🔒 Conexão encerrada.")
