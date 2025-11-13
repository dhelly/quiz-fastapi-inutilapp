import json

# 1. Dados JSON da aplicação de quiz (simulando a leitura de um arquivo)
QUIZ_DATA_JSON = """
[
  {
    "id": 15,
    "pergunta": "A inconstitucionalidade por omissão ocorre quando o legislador permanece inerte diante de uma norma constitucional de eficácia limitada, obstando o exercício de um direito previsto na Constituição.",
    "resposta_correta": "Certo",
    "opcoes_disponiveis": ["Certo", "Errado"],
    "explicacao_feedback": "A inconstitucionalidade por omissão caracteriza-se pela falta de regulamentação de um dispositivo constitucional que depende de lei (norma de eficácia limitada), impedindo a fruição de um direito.",
    "topico": "Direito Constitucional",
    "nivel": "Intermediário"
  },
  {
    "id": 16,
    "pergunta": "O princípio da reserva do possível é ilimitado e pode ser invocado para justificar a inação do Estado em prover direitos sociais essenciais.",
    "resposta_correta": "Errado",
    "opcoes_disponiveis": ["Certo", "Errado"],
    "explicacao_feedback": "O princípio da reserva do possível não é absoluto. Sua invocação deve ser devidamente justificada e não pode levar à inércia total do Estado, especialmente no que tange aos direitos fundamentais e ao mínimo existencial.",
    "topico": "Direito Constitucional",
    "nivel": "Avançado"
  },
  {
    "id": 17,
    "pergunta": "O Habeas Corpus é o remédio constitucional cabível para proteger direito líquido e certo não amparado por Habeas Data ou Habeas Corpus.",
    "resposta_correta": "Errado",
    "opcoes_disponiveis": ["Certo", "Errado"],
    "explicacao_feedback": "A descrição corresponde ao **Mandado de Segurança**. O Habeas Corpus protege a liberdade de locomoção.",
    "topico": "Direito Processual Constitucional",
    "nivel": "Básico"
  }
]
"""

def carregar_quiz(json_string):
    """Carrega o JSON para um objeto Python (lista de dicionários)."""
    try:
        return json.loads(json_string)
    except json.JSONDecodeError as e:
        print(f"Erro ao carregar JSON: {e}")
        return []

def executar_quiz(quiz_perguntas):
    """Executa o quiz interativo no console."""
    total_perguntas = len(quiz_perguntas)
    acertos = 0

    print("==========================================")
    print("      Início do Quiz de Direito")
    print("==========================================")

    for i, questao in enumerate(quiz_perguntas):
        numero = i + 1
        print(f"\n--- Questão {numero}/{total_perguntas} ({questao['topico']} - {questao['nivel']}) ---")
        
        # 1. Apresenta a Pergunta
        print(f"\n{questao['pergunta']}")
        
        # 2. Solicita a Resposta
        opcoes = "/".join(questao['opcoes_disponiveis'])
        resposta_usuario = input(f"Sua resposta ({opcoes}): ").strip().capitalize()

        # 3. Verifica a Resposta
        resposta_correta_formatada = questao['resposta_correta'].capitalize()
        
        if resposta_usuario == resposta_correta_formatada:
            print("\n✅ Certo! Isso mesmo.")
            acertos += 1
        else:
            print(f"\n❌ Errado. A resposta correta é: **{resposta_correta_formatada}**.")
        
        # 4. Exibe o Feedback/Explicação
        print(f"\n📚 Explicação:\n{questao['explicacao_feedback']}")
        
        # 5. Pausa para o próximo
        if numero < total_perguntas:
            input("\nPressione ENTER para a próxima questão...")

    print("\n==========================================")
    print(f"Quiz Finalizado! Você acertou {acertos} de {total_perguntas} questões.")
    print("==========================================")


# Bloco principal de execução
if __name__ == "__main__":
    perguntas = carregar_quiz(QUIZ_DATA_JSON)
    if perguntas:
        executar_quiz(perguntas)