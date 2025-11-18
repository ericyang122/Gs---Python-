# Planejador de Aprendizagem para o Futuro do Trabalho

Integrantes: Eric Kogim (RM 563290), Pedro Gomes (RM 563191), Guilherme Guimaraes (RM 564226)

## Sobre o protótipo

O projeto oferece um sistema simples no terminal para organizar trilhas de aprendizagem relacionadas ao futuro do trabalho (IA, análise de dados, soft skills, trabalho híbrido). O objetivo é diminuir a dor de profissionais que não sabem por onde começar um plano de requalificação: o programa registra cada trilha com prioridade, formato e habilidades, gera um plano sugerido e mantém um arquivo `trilhas.txt` sincronizado automaticamente.

## Funcionalidades principais

- Cadastro de trilhas de aprendizagem com ID automático, área, prioridade, formato e habilidades.
- Listagem, edição e remoção de trilhas existentes (tudo refletido em `trilhas.txt`).
- Geração de um plano sugerido que prioriza trilhas urgentes e organiza por área.
- Carregamento manual das trilhas salvas para reaproveitar dados em outra sessão.

## Como executar

1. Certifique-se de ter Python 3.10+ instalado.
2. Coloque `main.py` em uma pasta vazia (o arquivo `trilhas.txt` será criado automaticamente).
3. No terminal, execute:
   ```bash
   python main.py
   ```
4. Use o menu interativo para cadastrar, listar, editar ou remover trilhas. O arquivo `trilhas.txt` ficará no mesmo diretório.

## Estrutura dos arquivos

- `main.py`: contém todo o código do protótipo (menu, funções, persistência e regras de negócio).
- `trilhas.txt`: arquivo de texto (conteúdo em JSON) onde todas as trilhas são armazenadas como uma lista de dicionários. Se o arquivo estiver em formato antigo (`;`), ele é convertido automaticamente ao salvar.

## Requisitos atendidos

- **Python básico**: uso de variáveis, tipos primitivos (`int`, `str`, `bool`, `float`) e estruturas `if/elif/else`, `for`, `while`.
- **Listas e strings**: as trilhas são mantidas em uma lista de dicionários, com manipulação de strings para formatação de áreas/habilidades.
- **Funções**: o código é modularizado (`mostrar_menu`, `cadastrar_trilha`, `editar_trilha`, `remover_trilha`, `gerar_plano_sugerido`, `salvar_trilhas_em_arquivo`, `carregar_trilhas_do_arquivo` etc.).
- **Estruturas de dados**: uso combinado de listas (coleção de trilhas), dicionários (cada trilha) e tuplas (`FORMATOS_POSSIVEIS`).
- **Manipulação de arquivos**: leitura e escrita com `open(..., encoding="utf-8")`, criação automática do arquivo quando inexistente.
- **Tratamento de exceções**: `try/except` nas conversões de entrada e nas operações com arquivos para evitar falhas no fluxo.

## Dependências

- Somente a biblioteca padrão do Python é utilizada; nenhuma instalação adicional é necessária.

## Possíveis melhorias

1. Validar duplicidade de trilhas por nome/área.
2. Exportar relatórios em CSV/JSON para integração com BI.
3. Adicionar filtros por área ou formato no menu.

## Licença / Uso

Projeto educacional criado para demonstrar habilidades de programação em Python aplicadas ao tema futuro do trabalho.
