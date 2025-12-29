status_possiveis = ["resolvido", "pendente", "cancelado"]

atendimentos_resolvidos = 0
atendimentos_pendentes = 0
atendimentos_cancelados = 0
total_atendimentos = 0


#entrada usuário - quantidade de atendimentos diário
quantidade_atendimentos_dia = input("Quantos atendimentos foram feitos no dia: ")

#removendo espaços, formatando entrada e armazenando
quantidade_atendimentos_dia = int(quantidade_atendimentos_dia.strip())
total_atendimentos = quantidade_atendimentos_dia

status_valido = 0
for atendimento in range(quantidade_atendimentos_dia):

    #entrada usuário - status do atendimento
    status_atendimento = input("Informe o status do atendimento: ")

    #removendo espaços e formatando entrada status
    status_atendimento = status_atendimento.strip().lower()

    #verificação se status é válido
    if status_atendimento not in status_possiveis:
        print("inválido")
        continue
    else:
        status_valido += 1

        if status_atendimento == "resolvido":
            atendimentos_resolvidos += 1
        elif status_atendimento == "pendente":
            atendimentos_pendentes += 1
        else:
            atendimentos_cancelados += 1


#cálculo desempenho atendimento
calculo_desempenho = (atendimentos_resolvidos / status_valido) * 100

#condições para definir desempenho
if calculo_desempenho > 70:
    desempenho = "bom"
elif calculo_desempenho > 40 and calculo_desempenho <= 70:
    desempenho = "regular"
else:
    desempenho = "ruim"


mensagem_saida = f""" 
Resumo do dia:
Total atendimentos válidos: {status_valido}
Atendimentos resolvidos: {atendimentos_resolvidos}
Atendimentos pendentes: {atendimentos_pendentes}
Atendimentos cancelados: {atendimentos_cancelados}
Percentual de resolvido: {calculo_desempenho:.2f}%
Desempenho do dia: {desempenho.upper()}
"""

print(mensagem_saida)
            
        

