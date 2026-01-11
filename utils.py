import pandas as pd
import glob
import os
from scipy.stats import poisson

def load_league_data(folder_name, league_type):
    path = os.path.join('dados', folder_name, '*.csv')
    files = glob.glob(path)
    
    if not files:
        print(f"⚠️ Atenção: Nenhum CSV encontrado em 'dados/{folder_name}'.")
        return pd.DataFrame() 

    if league_type == 'brasileirao':
        mapping = {'Home': 'home_team', 'Away': 'away_team', 'HG': 'home_goals', 'AG': 'away_goals', 'Date': 'date'}
    else:
        mapping = {'HomeTeam': 'home_team', 'AwayTeam': 'away_team', 'FTHG': 'home_goals', 'FTAG': 'away_goals', 'Date': 'date'}

    all_seasons = []
    for file in files:
        try:
            df = pd.read_csv(file)
            df = df.rename(columns=mapping)
            valid_cols = [c for c in mapping.values() if c in df.columns]
            all_seasons.append(df[valid_cols])
        except Exception as e:
            print(f"❌ Erro ao ler o arquivo {file}: {e}")
    
    if not all_seasons: return pd.DataFrame()

    final_df = pd.concat(all_seasons, ignore_index=True)
    final_df['date'] = pd.to_datetime(final_df['date'], dayfirst=True, errors='coerce')
    return final_df.sort_values('date')

def get_team_stats(team, df_history):
    mask = (df_history['home_team'] == team) | (df_history['away_team'] == team)
    team_matches = df_history[mask]
    
    if team_matches.empty:
        return None, "" # Retorna vazio se não achar o time

    # 1. Gerar Emojis (Últimos 5 jogos)
    last_5 = team_matches.tail(5)
    form_emojis = []
    for _, row in last_5.iterrows():
        is_home = row['home_team'] == team
        goals_for = row['home_goals'] if is_home else row['away_goals']
        goals_ag = row['away_goals'] if is_home else row['home_goals']
        
        if goals_for > goals_ag: form_emojis.append("✅")
        elif goals_for == goals_ag: form_emojis.append("⚪")
        else: form_emojis.append("❌")
    
    form_string = "".join(form_emojis)

    # 2. Cálculos de Médias
    def calc_averages(df):
        s, c = [], []
        for _, r in df.iterrows():
            if r['home_team'] == team:
                s.append(r['home_goals']); c.append(r['away_goals'])
            else:
                s.append(r['away_goals']); c.append(r['home_goals'])
        return (sum(s)/len(s)), (sum(c)/len(c))

    avg_s_long, avg_c_long = calc_averages(team_matches)
    avg_s_recent, avg_c_recent = calc_averages(team_matches.tail(10))

    final_s = (avg_s_recent * 0.7) + (avg_s_long * 0.3)
    final_c = (avg_c_recent * 0.7) + (avg_c_long * 0.3)

    return (final_s, final_c), form_string

def calculate_expectancy(home_team, away_team, df_history):
    if df_history.empty:
        return 1.3, 1.0

    avg_home_g = df_history['home_goals'].mean()
    avg_away_g = df_history['away_goals'].mean()

    # --- CORREÇÃO AQUI: Desempacotando a tupla (stats, emojis) ---
    res_home = get_team_stats(home_team, df_history)
    res_away = get_team_stats(away_team, df_history)

    # Se res_home for (None, ""), pegamos os valores da liga
    if res_home[0] is None:
        home_scored, home_conceded = avg_home_g, avg_away_g
    else:
        home_scored, home_conceded = res_home[0] # Pega a parte numérica

    if res_away[0] is None:
        away_scored, away_conceded = avg_away_g, avg_home_g
    else:
        away_scored, away_conceded = res_away[0] # Pega a parte numérica

    # 3. Lógica de Expectativa (Sua lógica original mantida)
    home_exp = (home_scored / avg_home_g) * (away_conceded / avg_home_g) * avg_home_g
    away_exp = (away_scored / avg_away_g) * (home_conceded / avg_away_g) * avg_away_g

    home_exp *= 1.15 # Vantagem casa
    home_exp = min(home_exp, 2.7)
    away_exp = min(away_exp, 2.1)

    return max(home_exp, 0.1), max(away_exp, 0.1)

def calculate_probabilities(home_exp, away_exp):
    home_win, draw, away_win = 0, 0, 0
    for i in range(12):
        for j in range(12):
            prob = poisson.pmf(i, home_exp) * poisson.pmf(j, away_exp)
            if i > j: home_win += prob
            elif i == j: draw += prob
            else: away_win += prob
    total = home_win + draw + away_win
    return (home_win/total)*100, (draw/total)*100, (away_win/total)*100