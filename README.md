# 🎓 Quiz Inútil Interativo

Um sistema de quiz interativo desenvolvido em **FastAPI** para estudo e prática de questões de Direito, com interface web moderna e recursos de administração.

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)

## ✨ Funcionalidades

### 🎮 Quiz Interativo
- **Interface moderna** com design responsivo
- **Barra de progresso** em tempo real
- **Feedback imediato** com explicações detalhadas
- **Sistema de pontuação** com estatísticas
- **Navegação fluida** entre questões

### ⚙️ Painel de Administração
- **📝 Editor JSON integrado** - Edite questões diretamente no navegador
- **📁 Upload de arquivos** - Suporte a drag & drop de JSON
- **📊 Visualização de questões** - Lista organizada com filtros
- **🔧 Ferramentas de gerenciamento** - Download, backup e restore
- **🔄 Recarregamento dinâmico** - Atualize dados sem reiniciar

### 🎯 Características Técnicas
- **Validação em tempo real** de respostas
- **Sistema de tópicos e níveis** (Básico, Intermediário, Avançado)
- **Interface acessível** e responsiva
- **API RESTful** para integrações

## 🚀 Como Usar

### 1. Instalação e Execução

```bash
# Clone o repositório
git clone https://github.com/dhelly/quiz-fastapi-inutilapp.git
cd quiz-fastapi-inutilapp

# Instale as dependências
uv sync

# Execute a aplicação
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Acesse a Aplicação

- **Quiz Principal**: http://localhost:8000
- **Painel Admin**: http://localhost:8000/admin
- **Documentação API**: http://localhost:8000/docs(não implementado)

## 📁 Estrutura do Projeto

```
quiz-fastapi-inutilapp/
├── main.py                 # Aplicação FastAPI principal
├── quiz_data.json          # Arquivo de dados das questões
├── templates/
│   ├── quiz.html          # Template do quiz
│   ├── admin.html         # Painel de administração
│   └── fim_quiz.html      # Tela de resultados
├── static/                # Arquivos estáticos (CSS, JS, imagens)
└── README.md
```

## 📊 Estrutura das Questões

```json
[
  {
    "id": 1,
    "pergunta": "Texto da pergunta...",
    "resposta_correta": "Certo",
    "opcoes_disponiveis": ["Certo", "Errado"],
    "explicacao_feedback": "Explicação detalhada da resposta...",
    "topico": "Direito Constitucional",
    "nivel": "Intermediário"
  }
]
```

## 🛠️ API Endpoints

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/` | Página inicial do quiz |
| `POST` | `/responder/{questao_id}` | Processa resposta e avança |
| `GET` | `/admin` | Painel de administração |
| `POST` | `/api/save-json` | Salva dados JSON |
| `POST` | `/api/upload-json` | Upload de arquivo JSON |
| `GET` | `/api/current-json` | Retorna JSON atual |
| `GET` | `/api/download-json` | Download do arquivo JSON |

## 💡 Exemplo de Uso

### Adicionando Novas Questões

1. Acesse o **Painel Admin** em `/admin`
2. Use o **Editor JSON** para adicionar novas questões
3. Clique em **"Salvar JSON"** para aplicar as mudanças

### Estrutura da Questão:

```json
{
  "id": 18,
  "pergunta": "Novo texto da pergunta...",
  "resposta_correta": "Opção Correta",
  "opcoes_disponiveis": ["Opção A", "Opção B", "Opção C"],
  "explicacao_feedback": "Explicação educativa...",
  "topico": "Direito Administrativo",
  "nivel": "Básico"
}
```

## 🎨 Personalização

### Modificando o Tema
Edite o CSS nos templates para personalizar cores e layout:

```css
:root {
  --primary-color: #2563eb;
  --success-color: #059669;
  --error-color: #dc2626;
}
```

### Adicionando Novos Tópicos
Modifique a estrutura JSON para incluir novos tópicos:

```json
"topico": "Novo Tópico",
"nivel": "Avançado"
```

## 🤝 Contribuindo

Contribuições são bem-vindas! Siga estos passos:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👥 Autores

- **Jaquelin Fernandes** - [@dhelly](https://github.com/dhelly)

## 🙏 Agradecimentos

- FastAPI pela excelente framework
- Comunidade Python pela support
- Contribuidores e testadores

---

**⭐ Se este projeto foi útil, deixe uma estrela no repositório!**

## 📞 Suporte

Encontrou um problema? [Abra uma issue](https://github.com/dhelly/quiz-fastapi-inutilapp/issues) no GitHub.

---

<div align="center">

**Desenvolvido com ❤️ pela equipe do inutil.app**

</div>

## 📋 Checklist do Repositório

- [ ] ✅ README completo e informativo
- [ ] ✅ Estrutura de pastas organizada
- [ ] ✅ Código bem documentado
- [ ] ✅ Exemplos de uso
- [ ] ✅ Licença incluída
- [ ] ✅ Badges e visualização profissional
- [ ] ✅ Instruções de instalação claras
- [ ] ✅ Guidelines para contribuição

