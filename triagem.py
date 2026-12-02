# -------------------------------------------------------------
# SISTEMA DE TRIAGEM HOSPITALAR (COM FILA POR PRIORIDADE)
# -------------------------------------------------------------

# Função para validar entradas numéricas (Evita que o programa quebre com letras)
def ler_inteiro(mensagem, min_val=None, max_val=None):
    while True:
        try:
            valor = int(input(mensagem))
            if min_val is not None and valor < min_val:
                print(f"Erro: O valor deve ser no mínimo {min_val}.")
                continue
            if max_val is not None and valor > max_val:
                print(f"Erro: O valor deve ser no máximo {max_val}.")
                continue
            return valor
        except ValueError:
            print("Erro: Por favor, digite apenas um número inteiro válido.")

# Função com parâmetros e retorno para classificar a prioridade
def classificar_prioridade(nivel_dor, febre):
    if nivel_dor >= 8 or febre >= 39.0:
        return "Vermelho - Emergência"
    elif nivel_dor >= 5 or febre >= 37.5:
        return "Amarelo - Urgente"
    else:
        return "Verde - Pouco Urgente"

# Listas principais do sistema
fila_atendimento = []  # Fila ordenada por prioridade
historico_pacientes = []  # Lista de registos gerais

def adicionar_com_prioridade(paciente):
    """
    Adiciona o paciente na posição correta da fila:
    - Vermelho (Emergência): Fica no topo da fila (ou após outros vermelhos).
    - Amarelo (Urgente): Fica após os vermelhos, mas antes dos verdes.
    - Verde (Pouco Urgente): Fica no fim da fila.
    """
    global fila_atendimento

    prioridade = paciente["prioridade"]

    if "Vermelho" in prioridade:
        # Encontra o último índice de um paciente vermelho, ou insere no início (0)
        index = 0
        while index < len(fila_atendimento) and "Vermelho" in fila_atendimento[index]["prioridade"]:
            index += 1
        fila_atendimento.insert(index, paciente)

    elif "Amarelo" in prioridade:
        # Insere após os vermelhos e amarelos existentes
        index = 0
        while index < len(fila_atendimento) and not "Verde" in fila_atendimento[index]["prioridade"]:
            index += 1
        fila_atendimento.insert(index, paciente)

    else:
        # Verde vai direto para o fim da fila
        fila_atendimento.append(paciente)

def registar_paciente():
    print("\n--- NOVO REGISTO DE TRIAGEM ---")
    nome = input("Nome do paciente: ").strip()
    idade = ler_inteiro("Idade: ", 0, 120)

    print("\nNível de Dor (0 a 10):")
    dor = ler_inteiro("Digite o nível de dor: ", 0, 10)

    # Validação para temperatura corporal limite
    while True:
        try:
            febre = float(input("Temperatura corporal (°C) [ex: 37.5]: ").replace(',', '.'))
            if febre < 30.0 or febre > 45.0:
                print("Erro: Digite uma temperatura corporal realista (entre 30.0°C e 45.0°C).")
                continue
            break
        except ValueError:
            print("Erro: Digite um valor numérico válido para a temperatura.")

    prioridade = classificar_prioridade(dor, febre)

    # Criando o registo do paciente (Dicionário)
    paciente = {
        "nome": nome,
        "idade": idade,
        "dor": dor,
        "febre": febre,
        "prioridade": prioridade
    }

    # Adicionar à fila inteligente e ao histórico geral
    adicionar_com_prioridade(paciente)
    historico_pacientes.append(paciente)

    print(f"\n[Sucesso] Paciente {nome} registado com classificação: {prioridade}")

def chamar_proximo():
    if len(fila_atendimento) == 0:
        print("\n[Aviso] A fila de atendimento está vazia!")
    else:
        # Remove o primeiro da fila prioritária
        paciente_chamado = fila_atendimento.pop(0)
        print(f"\n--> A CHAMAR PARA O CONSULTÓRIO: {paciente_chamado['nome']} ({paciente_chamado['prioridade']})")

def mostrar_fila():
    if len(fila_atendimento) == 0:
        print("\n[Aviso] Não há pacientes em espera.")
        return

    print("\n--- FILA DE ESPERA ATUAL (ORDENADA POR GRAVIDADE) ---")
    for i, p in enumerate(fila_atendimento, 1):
        print(f"{i}. Nome: {p['nome']} | Idade: {p['idade']} | Prioridade: {p['prioridade']}")

# Menu Principal com laço e decisões
def main():
    while True:
        print("\n===============================")
        print("    SISTEMA DE TRIAGEM - HOSPITAL")
        print("===============================")
        print("1. Registar e Triar Paciente")
        print("2. Chamar Próximo Paciente (Fila)")
        print("3. Ver Fila de Espera")
        print("4. Sair")

        opcao = ler_inteiro("Escolha uma opção (1-4): ", 1, 4)

        if opcao == 1:
            registar_paciente()
        elif opcao == 2:
            chamar_proximo()
        elif opcao == 3:
            mostrar_fila()
        elif opcao == 4:
            print("\nA encerar o sistema. Até breve!")
            break

# Executar o programa
if __name__ == "__main__":
    main()
