import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_TOKEN = os.getenv("API_KEY")

def check_games_for_date(target_date):
    url = "https://v3.football.api-sports.io/fixtures"
    headers = {'x-apisports-key': API_TOKEN}
    params = {'date': target_date}
    
    print(f"\n📡 Consultando API para a data: {target_date}...")
    
    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()
        matches = data.get('response', [])
        
        if not matches:
            print(f"⚠️  Nenhum jogo encontrado para {target_date} em NENHUMA liga.")
            return

        print(f"✅ Sucesso! Encontrei {len(matches)} jogos no total.")
        print("-" * 50)
        
        # Vamos listar apenas os primeiros 20 jogos para não lotar a tela
        for item in matches[:20]:
            league_name = item['league']['name']
            league_id = item['league']['id']
            home = item['teams']['home']['name']
            away = item['teams']['away']['name']
            status = item['fixture']['status']['short']
            
            print(f"[{status}] ID: {league_id} | {league_name}: {home} vs {away}")
            
        if len(matches) > 20:
            print(f"\n... e mais {len(matches) - 20} jogos.")

    except Exception as e:
        print(f"❌ Erro na consulta: {e}")

if __name__ == "__main__":
    data_teste = input("Qual data testar? (AAAA-MM-DD): ")
    check_games_for_date(data_teste)