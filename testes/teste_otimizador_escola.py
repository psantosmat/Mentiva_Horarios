"""
Teste inicial do otimizador global da escola.
"""

import re
import unicodedata
from pathlib import Path

from dados.lotacoes import LOTACOES
from exportacao.exportador_geral import (
    ExportadorHorarioGeral,
)
from exportacao.exportador_professor import (
    ExportadorHorarioProfessor,
)
from otimizador import OtimizadorEscola
from solver.validador_escola import ValidadorEscola


def criar_assinatura(grades):
    """
    Cria uma assinatura única para uma grade.
    """

    assinatura = []

    for turma in sorted(grades):
        for dia in sorted(grades[turma]):
            for aula in sorted(grades[turma][dia]):
                assinatura.append(
                    (
                        turma,
                        dia,
                        aula,
                        grades[turma][dia][aula],
                    )
                )

    return tuple(assinatura)


def auditar_grade(
    grades,
    titulo: str,
) -> bool:
    """
    Executa e imprime a validação de uma grade.

    Retorna True quando a grade é válida.
    """

    print()
    print("=" * 70)
    print(titulo)
    print("=" * 70)

    validador = ValidadorEscola(
        grades=grades,
        lotacoes=LOTACOES,
    )

    resultado = validador.executar()

    print(f"Resultado: {resultado}")

    if validador.erros:
        print()
        print("ERROS ENCONTRADOS:")

        for erro in validador.erros:
            print(f"- {erro}")

        print("=" * 70)

        return False

    print("Grade válida.")
    print("=" * 70)

    return True


def listar_professores(
    grades,
) -> list[str]:
    """
    Retorna os professores encontrados na grade,
    sem duplicidades e em ordem alfabética.
    """

    professores: set[str] = set()

    for grade_turma in grades.values():
        for grade_dia in grade_turma.values():
            for professor in grade_dia.values():
                if professor is None:
                    continue

                nome = str(professor).strip()

                if nome:
                    professores.add(nome)

    return sorted(
        professores,
        key=str.casefold,
    )


def criar_nome_arquivo(
    professor: str,
) -> str:
    """
    Cria um nome seguro para o arquivo individual
    do professor.
    """

    nome_normalizado = unicodedata.normalize(
        "NFKD",
        professor,
    )

    nome_sem_acentos = "".join(
        caractere
        for caractere in nome_normalizado
        if not unicodedata.combining(caractere)
    )

    nome_seguro = re.sub(
        r"[^a-zA-Z0-9]+",
        "_",
        nome_sem_acentos,
    )

    nome_seguro = nome_seguro.strip("_").lower()

    return f"horario_{nome_seguro}.xlsx"


def exportar_horario_geral(
    grades,
) -> None:
    """
    Exporta o horário geral da escola.
    """

    caminho_saida = Path("saida/excel/horario_geral.xlsx")

    caminho_saida.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    exportador = ExportadorHorarioGeral(
        grades,
    )

    try:
        exportador.exportar(
            str(caminho_saida),
        )

    except PermissionError:
        print()
        print("=" * 60)
        print("NÃO FOI POSSÍVEL SALVAR O ARQUIVO")
        print("=" * 60)
        print("Feche o arquivo horario_geral.xlsx " "caso ele esteja aberto.")
        print("=" * 60)

        return

    print()
    print("=" * 60)
    print("EXPORTAÇÃO DO HORÁRIO GERAL")
    print("=" * 60)
    print(
        "Arquivo gerado:",
        caminho_saida,
    )
    print("=" * 60)


def exportar_horario_professor(
    grades,
    professor: str,
) -> None:
    """
    Exporta o horário individual de um professor.
    """

    nome_arquivo = criar_nome_arquivo(
        professor,
    )

    caminho_saida = Path("saida/excel") / nome_arquivo

    caminho_saida.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    exportador = ExportadorHorarioProfessor(
        grades=grades,
        professor=professor,
    )

    try:
        exportador.exportar(
            str(caminho_saida),
        )

    except PermissionError:
        print()
        print("=" * 60)
        print("NÃO FOI POSSÍVEL SALVAR O ARQUIVO")
        print("=" * 60)
        print(f"Feche o arquivo {nome_arquivo} " "caso ele esteja aberto.")
        print("=" * 60)

        return

    except ValueError as erro:
        print()
        print("=" * 60)
        print("ERRO NA EXPORTAÇÃO")
        print("=" * 60)
        print(erro)
        print("=" * 60)

        return

    print()
    print("=" * 60)
    print("EXPORTAÇÃO CONCLUÍDA")
    print("=" * 60)
    print(
        "Professor:",
        professor,
    )
    print(
        "Arquivo gerado:",
        caminho_saida,
    )
    print("=" * 60)


def menu_exportacao_professor(
    grades,
) -> None:
    """
    Mantém aberto o menu de exportação individual
    por professor.

    O usuário pode gerar quantos horários desejar
    sem executar novamente o otimizador.
    """

    professores = listar_professores(
        grades,
    )

    if not professores:
        print()
        print("Nenhum professor foi encontrado na grade.")

        return

    while True:
        print()
        print("=" * 60)
        print("HORÁRIO POR PROFESSOR")
        print("=" * 60)

        for indice, professor in enumerate(
            professores,
            start=1,
        ):
            print(f"{indice:02d} - {professor}")

        print()
        print("00 - Voltar ao menu de exportação")
        print("=" * 60)

        escolha = input("Digite o número do professor: ").strip()

        if escolha in {"0", "00"}:
            return

        try:
            indice_escolhido = int(escolha)

        except ValueError:
            print()
            print("Opção inválida. " "Digite apenas o número.")

            continue

        if not 1 <= indice_escolhido <= len(professores):
            print()
            print("Professor não encontrado.")

            continue

        professor = professores[indice_escolhido - 1]

        exportar_horario_professor(
            grades=grades,
            professor=professor,
        )

        print()
        input("Pressione ENTER para escolher " "outro professor...")


def menu_exportacao(
    grades,
) -> None:
    """
    Mantém o menu de exportação aberto até
    que o usuário escolha encerrar.
    """

    while True:
        print()
        print("=" * 60)
        print("EXPORTAÇÃO DE HORÁRIOS")
        print("=" * 60)
        print("1 - Horário geral")
        print("2 - Horário por professor")
        print("0 - Encerrar")
        print("=" * 60)

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            exportar_horario_geral(
                grades,
            )

            print()
            input("Pressione ENTER para voltar " "ao menu...")

            continue

        if opcao == "2":
            menu_exportacao_professor(
                grades,
            )

            continue

        if opcao == "0":
            print()
            print("=" * 60)
            print("EXPORTAÇÃO ENCERRADA")
            print("=" * 60)

            return

        print()
        print("Opção inválida. " "Escolha 1, 2 ou 0.")


def executar() -> None:
    """
    Gera, avalia, audita e armazena soluções
    do otimizador global.
    """

    print()
    print("=" * 70)
    print("INÍCIO DO TESTE DO OTIMIZADOR")
    print("=" * 70)

    otimizador = OtimizadorEscola(
        lotacoes=LOTACOES,
    )

    grades = otimizador.otimizar(
        tentativas=5,
    )

    assert grades is not None
    assert len(grades) == 10

    assert otimizador.melhor_grade == grades
    assert otimizador.melhor_pontuacao is not None
    assert otimizador.melhor_pontuacao >= 0

    print()
    print("=" * 60)
    print("OTIMIZADOR GLOBAL DA ESCOLA")
    print("=" * 60)
    print(
        "Quantidade de turmas:",
        len(grades),
    )
    print(
        "Melhor pontuação:",
        otimizador.melhor_pontuacao,
    )
    print(
        "Soluções armazenadas:",
        len(otimizador.solucoes_encontradas),
    )
    print("=" * 60)

    assert len(otimizador.solucoes_encontradas) == 5

    assinaturas = {
        criar_assinatura(solucao) for solucao in otimizador.solucoes_encontradas
    }

    print()
    print("=" * 60)
    print("VERIFICAÇÃO DAS SOLUÇÕES")
    print("=" * 60)
    print(
        "Soluções geradas:",
        len(otimizador.solucoes_encontradas),
    )
    print(
        "Soluções diferentes:",
        len(assinaturas),
    )
    print("=" * 60)

    assert len(assinaturas) == 5

    resultados_auditoria = []

    for indice, solucao in enumerate(
        otimizador.solucoes_encontradas,
        start=1,
    ):
        grade_valida = auditar_grade(
            grades=solucao,
            titulo=(f"AUDITORIA DA SOLUÇÃO " f"{indice}"),
        )

        resultados_auditoria.append(grade_valida)

    print()
    print("=" * 70)
    print("RESUMO DAS AUDITORIAS")
    print("=" * 70)

    for indice, grade_valida in enumerate(
        resultados_auditoria,
        start=1,
    ):
        situacao = "APROVADA" if grade_valida else "REPROVADA"

        print(f"Solução {indice}: " f"{situacao}")

    print("=" * 70)

    melhor_grade_valida = auditar_grade(
        grades=grades,
        titulo=("AUDITORIA DA MELHOR GRADE " "SELECIONADA"),
    )

    if not melhor_grade_valida:
        raise AssertionError(
            "A melhor grade selecionada pelo " "otimizador foi reprovada."
        )

    menu_exportacao(
        grades,
    )


if __name__ == "__main__":
    executar()
