import random
import datetime

def menu():
    nome_arq = 'logs.txt'
    while True:
        print('Monitor LogPy')
        print('1 - Gerar Log')
        print('2 - Analisar Log')
        print('3 - Gerar e Analisar Log')
        print('4 - Sair')
        
        if opcao == '1':
            try:
                
                qtd = int(input('Quantos logs deseja gerar? '))
                gerarAquivo(nome_arq, qtd)
                
            except :
                print('qtd errada')
        elif opcao == '2':
            analisarlog(nome_arq)
        elif opcao == '3':
            try:
                qtd = int(input('Quantos logs deseja gerar? '))
                gerarAquivo(nome_arq, qtd)
                analisarlog(nome_arq)
            except :
                print('qtd errada')
                
        elif opcao == '4':
            print('Sair')
            break
        else:
            print('Opção inválida. Tente novamente.')
            
            
def gerarAquivo(nome_arq, qtd):
     with open(nome_arq, 'w', encoding='utf-8') as nome_arq:
         for i in range(qtd):
            nome_arq.write(montarLog(i) + '\n')
            print('Log gerado com sucesso!')
            
            
def montarLog(i):
    data =  gerarData(i) 
    ip   = gerarIP(i)                  
    recurso = gerarRecurso(i)
    metodo = gerarMetodo(i)
    status = gerarStatus(i)
    tempo = gerarTempo(i)
    agente = gerarAgente(i)
    return f'{data} - {ip} - {recurso} - {metodo} - {status} - {tempo}ms - 500mb - HTTP/1.1 - {agente} - /home'

def gerarData(i):
    base = datetime.datetime(2026, 3, 30, 22, 8, 0)
    data = datetime.timedelta(seconds=i * random.randint(5 , 20))
    return (base + data).strftime('%Y-%m-%d %H:%M:%S')

def gerarIP(i):
    r = random.randint(1, 6)
    
    if i >= 20 and i < 30:
        r = '200.0.111.359'
        
        if r == 1:
            return '192.168.1.1'
        if r == 2:
            return '10.0.0.1'
        if r == 3:
            return '172.16.0.1'
        if r == 4:
            return '192.168.0.1'
        if r == 5:
            return '192.168.1.2'
        else:
            return '192.168.1.3'
        