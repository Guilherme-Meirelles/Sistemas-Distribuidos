import matplotlib.pyplot as plt
import numpy as np

logs_lc = []
logs_rand = []
logs_rr = []

def captura_valores():
    
    
    with open("log_rand.txt", "r", encoding="utf-8") as arq:

        for linhas in arq:

            linha = linhas.strip()
            vetor_linha = linha.split(";")

            if len(vetor_linha) == 3:
                logs_rand.append((int(vetor_linha[0]), int(vetor_linha[1]), int( vetor_linha[2])))

    with open("log_rr.txt", "r", encoding="utf-8") as arq:
    
            for linhas in arq:
    
                linha = linhas.strip()
                vetor_linha = linha.split(";")
    
                if len(vetor_linha) == 3:
                    logs_rr.append((int(vetor_linha[0]), int( vetor_linha[1]), int(vetor_linha[2])))

    with open("log_lc.txt", "r", encoding="utf-8") as arq:
    
            for linhas in arq:
    
                linha = linhas.strip()
                vetor_linha = linha.split(";")
    
                if len(vetor_linha) == 3:
                    logs_lc.append((int(vetor_linha[0]), int(vetor_linha[1]), int(vetor_linha[2])))
            


def implementar_graficos():


    log_a = []
    log_b = []
    log_c = []

    for log in logs_rand:
         
        log_a.append(log[0])
        log_b.append(log[1])
        log_c.append(log[2])

   #print(log_b)
    plt.figure()
    plt.title("Balanceamento Randômico")
    plt.ylabel("Requisições pendentes")
    plt.xlabel("Requisições totais")

    plt.plot(log_a, color = 'r', label = 'A')
    plt.plot(log_b, color = 'g', label = 'B')
    plt.plot(log_c, color = 'b', label = 'C')
    plt.legend()
    plt.grid()
    #plt.savefig('entrada01_rand.png')
    plt.savefig('entrada02_rand.png')
    plt.show()

    #print(log_a)
    log_a = []
    log_b = []
    log_c = []  

    for log in logs_rr:
             
        log_a.append(log[0])
        log_b.append(log[1])
        log_c.append(log[2])

    #print(log_c)
    plt.figure()
    plt.title("Balanceamento Round-Robin")
    plt.ylabel("Requisições pendentes")
    plt.xlabel("Requisições totais")

    plt.plot(log_a, color = 'r', label = 'A')
    plt.plot(log_b, color = 'g', label = 'B')
    plt.plot(log_c, color = 'b', label = 'C')
    plt.legend()
    plt.grid()
    #plt.savefig('entrada01_rr.png')
    plt.savefig('entrada02_rr.png')
    plt.show()

    log_a = []
    log_b = []
    log_c = []  
        
    for log in logs_lc:
                
        log_a.append(log[0])
        log_b.append(log[1])
        log_c.append(log[2])

    plt.figure()
    plt.title("Balanceamento Least Connections")
    plt.ylabel("Requisições pendentes")
    plt.xlabel("Requisições totais")

    plt.plot(log_a, color = 'r', label = 'A')
    plt.plot(log_b, color = 'g', label = 'B')
    plt.plot(log_c, color = 'b', label = 'C')
    plt.legend()
    #plt.savefig('entrada01_lc.png')
    plt.savefig('entrada02_lc.png')
    plt.grid()
    plt.show()


captura_valores()
#print(logs_rand)
implementar_graficos()