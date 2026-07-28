"""
Validação das restrições obrigatórias de uma grade escolar.
"""

from typing import Any

from repository.restricao_repository import (
    RestricaoRepository,
)
from solver.restricoes_escola import (
    AplicadorRestricoesEscola,
)


class ValidadorEscola:
    """
    Verifica se uma grade pronta continua respeitando
    todas as restrições obrigatórias da escola.
    """

    DIAS = ("SEG", "TER", "QUA", "QUI", "SEX")
    AULAS = range(1, 8)

    def __init__(
        self,
        grades: dict,
        lotacoes: dict,
    ) -> None:
        self.grades = grades
        self.lotacoes = lotacoes

        self.erros: list[str] = []

    @staticmethod
    def normalizar_nome(
        nome: str,
    ) -> str:
        """
        Normaliza um nome para comparações.
        """

        return nome.strip().casefold()

    def localizar_nome_lotado(
        self,
        professor: str,
    ) -> str | None:
        """
        Localiza o nome oficial do professor
        dentro das lotações.
        """

        nome_procurado = self.normalizar_nome(professor)

        for lotacao in self.lotacoes.values():
            for nome_lotado in lotacao:
                if self.normalizar_nome(nome_lotado) == nome_procurado:
                    return nome_lotado

        return None

    def validar_estrutura(
        self,
    ) -> None:
        """
        Verifica se todas as turmas possuem exatamente
        cinco dias e sete aulas por dia.
        """

        for turma in self.lotacoes:

            if turma not in self.grades:
                self.erros.append(f"A turma {turma} não está presente " "na grade.")
                continue

            grade_turma = self.grades[turma]

            for dia in self.DIAS:

                if dia not in grade_turma:
                    self.erros.append(f"A turma {turma} não possui " f"o dia {dia}.")
                    continue

                aulas_dia = grade_turma[dia]

                for aula in self.AULAS:

                    if aula not in aulas_dia:
                        self.erros.append(
                            f"A turma {turma} não possui " f"{dia}, aula {aula}."
                        )
                        continue

                    professor = aulas_dia[aula]

                    if professor not in self.lotacoes[turma]:
                        self.erros.append(
                            f"{professor} não possui lotação " f"na turma {turma}."
                        )

    def validar_cargas_horarias(
        self,
    ) -> None:
        """
        Confere a carga exata de cada professor
        dentro de cada turma.
        """

        for turma, lotacao in self.lotacoes.items():

            grade_turma = self.grades.get(
                turma,
                {},
            )

            for professor, carga_esperada in lotacao.items():

                carga_encontrada = 0

                for aulas_dia in grade_turma.values():
                    for professor_aula in aulas_dia.values():
                        if professor_aula == professor:
                            carga_encontrada += 1

                if carga_encontrada != carga_esperada:
                    self.erros.append(
                        f"Carga inválida de {professor} "
                        f"na turma {turma}: "
                        f"esperado {carga_esperada}, "
                        f"encontrado {carga_encontrada}."
                    )

    def validar_choques(
        self,
    ) -> None:
        """
        Impede o mesmo professor de estar em duas
        turmas no mesmo horário.
        """

        for dia in self.DIAS:
            for aula in self.AULAS:

                ocupacoes: dict[str, str] = {}

                for turma, grade_turma in self.grades.items():

                    professor = grade_turma.get(dia, {}).get(aula)

                    if professor is None:
                        continue

                    if professor in ocupacoes:
                        outra_turma = ocupacoes[professor]

                        self.erros.append(
                            f"Choque de horário de {professor}: "
                            f"{dia}, aula {aula}, nas turmas "
                            f"{outra_turma} e {turma}."
                        )
                    else:
                        ocupacoes[professor] = turma

    def validar_maximo_diario_por_turma(
        self,
        maximo: int = 6,
    ) -> None:
        """
        Confere o máximo diário de aulas de um professor
        dentro da mesma turma.
        """

        for turma, grade_turma in self.grades.items():
            for dia, aulas_dia in grade_turma.items():

                quantidades: dict[str, int] = {}

                for professor in aulas_dia.values():
                    quantidades[professor] = quantidades.get(professor, 0) + 1

                for professor, quantidade in quantidades.items():
                    if quantidade > maximo:
                        self.erros.append(
                            f"{professor} possui {quantidade} "
                            f"aulas em {turma} no dia {dia}. "
                            f"Máximo permitido: {maximo}."
                        )

    def horarios_do_professor(
        self,
        professor: str,
    ) -> list[tuple[str, int, str]]:
        """
        Retorna dia, aula e turma de todas as aulas
        de um professor.
        """

        horarios = []

        for turma, grade_turma in self.grades.items():
            for dia, aulas_dia in grade_turma.items():
                for aula, professor_aula in aulas_dia.items():
                    if professor_aula == professor:
                        horarios.append(
                            (
                                dia,
                                aula,
                                turma,
                            )
                        )

        return horarios

    def obter_turma_base(
        self,
        professor: str,
    ) -> str | None:
        """
        Identifica a turma em que o professor possui
        sua maior carga horária.
        """

        cargas = {
            turma: lotacao[professor]
            for turma, lotacao in self.lotacoes.items()
            if professor in lotacao
        }

        if not cargas:
            return None

        maior_carga = max(cargas.values())

        turmas_principais = [
            turma for turma, carga in cargas.items() if carga == maior_carga
        ]

        if len(turmas_principais) != 1:
            return None

        return turmas_principais[0]

    def validar_disponibilidade(
        self,
        professor: str,
        regra: dict[str, Any],
    ) -> None:
        """
        Verifica se o professor está somente nos
        horários permitidos.
        """

        horarios_regra = regra.get("horarios")

        if horarios_regra is None:
            self.erros.append(
                f"A disponibilidade de {professor} " "não possui horários."
            )
            return

        horarios_permitidos = {
            (
                AplicadorRestricoesEscola.normalizar_dia(dia),
                int(aula),
            )
            for dia, aula in horarios_regra
        }

        for dia, aula, turma in self.horarios_do_professor(professor):
            if (dia, aula) not in horarios_permitidos:
                self.erros.append(
                    f"{professor} está fora da "
                    f"disponibilidade: {dia}, aula {aula}, "
                    f"turma {turma}."
                )

    def validar_pp_base(
        self,
        professor: str,
        regra: dict[str, Any],
    ) -> None:
        """
        Confere a quantidade de aulas do professor-base
        no primeiro período, aulas 1 a 4.
        """

        minimo = int(
            regra.get(
                "minimo",
                14,
            )
        )

        maximo = int(
            regra.get(
                "maximo",
                16,
            )
        )

        turma_base = self.obter_turma_base(professor)

        if turma_base is None:
            return

        carga_base = self.lotacoes[turma_base][professor]

        if carga_base < minimo:
            return

        quantidade_pp = 0

        grade_turma = self.grades.get(
            turma_base,
            {},
        )

        for dia in self.DIAS:
            for aula in range(1, 5):
                if grade_turma.get(dia, {}).get(aula) == professor:
                    quantidade_pp += 1

        limite_maximo = min(
            maximo,
            carga_base,
        )

        if not (minimo <= quantidade_pp <= limite_maximo):
            self.erros.append(
                f"{professor} possui {quantidade_pp} "
                f"aulas no PP da turma-base {turma_base}. "
                f"Permitido: de {minimo} "
                f"a {limite_maximo}."
            )

    def validar_maximo_diario_professor(
        self,
        professor: str,
        regra: dict[str, Any],
    ) -> None:
        """
        Confere o máximo diário específico considerando
        todas as turmas da escola.
        """

        maximo = int(
            regra.get(
                "maximo",
                6,
            )
        )

        for dia in self.DIAS:

            quantidade = sum(
                1
                for dia_aula, _, _ in (self.horarios_do_professor(professor))
                if dia_aula == dia
            )

            if quantidade > maximo:
                self.erros.append(
                    f"{professor} possui {quantidade} "
                    f"aulas no dia {dia}. "
                    f"Máximo permitido: {maximo}."
                )

    def validar_restricoes_cadastradas(
        self,
    ) -> None:
        """
        Confere as restrições armazenadas
        no repositório.
        """

        restricoes = RestricaoRepository.listar()

        for professor_repositorio, regras in restricoes.items():

            professor = self.localizar_nome_lotado(professor_repositorio)

            if professor is None:
                continue

            for regra in regras:

                tipo = regra.get("tipo")

                if tipo == "disponibilidade":
                    self.validar_disponibilidade(
                        professor,
                        regra,
                    )

                elif tipo == "pp_base":
                    self.validar_pp_base(
                        professor,
                        regra,
                    )

                elif tipo == "maximo_diario":
                    self.validar_maximo_diario_professor(
                        professor,
                        regra,
                    )

                else:
                    self.erros.append(
                        f"Tipo de restrição desconhecido " f"para {professor}: {tipo}."
                    )

    def executar(
        self,
    ) -> bool:
        """
        Executa todas as validações e retorna True
        apenas quando a grade é válida.
        """

        self.erros.clear()

        self.validar_estrutura()
        self.validar_cargas_horarias()
        self.validar_choques()
        self.validar_maximo_diario_por_turma()
        self.validar_restricoes_cadastradas()

        return not self.erros

    def resumo_erros(
        self,
    ) -> str:
        """
        Retorna os erros encontrados em formato textual.
        """

        if not self.erros:
            return "Grade válida."

        return "\n".join(f"- {erro}" for erro in self.erros)
