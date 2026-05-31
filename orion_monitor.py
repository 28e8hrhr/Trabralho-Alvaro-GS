"""
╔══════════════════════════════════════════════════════════════════╗
║        SISTEMA DE MONITORAMENTO — MISSÃO ESPACIAL ÓRION          ║
║        Global Solution 2026 — Energias Renováveis e Sustentáveis ║
║        Ciência da Computação — Turma 1CCPI — FIAP                ║
╚══════════════════════════════════════════════════════════════════╝

Integrantes:
  • Carlos Eduardo Tavares       RM 572949
  • Rafael Gandolfi Gonçalves    RM 569036
  • Guilherme Miranda Comitante  RM 573107
"""

import random
import time
import datetime
import os
import sys

# ── Cores ANSI para o terminal ────────────────────────────────
class Cor:
    RESET   = "\033[0m"
    NEGRITO = "\033[1m"
    AZUL    = "\033[94m"
    CIANO   = "\033[96m"
    VERDE   = "\033[92m"
    AMARELO = "\033[93m"
    VERMELHO= "\033[91m"
    BRANCO  = "\033[97m"
    CINZA   = "\033[90m"
    BG_AZUL = "\033[44m"
    BG_VERM = "\033[41m"
    BG_VERD = "\033[42m"

# ── Limites operacionais dos módulos ─────────────────────────
LIMITES = {
    "temperatura":        {"min": -20.0, "max": 45.0,  "unidade": "°C"},
    "energia_solar":      {"min":  50.0, "max": 200.0, "unidade": "W"},
    "tensao_bateria":     {"min":  22.0, "max": 30.0,  "unidade": "V"},
    "corrente":           {"min":   0.0, "max":  15.0, "unidade": "A"},
    "eficiencia_painel":  {"min":  70.0, "max": 100.0, "unidade": "%"},
    "comunicacao":        {"min":  60.0, "max": 100.0, "unidade": "%"},
    "pressao_cabine":     {"min":  95.0, "max": 105.0, "unidade": "kPa"},
    "nivel_combustivel":  {"min":  10.0, "max": 100.0, "unidade": "%"},
}

# ── Histórico de leituras ─────────────────────────────────────
historico = []
alertas_log = []
ciclo = 0

# ═══════════════════════════════════════════════════════════════
#  SIMULAÇÃO DE SENSORES
# ═══════════════════════════════════════════════════════════════
def simular_dados(modo_critico=False):
    """Gera leituras simuladas dos sensores da missão."""
    if modo_critico:
        return {
            "temperatura":       round(random.uniform(48.0, 62.0), 2),
            "energia_solar":     round(random.uniform(20.0, 45.0), 2),
            "tensao_bateria":    round(random.uniform(18.0, 21.5), 2),
            "corrente":          round(random.uniform(16.0, 22.0), 2),
            "eficiencia_painel": round(random.uniform(40.0, 65.0), 2),
            "comunicacao":       round(random.uniform(20.0, 55.0), 2),
            "pressao_cabine":    round(random.uniform(80.0, 93.0), 2),
            "nivel_combustivel": round(random.uniform(5.0,  9.0),  2),
        }
    return {
        "temperatura":       round(random.uniform(-5.0,  42.0),  2),
        "energia_solar":     round(random.uniform(55.0,  195.0), 2),
        "tensao_bateria":    round(random.uniform(23.0,  29.5),  2),
        "corrente":          round(random.uniform(1.0,   14.0),  2),
        "eficiencia_painel": round(random.uniform(72.0,  99.0),  2),
        "comunicacao":       round(random.uniform(65.0,  100.0), 2),
        "pressao_cabine":    round(random.uniform(96.0,  104.0), 2),
        "nivel_combustivel": round(random.uniform(12.0,  98.0),  2),
    }

# ═══════════════════════════════════════════════════════════════
#  ANÁLISE E ALERTAS
# ═══════════════════════════════════════════════════════════════
def analisar_dados(dados):
    """Verifica cada leitura contra os limites e classifica o status."""
    resultado = {}
    for sensor, valor in dados.items():
        lim = LIMITES[sensor]
        if valor < lim["min"] or valor > lim["max"]:
            status = "CRITICO"
        elif valor < lim["min"] * 1.1 or valor > lim["max"] * 0.95:
            status = "ATENCAO"
        else:
            status = "NOMINAL"
        resultado[sensor] = {"valor": valor, "status": status, "unidade": lim["unidade"]}
    return resultado

def calcular_potencia(dados):
    """Calcula potência gerada (P = V × I) e eficiência energética."""
    potencia = round(dados["tensao_bateria"] * dados["corrente"], 2)
    energia_total = round(dados["energia_solar"] + potencia, 2)
    eficiencia_sistema = round((dados["energia_solar"] / 200.0) * 100, 1)
    return potencia, energia_total, eficiencia_sistema

def gerar_decisao(analise):
    """IA básica: gera resposta automatizada conforme condições críticas."""
    criticos = [s for s, v in analise.items() if v["status"] == "CRITICO"]
    atencao  = [s for s, v in analise.items() if v["status"] == "ATENCAO"]
    decisoes = []

    mapa = {
        "temperatura":       "→ Ativar sistema de resfriamento do módulo térmico.",
        "energia_solar":     "→ Reorientar painéis solares para captação ótima.",
        "tensao_bateria":    "→ Ativar modo de economia de energia. Reduzir carga.",
        "corrente":          "→ Desligar sistemas não essenciais imediatamente.",
        "eficiencia_painel": "→ Verificar obstrução ou dano nos painéis fotovoltaicos.",
        "comunicacao":       "→ Redirecionar sinal pela antena de backup.",
        "pressao_cabine":    "→ Verificar vedação. Ativar protocolo de emergência de pressão.",
        "nivel_combustivel": "→ Reduzir manobras. Planejar retorno ou reabastecimento.",
    }

    for sensor in criticos:
        if sensor in mapa:
            decisoes.append((sensor, "CRITICO", mapa[sensor]))
    for sensor in atencao:
        if sensor in mapa:
            decisoes.append((sensor, "ATENCAO", mapa[sensor]))

    if not decisoes:
        decisoes.append(("sistema", "NOMINAL", "→ Todos os sistemas operando dentro dos parâmetros. Missão prossegue."))

    return decisoes

# ═══════════════════════════════════════════════════════════════
#  VISUALIZAÇÃO NO TERMINAL
# ═══════════════════════════════════════════════════════════════
def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

def barra_progresso(valor, minimo, maximo, largura=20):
    """Gera uma barra visual de progresso."""
    pct = max(0.0, min(1.0, (valor - minimo) / (maximo - minimo)))
    preenchido = int(pct * largura)
    barra = "█" * preenchido + "░" * (largura - preenchido)
    return barra, round(pct * 100, 1)

def cor_status(status):
    if status == "CRITICO": return Cor.VERMELHO + Cor.NEGRITO
    if status == "ATENCAO": return Cor.AMARELO  + Cor.NEGRITO
    return Cor.VERDE

def exibir_cabecalho(ciclo_num, timestamp):
    print(f"{Cor.AZUL}{Cor.NEGRITO}")
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║      🚀  SISTEMA DE MONITORAMENTO — MISSÃO ESPACIAL ÓRION        ║")
    print("║         Energias Renováveis e Sustentáveis — FIAP 1CCPI          ║")
    print("╚══════════════════════════════════════════════════════════════════╝")
    print(f"{Cor.RESET}")
    print(f"  {Cor.CINZA}Ciclo:{Cor.RESET} {Cor.BRANCO}#{ciclo_num:04d}{Cor.RESET}   "
          f"{Cor.CINZA}Timestamp:{Cor.RESET} {Cor.BRANCO}{timestamp}{Cor.RESET}")
    print(f"  {Cor.CINZA}{'─'*62}{Cor.RESET}\n")

def exibir_modulo(titulo, sensores_analise, dados_brutos):
    print(f"  {Cor.CIANO}{Cor.NEGRITO}▶ {titulo}{Cor.RESET}")
    print(f"  {'─'*62}")

    for sensor, info in sensores_analise.items():
        lim   = LIMITES[sensor]
        barra, pct = barra_progresso(info["valor"], lim["min"], lim["max"])
        cst   = cor_status(info["status"])
        nome  = sensor.replace("_", " ").upper().ljust(22)
        valor = f"{info['valor']:>8.2f} {info['unidade']}"
        st    = f"[{info['status']:^7}]"

        print(f"  {Cor.BRANCO}{nome}{Cor.RESET} {valor}  "
              f"{Cor.CINZA}{barra}{Cor.RESET} {pct:>5.1f}%  "
              f"{cst}{st}{Cor.RESET}")
    print()

def exibir_energia(dados, potencia, energia_total, eficiencia):
    print(f"  {Cor.CIANO}{Cor.NEGRITO}▶ ANÁLISE ENERGÉTICA{Cor.RESET}")
    print(f"  {'─'*62}")
    print(f"  {'Potência gerada (P=V×I):':<30} {Cor.AMARELO}{potencia:>8.2f} W{Cor.RESET}")
    print(f"  {'Energia solar captada:':<30} {Cor.AMARELO}{dados['energia_solar']:>8.2f} W{Cor.RESET}")
    print(f"  {'Energia total disponível:':<30} {Cor.AMARELO}{energia_total:>8.2f} W{Cor.RESET}")
    print(f"  {'Eficiência do sistema solar:':<30} {Cor.AMARELO}{eficiencia:>8.1f} %{Cor.RESET}")
    co2 = round(energia_total * 0.000233, 4)
    print(f"  {'Emissão CO2 equivalente evitada:':<30} {Cor.VERDE}{co2:>8.4f} kg/h{Cor.RESET}")
    print()

def exibir_decisoes(decisoes):
    print(f"  {Cor.CIANO}{Cor.NEGRITO}▶ SISTEMA DE DECISÃO AUTOMATIZADA{Cor.RESET}")
    print(f"  {'─'*62}")
    for sensor, nivel, acao in decisoes:
        icone = "🔴" if nivel == "CRITICO" else ("🟡" if nivel == "ATENCAO" else "🟢")
        cst   = cor_status(nivel)
        print(f"  {icone} {cst}{sensor.replace('_',' ').upper()}{Cor.RESET}")
        print(f"     {Cor.BRANCO}{acao}{Cor.RESET}")
    print()

def exibir_historico():
    if len(historico) < 2:
        return
    print(f"  {Cor.CIANO}{Cor.NEGRITO}▶ HISTÓRICO (últimas 5 leituras — temperatura e energia){Cor.RESET}")
    print(f"  {'─'*62}")
    ultimos = historico[-5:]
    print(f"  {'Ciclo':<7} {'Temperatura':>13} {'Energia Solar':>15} {'Status':>10}")
    print(f"  {'─'*50}")
    for h in ultimos:
        c   = h["ciclo"]
        t   = h["temperatura"]
        e   = h["energia_solar"]
        st  = h["status_geral"]
        cst = cor_status(st)
        print(f"  {c:<7} {t:>10.2f} °C   {e:>10.2f} W   {cst}[{st:^7}]{Cor.RESET}")
    print()

def exibir_rodape():
    print(f"  {Cor.CINZA}{'─'*62}")
    print(f"  Integrantes: Carlos E. Tavares (572949) | Rafael G. Gonçalves (569036) | Guilherme M. Comitante (573107)")
    print(f"  Pressione  [CTRL+C]  para encerrar o monitoramento.{Cor.RESET}\n")

# ═══════════════════════════════════════════════════════════════
#  SALVAR LOG EM ARQUIVO
# ═══════════════════════════════════════════════════════════════
def salvar_log(ciclo_num, timestamp, analise, decisoes, potencia, energia_total, eficiencia):
    with open("log_missao_orion.txt", "a", encoding="utf-8") as f:
        f.write(f"\n{'='*60}\n")
        f.write(f"CICLO #{ciclo_num:04d} — {timestamp}\n")
        f.write(f"{'='*60}\n")
        for sensor, info in analise.items():
            f.write(f"  {sensor:<25}: {info['valor']:>8.2f} {info['unidade']} [{info['status']}]\n")
        f.write(f"\n  Potência gerada : {potencia:.2f} W\n")
        f.write(f"  Energia total   : {energia_total:.2f} W\n")
        f.write(f"  Eficiência solar: {eficiencia:.1f}%\n")
        f.write(f"\n  DECISÕES:\n")
        for sensor, nivel, acao in decisoes:
            f.write(f"  [{nivel}] {sensor}: {acao}\n")

# ═══════════════════════════════════════════════════════════════
#  MENU INICIAL
# ═══════════════════════════════════════════════════════════════
def menu_inicial():
    limpar()
    print(f"{Cor.AZUL}{Cor.NEGRITO}")
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║      🚀  MISSÃO ESPACIAL ÓRION — SISTEMA IoT DE MONITORAMENTO    ║")
    print("║         Global Solution 2026 — FIAP — Turma 1CCPI               ║")
    print("╠══════════════════════════════════════════════════════════════════╣")
    print("║                                                                  ║")
    print("║   Integrantes:                                                   ║")
    print("║   • Carlos Eduardo Tavares       RM 572949                       ║")
    print("║   • Rafael Gandolfi Gonçalves    RM 569036                       ║")
    print("║   • Guilherme Miranda Comitante  RM 573107                       ║")
    print("║                                                                  ║")
    print("╠══════════════════════════════════════════════════════════════════╣")
    print(f"║{Cor.RESET}                                                                  {Cor.AZUL}{Cor.NEGRITO}║")
    print(f"║{Cor.RESET}   {Cor.BRANCO}[1]{Cor.RESET} Iniciar monitoramento automático (dados nominais)           {Cor.AZUL}{Cor.NEGRITO}║")
    print(f"║{Cor.RESET}   {Cor.BRANCO}[2]{Cor.RESET} Iniciar monitoramento com cenário crítico simulado          {Cor.AZUL}{Cor.NEGRITO}║")
    print(f"║{Cor.RESET}   {Cor.BRANCO}[3]{Cor.RESET} Sair                                                        {Cor.AZUL}{Cor.NEGRITO}║")
    print("║                                                                  ║")
    print(f"╚══════════════════════════════════════════════════════════════════╝{Cor.RESET}\n")

    while True:
        opcao = input(f"  {Cor.CIANO}Escolha uma opção:{Cor.RESET} ").strip()
        if opcao in ("1", "2", "3"):
            return opcao
        print(f"  {Cor.VERMELHO}Opção inválida. Digite 1, 2 ou 3.{Cor.RESET}")

# ═══════════════════════════════════════════════════════════════
#  LOOP PRINCIPAL DE MONITORAMENTO
# ═══════════════════════════════════════════════════════════════
def monitorar(modo_critico=False):
    global ciclo

    print(f"\n  {Cor.VERDE}Sistema inicializado. Monitoramento iniciando em 2 segundos...{Cor.RESET}")
    time.sleep(2)

    try:
        while True:
            ciclo += 1
            timestamp = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")

            # Dados simulados
            dados = simular_dados(modo_critico)
            analise = analisar_dados(dados)
            potencia, energia_total, eficiencia = calcular_potencia(dados)
            decisoes = gerar_decisao(analise)

            # Status geral
            status_geral = "NOMINAL"
            if any(v["status"] == "CRITICO" for v in analise.values()):
                status_geral = "CRITICO"
            elif any(v["status"] == "ATENCAO" for v in analise.values()):
                status_geral = "ATENCAO"

            # Registra histórico
            historico.append({
                "ciclo": ciclo,
                "temperatura": dados["temperatura"],
                "energia_solar": dados["energia_solar"],
                "status_geral": status_geral,
                "timestamp": timestamp,
            })

            # Salva log
            salvar_log(ciclo, timestamp, analise, decisoes, potencia, energia_total, eficiencia)

            # Separa sensores por módulo para exibição
            modulo_ambiental = {k: analise[k] for k in ["temperatura", "pressao_cabine"]}
            modulo_energia   = {k: analise[k] for k in ["energia_solar", "tensao_bateria",
                                                          "corrente", "eficiencia_painel"]}
            modulo_operacao  = {k: analise[k] for k in ["comunicacao", "nivel_combustivel"]}

            # Exibe dashboard
            limpar()
            exibir_cabecalho(ciclo, timestamp)
            exibir_modulo("MÓDULO AMBIENTAL", modulo_ambiental, dados)
            exibir_modulo("MÓDULO DE ENERGIA RENOVÁVEL", modulo_energia, dados)
            exibir_modulo("MÓDULO OPERACIONAL", modulo_operacao, dados)
            exibir_energia(dados, potencia, energia_total, eficiencia)
            exibir_decisoes(decisoes)
            exibir_historico()
            exibir_rodape()

            # Aguarda próximo ciclo
            time.sleep(3)

    except KeyboardInterrupt:
        print(f"\n\n  {Cor.AMARELO}Monitoramento encerrado pelo operador.{Cor.RESET}")
        print(f"  {Cor.VERDE}Log salvo em: {Cor.BRANCO}log_missao_orion.txt{Cor.RESET}")
        print(f"  {Cor.CINZA}Total de ciclos registrados: {ciclo}{Cor.RESET}\n")
        sys.exit(0)

# ═══════════════════════════════════════════════════════════════
#  ENTRADA
# ═══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    opcao = menu_inicial()
    if opcao == "1":
        monitorar(modo_critico=False)
    elif opcao == "2":
        monitorar(modo_critico=True)
    else:
        print(f"\n  {Cor.CINZA}Encerrando sistema. Até a próxima missão.{Cor.RESET}\n")
        sys.exit(0)
