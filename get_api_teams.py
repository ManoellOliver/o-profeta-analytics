import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_TOKEN = os.getenv("API_KEY")

def list_league_teams_api(league_id):
    url = "https://v3.football.api-sports.io/teams"
    headers = {'x-apisports-key': API_TOKEN}
    
    # Vamos tentar primeiro a temporada 2024 (que cobre jan/2025) 
    # e depois a 2025 (que cobre jan/2026)
    for season in [2025, 2024]:
        print(f"📡 Tentando temporada {season} para Liga {league_id}...")
        params = {'league': league_id, 'season': season}
        
        try:
            response = requests.get(url, headers=headers, params=params)
            data = response.json()
            teams = data.get('response', [])
            
            if teams:
                print(f"✅ Sucesso na temporada {season}!")
                print(f"\nCopie estes nomes para o seu normalizer.py:")
                print("-" * 40)
                nomes = sorted([t['team']['name'] for t in teams])
                for n in nomes:
                    print(f"    '{n}': '{n}',")
                return
        except Exception as e:
            continue
            
    print("❌ Não foi possível encontrar times para esta liga em 2024 ou 2025.")

if __name__ == "__main__":
    id_escolhido = input("Digite o ID da liga (39, 140, 78, 135): ")
    list_league_teams_api(int(id_escolhido))