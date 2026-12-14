"""
Atividade Prática 03: Simulação de Replicação Dinâmica Iniciada pelo Servidor
Disciplina: Sistemas Distribuídos (2º Semestre 2026) - UEM
Professor: Dr. Alisson Renan Svaigen

Este script simula o comportamento de um servidor primário criando e destruindo
réplicas dinâmicas em servidores secundários com base nos limiares de acesso de usuários.
"""

import random
import sys
import matplotlib.pyplot as plt

def ler_arquivo_entrada(caminho_arquivo):
    """
    Lê e interpreta o arquivo de entrada da simulação.
    
    Formato:
    - Linha 1: n (número de servidores)
    - Próximas n linhas: rótulo rtt_srv_min rtt_srv_max max_users rtt_usr_min rtt_usr_max limiar_pct
    - Próxima linha: t (unidades de tempo da simulação)
    - Próximas n linhas: t valores inteiros com a quantidade de usuários a cada instante de tempo
    """
    with open(caminho_arquivo, 'r', encoding='utf-8') as f:
        linhas = [linha.strip() for linha in f if linha.strip()]
    
    n = int(linhas[0])
    servidores = []
    idx = 1
    
    # Leitura dos dados de cada servidor
    for i in range(n):
        partes = linhas[idx].split()
        rotulo = partes[0]
        rtt_srv_min = float(partes[1])
        rtt_srv_max = float(partes[2])
        max_usuarios = int(partes[3])
        rtt_usr_min = float(partes[4])
        rtt_usr_max = float(partes[5])
        limiar_pct = float(partes[6])
        
        # O limiar de usuários é calculado proporcionalmente ao número máximo de usuários
        limiar_usuarios = (limiar_pct / 100.0) * max_usuarios
        
        servidores.append({
            'rotulo': rotulo,
            'rtt_srv_min': rtt_srv_min,
            'rtt_srv_max': rtt_srv_max,
            'max_usuarios': max_usuarios,
            'rtt_usr_min': rtt_usr_min,
            'rtt_usr_max': rtt_usr_max,
            'limiar_pct': limiar_pct,
            'limiar_usuarios': limiar_usuarios
        })
        idx += 1
    
    t = int(linhas[idx])
    idx += 1
    
    # Leitura das solicitações dos usuários ao longo do tempo para cada servidor
    for i in range(n):
        usuarios_tempo = list(map(int, linhas[idx].split()))
        servidores[i]['usuarios_tempo'] = usuarios_tempo
        idx += 1
        
    return n, servidores, t

def simular_replicacao(servidores, t, seed=42):
    """
    Executa a simulação de replicação dinâmica ao longo de t unidades de tempo.
    Retorna dois dicionários com o histórico da média de RTT e do estado das réplicas.
    """
    random.seed(seed)
    
    rtt_historico = {s['rotulo']: [] for s in servidores}
    replica_historico = {s['rotulo']: [] for s in servidores}
    
    for tempo in range(t):
        for s in servidores:
            rotulo = s['rotulo']
            num_usuarios = s['usuarios_tempo'][tempo]
            
            # Verificação da regra de replicação iniciada pelo servidor:
            # Se a quantidade de usuários for maior ou igual ao limiar, a réplica é criada/mantida
            possui_replica = num_usuarios >= s['limiar_usuarios']
            replica_historico[rotulo].append(possui_replica)
            
            if num_usuarios == 0:
                media_rtt = 0.0
            else:
                soma_rtt = 0.0
                for _ in range(num_usuarios):
                    # RTT entre o usuário e o servidor conectado
                    rtt_usuario_servidor = random.uniform(s['rtt_usr_min'], s['rtt_usr_max'])
                    
                    if possui_replica:
                        # Se existe réplica local, não há necessidade de buscar no servidor primário
                        rtt_total_solicitacao = rtt_usuario_servidor
                    else:
                        # Sem réplica local: delay = (Usuário -> Servidor) + (Servidor -> Primário)
                        rtt_servidor_primario = random.uniform(s['rtt_srv_min'], s['rtt_srv_max'])
                        rtt_total_solicitacao = rtt_usuario_servidor + rtt_servidor_primario
                    
                    soma_rtt += rtt_total_solicitacao
                
                media_rtt = soma_rtt / num_usuarios
            
            rtt_historico[rotulo].append(media_rtt)
            
    return rtt_historico, replica_historico

def gerar_grafico(rtt_historico, replica_historico, t, caminho_saida="grafico_rtt_servidores.png"):
    """
    Gera o gráfico de séries temporais da média de RTT para cada servidor.
    """
    tempos = list(range(t))
    plt.figure(figsize=(11, 6), dpi=150)
    
    cores = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    
    for i, (rotulo, rtts) in enumerate(rtt_historico.items()):
        cor = cores[i % len(cores)]
        plt.plot(tempos, rtts, marker='o', linewidth=2, label=f'Servidor {rotulo}', color=cor)
        
        # Destacar os pontos onde a réplica esteve ativa
        replicas = replica_historico[rotulo]
        passos_replica = [tempo for tempo, rep in enumerate(replicas) if rep]
        rtts_replica = [rtts[tempo] for tempo in passos_replica]
        
        if passos_replica:
            plt.scatter(passos_replica, rtts_replica, color='red', s=65, zorder=5,
                        label=f'Réplica Ativa' if i == 0 else "")

    plt.title('Simulação de Replicação Dinâmica: Média de RTT por Servidor', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Instante de Tempo (t)', fontsize=12)
    plt.ylabel('Média RTT (ms)', fontsize=12)
    plt.xticks(tempos)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(title="Legenda", fontsize=10)
    plt.tight_layout()
    plt.savefig(caminho_saida)
    plt.close()
    print(f"Gráfico gerado e salvo com sucesso em: '{caminho_saida}'")

def main():
    caminho_entrada = sys.argv[1] if len(sys.argv) > 1 else 'input00.txt'
    
    print(f"Lendo arquivo de entrada: {caminho_entrada}")
    n, servidores, t = ler_arquivo_entrada(caminho_entrada)
    
    print(f"\n--- Dados do Sistema ---")
    print(f"Número de Servidores Secundários: {n}")
    print(f"Total de Instantes de Tempo (t): {t}")
    for s in servidores:
        print(f"Servidor '{s['rotulo']}': RTT Primário=[{s['rtt_srv_min']}, {s['rtt_srv_max']}] ms, "
              f"Max Usuários={s['max_usuarios']}, RTT Usuário=[{s['rtt_usr_min']}, {s['rtt_usr_max']}] ms, "
              f"Limiar={s['limiar_pct']}% ({s['limiar_usuarios']} usuários)")
    
    # Executar simulação
    rtt_historico, replica_historico = simular_replicacao(servidores, t)
    
    # Exibir resumo no console
    print("\n--- Resultados da Simulação (Média RTT ms) ---")
    header = f"{'Tempo':<6}" + "".join([f"{'Srv ' + r:<12}" for r in rtt_historico.keys()])
    print(header)
    print("-" * len(header))
    
    for tempo in range(t):
        linha = f"{tempo:<6}"
        for s in servidores:
            r = s['rotulo']
            val = rtt_historico[r][tempo]
            rep = "[R]" if replica_historico[r][tempo] else "   "
            linha += f"{val:6.2f} ms {rep:<3}"
        print(linha)
    
    # Gerar gráfico
    gerar_grafico(rtt_historico, replica_historico, t, "grafico_rtt_servidores.png")

if __name__ == '__main__':
    main()
