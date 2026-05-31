
# Trabralho-Alvaro-GS#  Sistema de Monitoramento — Missão Espacial Órion
### Global Solution 2026 — Energias Renováveis e Sustentáveis  
**FIAP — Ciência da Computação — Turma 1CCPI**



 Integrantes

| Nome | RM |
|---|---|
| Carlos Eduardo Tavares | 572949 |
| Rafael Gandolfi Gonçalves | 569036 |
| Guilherme Miranda Comitante | 573107 |



Descrição do Projeto

Sistema inteligente de monitoramento desenvolvido em **Python** para controle operacional de uma missão espacial experimental. A solução simula, interpreta e exibe dados dos módulos da cápsula Órion em tempo real no terminal, aplicando conceitos de **energia, potência, energias renováveis e sustentabilidade**.



Funcionalidades

**Monitoramento em tempo real** de 8 sensores distribuídos em 3 módulos
**Cálculo de potência e eficiência energética** (P = V × I)
**Geração automática de alertas** com 3 níveis: NOMINAL, ATENÇÃO, CRÍTICO
**Tomada de decisão automatizada** com respostas específicas por sensor
**Histórico visual** das últimas 5 leituras no terminal
**Log persistente** salvo em `log_missao_orion.txt`
**Cálculo de CO₂ evitado** pela geração solar



Módulos Monitorados

Módulo Ambiental
| Sensor | Faixa Nominal | Unidade |
|---|---|---|
| Temperatura | -20 a 45 | °C |
| Pressão da Cabine | 95 a 105 | kPa |

Módulo de Energia Renovável
| Sensor | Faixa Nominal | Unidade |
|---|---|---|
| Energia Solar | 50 a 200 | W |
| Tensão da Bateria | 22 a 30 | V |
| Corrente Elétrica | 0 a 15 | A |
| Eficiência do Painel | 70 a 100 | % |

Módulo Operacional
| Sensor | Faixa Nominal | Unidade |
| Comunicação | 60 a 100 | % |
| Nível de Combustível | 10 a 100 | % |



Lógica de Decisão Automatizada

O sistema classifica cada leitura e gera uma resposta automática:

| Status | Condição | Ação |
|---|---|---|
| 🟢 NOMINAL | Dentro dos limites | Missão prossegue normalmente |
| 🟡 ATENÇÃO | Próximo ao limite | Alerta preventivo emitido |
| 🔴 CRÍTICO | Fora dos limites | Protocolo de emergência ativado |


Como Executar

### Pré-requisitos
- Python 3.8 ou superior
- Terminal com suporte a cores ANSI (Linux, macOS ou Windows Terminal)

### Executar
```bash
python orion_monitor.py
```

### Menu de Opções
```
[1] Monitoramento automático — dados nominais
[2] Monitoramento com cenário crítico simulado
[3] Sair
```

O sistema atualiza automaticamente a cada **3 segundos** e pode ser encerrado com `CTRL+C`.



Estrutura do Repositório

```
orion-monitoramento/
│
├── orion_monitor.py        # Sistema principal de monitoramento
├── log_missao_orion.txt    # Log gerado automaticamente durante execução
└── README.md               # Este arquivo
```



 Sustentabilidade e Energias Renováveis

O projeto aplica diretamente os conceitos da disciplina:

- **Energia Solar**: monitoramento da captação fotovoltaica dos painéis da cápsula
- **Eficiência Energética**: cálculo em tempo real da eficiência do sistema solar
- **Potência (P = V × I)**: análise da potência gerada pela bateria
- **CO₂ evitado**: estimativa da emissão evitada pela geração renovável
- **Tomada de decisão**: resposta automatizada para otimização do consumo energético





---

## 📄 Licença

Projeto acadêmico desenvolvido para fins educacionais — FIAP 2026.
