from fastapi import FastAPI, Request, Form, HTTPException, UploadFile, File
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse, JSONResponse
import json
import os
from typing import List, Dict, Optional

# --- 1. SETUP INICIAL ---

app = FastAPI(title="Quiz Interativo FastAPI")

# Configura o diretório 'templates' para o Jinja2
templates = Jinja2Templates(directory="templates")

# Configura o diretório 'static' (opcional, para CSS/JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# --- 2. MODELO DE DADOS E CARREGAMENTO DO QUIZ ---

QUIZ_DATA_FILE = "quiz_data.json"

# Definição do JSON em linha (FALLBACK, caso o arquivo não exista)
FALLBACK_QUIZ_JSON = """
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

# Inicializa as variáveis globais
quiz_perguntas: List[Dict] = []
quiz_dict: Dict[int, Dict] = {}
quiz_index_map: Dict[int, int] = {}

def load_and_initialize_quiz_data() -> bool:
    """Tenta carregar os dados do quiz do arquivo, usando o JSON embutido como fallback."""
    global quiz_perguntas, quiz_dict, quiz_index_map
    data_source = FALLBACK_QUIZ_JSON
    
    if os.path.exists(QUIZ_DATA_FILE):
        try:
            with open(QUIZ_DATA_FILE, 'r', encoding='utf-8') as f:
                file_content = f.read()
                if file_content.strip(): # Verifica se o arquivo não está vazio
                    data_source = file_content
                    print(f"✅ Dados do Quiz carregados do arquivo: {QUIZ_DATA_FILE}")
                else:
                    print(f"⚠️ Arquivo {QUIZ_DATA_FILE} está vazio. Usando dados de fallback.")
        except Exception as e:
            print(f"❌ ERRO ao ler {QUIZ_DATA_FILE}. Usando dados de fallback. Erro: {e}")
    else:
        print(f"📁 Arquivo {QUIZ_DATA_FILE} não encontrado. Usando dados embutidos como fallback.")
        
    try:
        quiz_perguntas = json.loads(data_source)
        # Se a lista estiver vazia (mesmo após o load), garante o fallback
        if not quiz_perguntas:
             quiz_perguntas = json.loads(FALLBACK_QUIZ_JSON)
             print("🔄 Usando Fallback completo pois a fonte de dados resultou em lista vazia.")

        # Ordena as questões por ID para garantir sequência correta
        quiz_perguntas.sort(key=lambda x: x['id'])
        
        # Mapeamento e índices
        quiz_dict = {q['id']: q for q in quiz_perguntas}
        quiz_index_map = {q['id']: i + 1 for i, q in enumerate(quiz_perguntas)}
        print(f"🎯 Quiz inicializado com {len(quiz_perguntas)} questões.")
        return True
    except json.JSONDecodeError as e:
        print(f"❌ Erro: Falha ao decodificar o JSON. Verifique a sintaxe do arquivo. Erro: {e}")
        return False

def get_next_question_id(current_id: int) -> Optional[int]:
    """Encontra o ID da próxima questão baseado na ordem do array"""
    current_index = None
    for i, questao in enumerate(quiz_perguntas):
        if questao['id'] == current_id:
            current_index = i
            break
    
    if current_index is not None and current_index + 1 < len(quiz_perguntas):
        return quiz_perguntas[current_index + 1]['id']
    return None

# Carrega os dados na inicialização
load_and_initialize_quiz_data()

# --- 3. ROTAS DO FASTAPI ---

@app.get("/reload-data", name="reload_data")
async def reload_data():
    """
    Rota para recarregar os dados do quiz do arquivo 'quiz_data.json'.
    Usada pelo botão "Recarregar Arquivo".
    """
    success = load_and_initialize_quiz_data()
    if success:
        # Redireciona para a página inicial
        return RedirectResponse(url=app.url_path_for("quiz_home"), status_code=302)
    else:
        raise HTTPException(status_code=500, detail="Erro ao carregar dados do quiz")

@app.get("/api/questoes", name="get_questoes")
async def get_questoes():
    """API endpoint para obter todas as questões (útil para debug)"""
    return JSONResponse(content={
        "total_questoes": len(quiz_perguntas),
        "questoes": quiz_perguntas
    })

@app.get("/", name="quiz_home")
async def quiz_home(request: Request):
    """
    Rota inicial que exibe a primeira pergunta do quiz.
    """
    if not quiz_perguntas:
        return templates.TemplateResponse(
            "erro.html", 
            {"request": request, "mensagem": "Nenhuma questão encontrada. Verifique o arquivo de dados."}, 
            status_code=500
        )
    
    primeira_questao = quiz_perguntas[0]
    numero_sequencial = 1
    proxima_id = get_next_question_id(primeira_questao['id'])

    return templates.TemplateResponse(
        "quiz.html", 
        {
            "request": request, 
            "questao": primeira_questao, 
            "feedback": None, 
            "acertos_total": 0, 
            "total_perguntas": len(quiz_perguntas),
            "numero_questao": numero_sequencial,
            "proxima_id": proxima_id
        }
    )

@app.post("/responder/{questao_id}", name="responder")
async def responder_questao(
    request: Request,
    questao_id: int,
    resposta: str = Form(...),
    acertos_anteriores: int = Form(0),
):
    """
    Rota que processa a resposta do usuário e prepara a próxima pergunta.
    """
    questao_atual = quiz_dict.get(questao_id)
    
    if not questao_atual:
        return templates.TemplateResponse(
            "erro.html", 
            {"request": request, "mensagem": f"Questão {questao_id} não encontrada. Recarregue os dados."}, 
            status_code=404
        )

    # 1. Lógica de Verificação e Feedback
    acertou = (resposta.strip().capitalize() == questao_atual['resposta_correta'].strip().capitalize())
    
    if acertou:
        acertos_anteriores += 1
        mensagem_feedback = f"✅ Certo! Isso mesmo. A resposta correta era {questao_atual['resposta_correta']}."
    else:
        mensagem_feedback = f"❌ Errado. A resposta correta é **{questao_atual['resposta_correta']}**. Sua resposta foi **{resposta}**."

    # 2. Prepara a Próxima Pergunta
    proxima_id = get_next_question_id(questao_id)
    
    if proxima_id:
        proxima_questao = quiz_dict[proxima_id]
        proximo_numero = quiz_index_map.get(proxima_id, len(quiz_perguntas) + 1)
        
        return templates.TemplateResponse(
            "quiz.html", 
            {
                "request": request, 
                "questao": proxima_questao, 
                "feedback": {
                    "mensagem": mensagem_feedback, 
                    "explicacao": questao_atual['explicacao_feedback']
                },
                "acertos_total": acertos_anteriores,
                "total_perguntas": len(quiz_perguntas),
                "numero_questao": proximo_numero,
                "proxima_id": get_next_question_id(proxima_id)
            }
        )
    else:
        # Fim do Quiz
        return templates.TemplateResponse(
            "fim_quiz.html",
            {
                "request": request, 
                "acertos_total": acertos_anteriores, 
                "total_perguntas": len(quiz_perguntas),
                "feedback": {
                    "mensagem": mensagem_feedback, 
                    "explicacao": questao_atual['explicacao_feedback']
                },
            }
        )

@app.get("/questao/{questao_id}", name="questao_detalhe")
async def questao_detalhe(request: Request, questao_id: int):
    """Rota para acessar uma questão específica por ID"""
    questao = quiz_dict.get(questao_id)
    if not questao:
        raise HTTPException(status_code=404, detail="Questão não encontrada")
    
    numero_sequencial = quiz_index_map.get(questao_id, 1)
    
    return templates.TemplateResponse(
        "quiz.html",
        {
            "request": request,
            "questao": questao,
            "feedback": None,
            "acertos_total": 0,
            "total_perguntas": len(quiz_perguntas),
            "numero_questao": numero_sequencial,
            "proxima_id": get_next_question_id(questao_id)
        }
    )

@app.get("/admin", name="admin_panel")
async def admin_panel(request: Request):
    """Painel administrativo para gerenciar o quiz"""
    return templates.TemplateResponse(
        "admin.html",
        {
            "request": request,
            "total_questoes": len(quiz_perguntas),
            "arquivo_atual": QUIZ_DATA_FILE,
            "questoes": quiz_perguntas
        }
    )

@app.post("/api/upload-json", name="upload_json")
async def upload_json_file(file: UploadFile = File(...)):
    """Faz upload de um novo arquivo JSON"""
    try:
        # Verifica se é um arquivo JSON
        if not file.filename.endswith('.json'):
            raise HTTPException(status_code=400, detail="Apenas arquivos JSON são permitidos")
        
        # Lê o conteúdo do arquivo
        content = await file.read()
        
        # Valida o JSON
        try:
            dados_validados = json.loads(content)
            if not isinstance(dados_validados, list):
                raise ValueError("O JSON deve conter uma lista de questões")
        except json.JSONDecodeError as e:
            raise HTTPException(status_code=400, detail=f"JSON inválido: {e}")
        
        # Salva o arquivo
        with open(QUIZ_DATA_FILE, 'wb') as f:
            f.write(content)
        
        # Recarrega os dados
        success = load_and_initialize_quiz_data()
        
        if success:
            return JSONResponse({
                "message": f"Arquivo {file.filename} carregado com sucesso! {len(quiz_perguntas)} questões carregadas.",
                "total_questoes": len(quiz_perguntas)
            })
        else:
            raise HTTPException(status_code=500, detail="Erro ao carregar os dados do novo arquivo")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro no upload: {str(e)}")

@app.post("/api/save-json", name="save_json")
async def save_json_data(request: Request):
    """Salva dados JSON via texto"""
    try:
        data = await request.json()
        json_text = data.get('json_data', '')
        
        if not json_text.strip():
            raise HTTPException(status_code=400, detail="JSON vazio")
        
        # Valida o JSON
        try:
            dados_validados = json.loads(json_text)
            if not isinstance(dados_validados, list):
                raise ValueError("O JSON deve conter uma lista de questões")
        except json.JSONDecodeError as e:
            raise HTTPException(status_code=400, detail=f"JSON inválido: {e}")
        
        # Salva o arquivo
        with open(QUIZ_DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(dados_validados, f, ensure_ascii=False, indent=2)
        
        # Recarrega os dados
        success = load_and_initialize_quiz_data()
        
        if success:
            return JSONResponse({
                "message": f"Dados salvos com sucesso! {len(quiz_perguntas)} questões carregadas.",
                "total_questoes": len(quiz_perguntas)
            })
        else:
            raise HTTPException(status_code=500, detail="Erro ao carregar os dados salvos")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao salvar: {str(e)}")

@app.get("/api/download-json", name="download_json")
async def download_json():
    """Faz download do arquivo JSON atual"""
    if os.path.exists(QUIZ_DATA_FILE):
        with open(QUIZ_DATA_FILE, 'r', encoding='utf-8') as f:
            content = f.read()
        return JSONResponse(
            content=json.loads(content),
            media_type="application/json",
            headers={"Content-Disposition": f"attachment; filename={QUIZ_DATA_FILE}"}
        )
    else:
        raise HTTPException(status_code=404, detail="Arquivo não encontrado")

@app.post("/api/reset-to-default", name="reset_to_default")
async def reset_to_default():
    """Restaura o JSON padrão"""
    try:
        with open(QUIZ_DATA_FILE, 'w', encoding='utf-8') as f:
            f.write(FALLBACK_QUIZ_JSON)
        
        # Recarrega os dados
        success = load_and_initialize_quiz_data()
        
        if success:
            return JSONResponse({
                "message": "Dados restaurados para o padrão!",
                "total_questoes": len(quiz_perguntas)
            })
        else:
            raise HTTPException(status_code=500, detail="Erro ao carregar dados padrão")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao restaurar: {str(e)}")

@app.get("/api/current-json", name="current_json")
async def get_current_json():
    """Retorna o JSON atual formatado"""
    if os.path.exists(QUIZ_DATA_FILE):
        with open(QUIZ_DATA_FILE, 'r', encoding='utf-8') as f:
            content = f.read()
        return JSONResponse(content=json.loads(content))
    else:
        return JSONResponse(content=json.loads(FALLBACK_QUIZ_JSON))