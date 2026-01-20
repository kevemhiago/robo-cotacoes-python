import requests
import psycopg2
import time
from datetime import datetime

# Conexão com o Banco
conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="Clear21!"
)
cursor = conn.cursor()

print("🤖 ROBÔ LIGADO! Pressione Ctrl + C para parar.")

while True:
    try:
        # Busca Dólar e Bitcoin
        url = "https://economia.awesomeapi.com.br/last/USD-BRL,BTC-BRL"
        resposta = requests.get(url)
        dados = resposta.json()

        dolar = float(dados['USDBRL']['bid'])
        bitcoin = float(dados['BTCBRL']['bid'])

        # Salva no Banco
        cursor.execute("INSERT INTO cotacoes (moeda, valor) VALUES ('USD', %s)", (dolar,))
        cursor.execute("INSERT INTO cotacoes (moeda, valor) VALUES ('BTC', %s)", (bitcoin,))
        conn.commit()

        # Avisa na tela
        agora = datetime.now().strftime('%H:%M:%S')
        print(f"[{agora}] 💵 Dólar: {dolar} | 🪙 BTC: {bitcoin} (Salvo!)")
        
        time.sleep(10) # Espera 10 segundos

    except Exception as e:
        print(f"Erro: {e}")
        time.sleep(5)