# Alunos: Eric Kogim (RM 563290), Pedro Gomes (RM 563191), Guilherme Guimaraes (RM 564226)
# Programa: Planejador de Aprendizagem para o Futuro do Trabalho.
# Este protótipo ajuda pessoas e equipes a mapear trilhas de aprendizagem
# (IA, dados, soft skills etc.) para se manterem relevantes em novas carreiras.
# Funcionalidades: cadastrar/listar/editar/remover trilhas, gerar plano sugerido
# e sincronizar tudo automaticamente com o arquivo trilhas.txt.
# Dor solucionada: falta de visão estruturada para planejar requalificação contínua
# diante das transformações do futuro do trabalho.

from __future__ import annotations

import json
from typing import Dict, List

# Tupla de formatos válidos (estrutura imutável usada como referência fixa).
FORMATOS_POSSIVEIS = ("online", "presencial", "hibrido")
ARQUIVO_TRILHAS = "trilhas.txt"


# -------------------------------------------------------------
# Funções auxiliares de interface e menu
# -------------------------------------------------------------
def mostrar_menu() -> None:
    """Mostra o menu principal com as ações do sistema."""
    print("\n===============================")
    print("PLANEJADOR FUTURO DO TRABALHO")
    print("===============================")
    print("1 - Cadastrar nova trilha de aprendizagem")
    print("2 - Listar trilhas cadastradas")
    print("3 - Editar trilha existente")
    print("4 - Remover trilha")
    print("5 - Gerar plano de estudo sugerido")
    print("7 - Carregar trilhas do arquivo")
    print("0 - Sair")


def ler_opcao_menu() -> int:
    """Lê a opção escolhida, tratando possíveis entradas inválidas."""
    while True:
        escolha = input("Escolha uma opção: ").strip()
        try:
            return int(escolha)
        except ValueError:
            print("Entrada inválida, tente novamente digitando um número.")


# -------------------------------------------------------------
# Persistência em arquivo texto simples
# -------------------------------------------------------------
def salvar_trilhas_em_arquivo(
    trilhas: List[Dict[str, object]], nome_arquivo: str = ARQUIVO_TRILHAS
) -> None:
    """Salva todas as trilhas no arquivo indicado em formato JSON."""
    try:
        with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(trilhas, arquivo, ensure_ascii=True, indent=2)
        print(f"Trilhas salvas com sucesso em '{nome_arquivo}'.")
    except OSError as erro:
        print("Erro ao salvar o arquivo:", erro)


def carregar_trilhas_do_arquivo(nome_arquivo: str = ARQUIVO_TRILHAS) -> List[Dict[str, object]]:
    """Carrega trilhas do arquivo, tratando ausência ou falhas."""
    trilhas: List[Dict[str, object]] = []
    try:
        with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
            try:
                dados = json.load(arquivo)
            except json.JSONDecodeError:
                arquivo.seek(0)
                linhas = arquivo.readlines()
                trilhas = _carregar_formato_legado(linhas)
                if trilhas:
                    print(
                        "Arquivo estava em formato antigo; ele será atualizado para JSON na próxima gravação."
                    )
            else:
                if isinstance(dados, list):
                    for item in dados:
                        trilha = _normalizar_trilha(item)
                        if trilha:
                            trilhas.append(trilha)
                else:
                    print("Conteúdo JSON inválido, começando com lista vazia.")
        print(f"{len(trilhas)} trilha(s) carregadas do arquivo.")
    except FileNotFoundError:
        print("Arquivo ainda não existe, começando com lista vazia.")
    except OSError as erro:
        print("Não foi possível ler o arquivo, começando com lista vazia.", erro)
    return trilhas


def _normalizar_trilha(dados: Dict[str, object]) -> Dict[str, object] | None:
    """Garante que a trilha carregada possua todos os campos no formato esperado."""
    try:
        habilidades = dados.get("habilidades", [])
        if isinstance(habilidades, str):
            habilidades = [hab.strip() for hab in habilidades.split(",") if hab.strip()]
        elif isinstance(habilidades, list):
            habilidades = [str(hab).strip() for hab in habilidades if str(hab).strip()]
        else:
            habilidades = []

        return {
            "id": int(dados["id"]),
            "nome": str(dados["nome"]),
            "area": str(dados["area"]),
            "nivel_prioridade": int(dados["nivel_prioridade"]),
            "formato": str(dados["formato"]),
            "habilidades": habilidades,
        }
    except (KeyError, TypeError, ValueError):
        return None


def _carregar_formato_legado(linhas: List[str]) -> List[Dict[str, object]]:
    """Suporte para arquivos salvos com separador `;` nas versões anteriores."""
    registros: List[Dict[str, object]] = []
    for linha in linhas:
        partes = [parte.strip() for parte in linha.strip().split(";")]
        if len(partes) < 6:
            continue
        habilidades = [hab.strip() for hab in partes[5].split(",") if hab.strip()]
        try:
            registros.append(
                {
                    "id": int(partes[0]),
                    "nome": partes[1],
                    "area": partes[2],
                    "nivel_prioridade": int(partes[3]),
                    "formato": partes[4],
                    "habilidades": habilidades,
                }
            )
        except ValueError:
            continue
    return registros


# -------------------------------------------------------------
# Operações sobre a lista de trilhas em memória
# -------------------------------------------------------------
def obter_proximo_id(trilhas: List[Dict[str, object]]) -> int:
    """Calcula o próximo id com base nos registros atuais."""
    if not trilhas:
        return 1
    maior_id = max(trilha["id"] for trilha in trilhas)
    return maior_id + 1


def ler_inteiro(mensagem: str, minimo: int | None = None, maximo: int | None = None) -> int:
    """Solicita um inteiro ao usuário, validando intervalo quando definido."""
    while True:
        texto = input(mensagem).strip()
        try:
            valor = int(texto)
        except ValueError:
            print("Valor inválido, digite um número inteiro.")
            continue

        if minimo is not None and valor < minimo:
            print(f"Valor precisa ser maior ou igual a {minimo}.")
            continue
        if maximo is not None and valor > maximo:
            print(f"Valor precisa ser menor ou igual a {maximo}.")
            continue
        return valor


def cadastrar_trilha(trilhas: List[Dict[str, object]]) -> None:
    """Cria uma nova trilha a partir dos dados informados pelo usuário."""
    print("\n--- Cadastro de Trilha ---")
    proximo_id = obter_proximo_id(trilhas)
    nome = input("Nome da trilha: ").strip()
    area = input("Área temática (IA, Dados, Soft Skills, etc.): ").strip()
    nivel_prioridade = ler_inteiro("Nível de prioridade (1 = urgente, 5 = longo prazo): ", minimo=1, maximo=5)

    print("Formatos possíveis:", ", ".join(FORMATOS_POSSIVEIS))
    formato = input("Formato da trilha: ").strip().lower()
    if formato not in FORMATOS_POSSIVEIS:
        formato = FORMATOS_POSSIVEIS[0]
        print(f"Formato desconhecido. Usando padrão: {formato}")

    habilidades_input = input("Habilidades (separadas por vírgula): ").strip()
    habilidades = [habilidade.strip().title() for habilidade in habilidades_input.split(",") if habilidade.strip()]

    trilha = {
        "id": proximo_id,
        "nome": nome,
        "area": area,
        "nivel_prioridade": nivel_prioridade,
        "formato": formato,
        "habilidades": habilidades,
    }
    trilhas.append(trilha)
    print(f"Trilha '{nome}' cadastrada com id {proximo_id}.")
    salvar_trilhas_em_arquivo(trilhas, ARQUIVO_TRILHAS)


def listar_trilhas(trilhas: List[Dict[str, object]]) -> None:
    """Exibe todas as trilhas cadastradas."""
    print("\n--- Trilhas Cadastradas ---")
    if not trilhas:
        print("Nenhuma trilha encontrada.")
        return

    for trilha in trilhas:
        habilidades_txt = ", ".join(trilha["habilidades"])
        area_para_destaque = trilha["area"].upper()
        print(
            f"ID: {trilha['id']} | Nome: {trilha['nome']} | Área: {area_para_destaque} | "
            f"Prioridade: {trilha['nivel_prioridade']} | Formato: {trilha['formato']} | "
            f"Habilidades: {habilidades_txt}"
        )


def encontrar_trilha_por_id(trilhas: List[Dict[str, object]], trilha_id: int) -> Dict[str, object] | None:
    """Busca uma trilha pelo id."""
    for trilha in trilhas:
        if trilha["id"] == trilha_id:
            return trilha
    return None


def editar_trilha(trilhas: List[Dict[str, object]]) -> None:
    """Permite alterar os dados de uma trilha existente."""
    print("\n--- Edição de Trilha ---")
    if not trilhas:
        print("Não há trilhas para editar.")
        return

    listar_trilhas(trilhas)
    trilha_id = ler_inteiro("Digite o ID da trilha que deseja editar: ", minimo=1)
    trilha = encontrar_trilha_por_id(trilhas, trilha_id)
    if not trilha:
        print("Trilha não encontrada.")
        return

    novo_nome = input(f"Novo nome (enter mantém '{trilha['nome']}'): ").strip()
    if novo_nome:
        trilha["nome"] = novo_nome

    nova_area = input(f"Nova área (enter mantém '{trilha['area']}'): ").strip()
    if nova_area:
        trilha["area"] = nova_area

    try:
        nova_prioridade = input(f"Nova prioridade (1-5) atual {trilha['nivel_prioridade']}: ").strip()
        if nova_prioridade:
            trilha["nivel_prioridade"] = int(nova_prioridade)
    except ValueError:
        print("Prioridade inválida, mantendo valor anterior.")

    novo_formato = input(f"Novo formato (enter mantém '{trilha['formato']}'): ").strip().lower()
    if novo_formato:
        if novo_formato in FORMATOS_POSSIVEIS:
            trilha["formato"] = novo_formato
        else:
            print("Formato desconhecido, mantendo valor anterior.")

    nova_lista_habilidades = input("Nova lista de habilidades (separadas por vírgula): ").strip()
    if nova_lista_habilidades:
        trilha["habilidades"] = [hab.strip().title() for hab in nova_lista_habilidades.split(",") if hab.strip()]

    print("Trilha atualizada com sucesso!")
    salvar_trilhas_em_arquivo(trilhas, ARQUIVO_TRILHAS)


def remover_trilha(trilhas: List[Dict[str, object]]) -> None:
    """Remove uma trilha baseada no id informado."""
    print("\n--- Remoção de Trilha ---")
    if not trilhas:
        print("Não há trilhas para remover.")
        return

    listar_trilhas(trilhas)
    trilha_id = ler_inteiro("Digite o ID da trilha que deseja remover: ", minimo=1)
    trilha = encontrar_trilha_por_id(trilhas, trilha_id)
    if not trilha:
        print("Trilha não encontrada.")
        return

    trilhas.remove(trilha)
    print(f"Trilha '{trilha['nome']}' removida.")
    salvar_trilhas_em_arquivo(trilhas, ARQUIVO_TRILHAS)


def gerar_plano_sugerido(trilhas: List[Dict[str, object]]) -> None:
    """Cria um plano simples priorizando trilhas urgentes por área."""
    print("\n--- Plano de Estudo Sugerido ---")
    if not trilhas:
        print("Adicione trilhas para montar um plano.")
        return

    prioritarias = [trilha for trilha in trilhas if trilha["nivel_prioridade"] <= 2]
    if not prioritarias:
        print("Nenhuma trilha com prioridade alta. Considere ajustar prioridades.")
        return

    plano_por_area: Dict[str, List[str]] = {}
    bonus_inovacao: float = 0.0  # uso de float para simular indicador de impacto
    # Agrupamento usando laços for e manipulação de strings.
    for trilha in prioritarias:
        area = trilha["area"].title()
        bonus_inovacao += 0.5 if "ia" in trilha["area"].lower() else 0.3
        plano_por_area.setdefault(area, []).append(trilha["nome"])

    for area, nomes in plano_por_area.items():
        pacote_textual = "; ".join(nome.upper() for nome in nomes)
        print(f"[{area}] => {pacote_textual}")

    print(
        f"Indicador de prontidão para o futuro do trabalho: {bonus_inovacao:.1f} pontos "
        f"(quanto menor a prioridade, maior o impacto)."
    )


# -------------------------------------------------------------
# Função principal com laço de execução
# -------------------------------------------------------------
def main() -> None:
    """Executa o loop principal do planejador."""
    trilhas = carregar_trilhas_do_arquivo(ARQUIVO_TRILHAS)
    rodando = True  # variável booleana demonstrada no loop

    while rodando:
        mostrar_menu()
        opcao = ler_opcao_menu()

        if opcao == 1:
            cadastrar_trilha(trilhas)
        elif opcao == 2:
            listar_trilhas(trilhas)
        elif opcao == 3:
            editar_trilha(trilhas)
        elif opcao == 4:
            remover_trilha(trilhas)
        elif opcao == 5:
            gerar_plano_sugerido(trilhas)
        elif opcao == 7:
            trilhas = carregar_trilhas_do_arquivo(ARQUIVO_TRILHAS)
        elif opcao == 0:
            rodando = False
            print("Saindo do planejador. Até breve!")
        else:
            print("Opção inexistente, tente novamente.")


if __name__ == "__main__":
    main()
