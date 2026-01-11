⚽ Football Predictor Pro: O Profeta
Este é um sistema avançado de análise preditiva para futebol que utiliza Distribuição de Poisson e Médias Ponderadas de Recência para calcular as probabilidades de vitória, empate e derrota em jogos de ligas globais.

O diferencial deste projeto é a integração de dados históricos de longo prazo (5 temporadas) com o momento atual das equipes, capturado via API em tempo real.

🧠 Inteligência do Modelo
O "cérebro" do projeto foi calibrado para evitar distorções estatísticas comuns, utilizando:

Hibridismo de Dados (Peso Temporal):

30% de Peso Histórico: Analisa o desempenho do clube nos últimos 5 anos para definir o "nível de base" e tradição.

70% de Peso de Momento: Foca nos últimos 10 jogos para captar mudanças táticas, janelas de transferências e fases atuais.

Cálculo de Força Relativa: O sistema cruza o Ataque do Mandante contra a Defesa do Visitante, normalizado pela média de gols da liga específica.

Ajuste de Vantagem em Casa (Home Advantage): Aplicação de um multiplicador estatístico de 15% para o mandante, refletindo a realidade do futebol europeu e brasileiro.

Normalização de Nomes: Algoritmo inteligente que mapeia nomes de APIs (frequentemente em inglês) para os padrões dos datasets históricos (CSV).

🛠️ Tecnologias Utilizadas
Python 3.x

Pandas: Manipulação de grandes volumes de dados históricos.

SciPy (Poisson): Modelagem estatística de probabilidade.

Requests: Consumo de dados da API-Sports (v3).

Datetime/Glob: Gestão de arquivos e séries temporais.

📂 Estrutura do Projeto
Plaintext

├── dados/               # Datasets CSV com histórico de 5 temporadas
├── main.py              # Orquestrador: Consome API e executa previsões
├── utils.py             # Motor estatístico e cálculos de Poisson
├── normalizer.py        # Dicionário de tradução de nomes de times
├── requirements.txt     # Dependências do projeto
└── README.md            # Documentação

🚀 Como Executar
Clone o repositório:

Bash

git clone https://github.com/seu-usuario/football-predictor-pro.git
Instale as dependências:

Bash

pip install -r requirements.txt
Adicione sua chave da API no config.py.

Execute o preditor:

Bash

python main.py
📈 Exemplo de Output
Plaintext

🏆 LIGA DETECTADA: La Liga
⚽ JOGO: Valencia vs Elche
📊 Forma Valencia: [❌❌✅❌❌]
📊 Forma Elche: [✅✅⚪✅✅]
📊 Probabilidades: Casa 28.5% | Empate 25.0% | Fora 46.5%