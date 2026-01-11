import os
import requests
from datetime import datetime
from dotenv import load_dotenv
from normalizer import normalize_name
# Importamos também o get_team_stats para pegar os emojis
from utils import load_league_data, calculate_expectancy, calculate_probabilities, get_team_stats

load_dotenv()
API_TOKEN = os.getenv("API_KEY")

MAPA_LIGAS = {
    39: ('Premier_League', 'europeia'),
    140: ('LaLiga_1', 'europeia'),
    78: ('Bundesliga', 'europeia'),
    61: ('Ligue_1', 'europeia'),
    135: ('Serie_A', 'europeia'),
    94: ('Portugal_1', 'europeia'),
    71: ('Brasileirao_A', 'brasileirao')
}

def run_total_scan(target_date):
    url = "https://v3.football.api-sports.io/fixtures"
    headers = {'x-apisports-key': API_TOKEN}
    params = {'date': target_date, 'timezone': 'America/Sao_Paulo'}
    
    try:
        print(f"\n📡 [Request] Buscando TODOS os jogos para: {target_date}...")
        response = requests.get(url, headers=headers, params=params)
        data = response.json()
        all_matches = data.get('response', [])

        if not all_matches:
            print(f"❌ A API não retornou NENHUM jogo para o dia {target_date}.")
            return

        print(f"✅ Sucesso: {len(all_matches)} jogos encontrados.")
        encontrou_algo = False

        for item in all_matches:
            league_id = item['league']['id']
            if league_id in MAPA_LIGAS:
                encontrou_algo = True
                folder_name, league_type = MAPA_LIGAS[league_id]
                
                home_api = item['teams']['home']['name']
                away_api = item['teams']['away']['name']
                status = item['fixture']['status']['short']

                df_history = load_league_data(folder_name, league_type)
                if df_history.empty: continue

                # 1. Normalização
                home_csv = normalize_name(home_api)
                away_csv = normalize_name(away_api)
                
                # 2. Capturar Emojis de Forma (Form Guide)
                # O get_team_stats agora retorna (stats, emoji_string)
                _, form_home = get_team_stats(home_csv, df_history)
                _, form_away = get_team_stats(away_csv, df_history)

                # 3. Cálculos de Probabilidade
                home_exp, away_exp = calculate_expectancy(home_csv, away_csv, df_history)
                p_home, p_draw, p_away = calculate_probabilities(home_exp, away_exp)
                
                # --- EXIBIÇÃO FORMATADA ---
                print(f"\n" + "="*50)
                print(f"🏆 LIGA: {folder_name}")
                print(f"⚽ JOGO: {home_csv} [{form_home}] vs {away_csv} [{form_away}]")
                print(f"📊 Probabilidades: Casa {p_home:.1f}% | Empate {p_draw:.1f}% | Fora {p_away:.1f}%")

        if not encontrou_algo:
            print(f"\nℹ️ Nenhum jogo das suas ligas mapeadas para {target_date}.")

    except Exception as e:
        print(f"❌ Erro crítico: {e}")

if __name__ == "__main__":
    hoje = datetime.now().strftime('%Y-%m-%d')
    data_input = input(f"Data (Enter para {hoje}): ").strip() or hoje
    run_total_scan(data_input)