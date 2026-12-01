# Mini-Projeto Fullstack NO AI

Projeto criado para cumprimento do **Contrato de Habilidade: Estudar e implementar bibliotecas em projetos próprios**. Para comprovar o desenvolvimento da habilidade, trabalhei desenvolvendo uma pipeline de dados simples, integrando tratamento de dados, banco de dados relacional, API no backend e exibição frontend. O código foi escrito 100% por mim, com a utilização de IA apenas para dúvidas sobre as bibliotecas e sobre sintaxe, com o objetivo de priorizar meu aprendizado e entendimento sobre as ferramentas usadas.

---

## 1. Sobre o Projeto

A proposta principal foi começar tratando uma fonte de dados inconsistente, armazenar os dados de matrículas em um banco de dados, filtrar no backend com base nos filtros disponibilizados no frontend e entregá-los em formato JSON através de uma API RESTful que exibe esses dados no frontend.

A interface consome essa API usando `fetch()` e manipula o DOM para exibir os dados em uma tabela legível.

---

## 2. Tecnologias

- **Backend:** Python3 + Flask
- **Banco de Dados:** SQLite3 + Pandas + Matplotlib
- **Frontend:** HTML5, CSS3 e JavaScript

---

## 3. Arquitetura e Fluxo de Dados

- 3.1 **Tratamento(`Pandas + Matplotlib`):** Um arquivo .csv é tratado utilizando Pandas, então o código utiliza o Matplotlib para gerar gráficos baseados nos dados tratados, e então salva esses dados um arquivo escola.db.
- 3.2 **Persistência (`escola.db`):** O script `EstudoSQL.py` lê o arquivo CSV tratado e estrutura a tabela `matriculas` dentro do banco relacional SQLite (`escola.db`), preparando os registros para consultas filtradas.
- 3.3 **API (`Api.py`):**
   - Rota `/` -> Renderiza a tela principal (`index.html`).
   - Rota `/matriculas` -> Executa uma query no SQLite e retorna os dados em JSON com base nos filtros aplicados pelo frontend.
- 3.4 **Frontend (`index.html`):** O frontend conta com opções de filtros aplicáveis sobre a busca no banco de dados, além de um container status e um botão para limpar os filtros e a consulta resultante. Ao apertar o botão `Realizar Busca` o frontend alimenta o backend com os filtros da busca, então, uma função em JavaScript realiza o `fetch(URL)`, pegando o JSON enviado pela API e apresentando a consulta em um formato tabela com as múltiplas colunas do banco de dados.

---

## 4. Sumário dos arquivos
```text
Estudo-Bibliotecas/
├── Arquivos/
│   ├── Api.py                            # API RESTful responsável por receber os filtros e enviar uma query SQL via JSON para index.html
│   ├── escola.db                         # Banco de dados relacional onde Api.py realiza suas queries
│   ├── EstudoSQL.py                      # Arquivo que transforma matriculas_tratadas.csv em um banco de dados
│   ├── grafico_alunos_por_curso.png      # Gráfico gerado com Matplotlib sobre o arquivo .csv usando Pandas
│   ├── grafico_faturamento_atual.png     # Gráfico gerado com Matplotlib sobre o arquivo .csv usando Pandas
│   ├── grafico_faturamento_historico.png # Gráfico gerado com Matplotlib sobre o arquivo .csv usando Pandas
│   ├── matriculas_tratadas.csv           # Arquivo gerado após o tratamento da tabela original usando Pandas
│   ├── MeuPandas.py                      # Pequeno 'cheat_sheet' para servir como consulta em MiniAnálise.py
│   ├── MiniAnálise.py                    # Tratamento do .csv original, removendo dados inconsistentes e salvando o .csv tratado
│   └── templates/
│       └── index.html                    # Frontend responsável por apresentar os dados devolvidos pela API
└── README.md
```  
---

## 5. Como Executar Localmente

1. Clone o repositório e acesse a pasta `Arquivos`:
   ```bash
   git clone https://github.com/viniciusmuller-dev/Estudo-Bibliotecas.git
   cd Estudo-Bibliotecas/Arquivos
   ```
2. Instale as dependências (caso necessário):
   ```bash
   pip install flask pandas matplotlib
   ```
3. Inicie a API Flask:
   ```bash
   python3 Api.py
   ```
4. Acesse no navegador: `[http://127.0.0.1:5000/](http://127.0.0.1:5000/)`