
import mysql.connector, psutil, datetime, time

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "yourpassword",
    "database": "logs_db",
    "port": 3306
}

def log_metrics():
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    msg = f"CPU: {cpu}% MEM: {mem}%"
    cur.execute("INSERT INTO system_logs (cpu, memory, message, timestamp) VALUES (%s,%s,%s,%s)",
                (cpu, mem, msg, datetime.datetime.now()))
    conn.commit()
    conn.close()

if __name__ == "__main__":
    while True:
        log_metrics()
        time.sleep(5)
