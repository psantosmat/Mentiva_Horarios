"""
Serviço responsável por validar a consistência
da grade horária.
"""
from services.professor_service import ProfessorService
from services.restricao_service import RestricaoService


class ValidadorGrade:
    """
    Executa validações sobre a grade.
    """

    def validar(
        self,
        grades: dict,
    ) -> list[str]:
        """
        Executa todas as validações da grade.
        """

        erros: list[str] = []

        validacoes = (
            self._validar_conflitos,
            self._validar_restricoes,
            self._validar_maximo_dia,
            self._validar_carga_horaria,
        )

        for validacao in validacoes:
            erros.extend(
                validacao(grades)
            )

        return erros

    def _validar_conflitos(
        self,
        grades: dict,
    ) -> list[str]:
        """
        Verifica se um professor está em duas
        turmas no mesmo horário.
        """

        erros: list[str] = []

        dias = (
            "SEG",
            "TER",
            "QUA",
            "QUI",
            "SEX",
        )

        for dia in dias:

            for aula in range(1, 8):

                ocupacao: dict[str, str] = {}

                for turma, grade in grades.items():

                    professor = grade[dia][aula]

                    if professor == "-":
                        continue

                    if professor in ocupacao:

                        erros.append(
                            (
                                f"Conflito: {professor} "
                                f"está em "
                                f"{ocupacao[professor]} "
                                f"e {turma} "
                                f"na {aula}ª aula de {dia}."
                            )
                        )

                    else:

                        ocupacao[professor] = turma

        return erros

    def _validar_restricoes(
        self,
        grades: dict,
    ) -> list[str]:
        """
        Verifica se algum professor foi alocado
        em horário indisponível.
        """

        erros: list[str] = []

        professores = ProfessorService().listar(
            apenas_ativos=False,
        )

        professores_por_nome = {
            professor.nome.strip().casefold(): professor
            for professor in professores
        }

        restricao_service = RestricaoService()

        mapa_dias = {
            "SEG": "segunda",
            "TER": "terca",
            "QUA": "quarta",
            "QUI": "quinta",
            "SEX": "sexta",
        }

        disponibilidade_cache: dict[
            int,
            dict[str, dict[int, bool]],
        ] = {}

        for turma, grade in grades.items():

            for dia_sigla, aulas in grade.items():

                nome_dia = mapa_dias.get(dia_sigla)

                if nome_dia is None:
                    continue

                for aula, nome_professor in aulas.items():

                    if not nome_professor:
                        continue

                    nome_normalizado = (
                        nome_professor.strip().casefold()
                    )

                    if nome_normalizado in {
                        "",
                        "-",
                        "livre",
                        "vago",
                    }:
                        continue

                    professor = professores_por_nome.get(
                        nome_normalizado
                    )

                    if professor is None or professor.id is None:
                        erros.append(
                            (
                                f"Professor não localizado: "
                                f"{nome_professor}."
                            )
                        )
                        continue

                    if professor.id not in disponibilidade_cache:
                        disponibilidade_cache[
                            professor.id
                        ] = restricao_service.obter_disponibilidade(
                            professor.id
                        )

                    disponibilidade = disponibilidade_cache[
                        professor.id
                    ]

                    esta_disponivel = disponibilidade.get(
                        nome_dia,
                        {},
                    ).get(
                        aula,
                        True,
                    )

                    if not esta_disponivel:
                        erros.append(
                            (
                                f"Restrição: {professor.nome} "
                                f"está indisponível na "
                                f"{aula}ª aula de {dia_sigla} "
                                f"para a turma {turma}."
                            )
                        )

        return erros

    def _validar_maximo_dia(
        self,
        grades: dict,
    ) -> list[str]:
        """
        Verifica se algum professor ultrapassou
        seu máximo de aulas por dia.
        """

        erros: list[str] = []

        professores = ProfessorService().listar(
            apenas_ativos=False,
        )

        professores_por_nome = {
            professor.nome.strip().casefold(): professor
            for professor in professores
        }

        aulas_por_professor: dict[
            tuple[str, str],
            int,
        ] = {}

        for grade in grades.values():

            for dia, aulas in grade.items():

                for nome_professor in aulas.values():

                    if not nome_professor:
                        continue

                    nome_normalizado = (
                        nome_professor.strip().casefold()
                    )

                    if nome_normalizado in {
                        "",
                        "-",
                        "livre",
                        "vago",
                    }:
                        continue

                    chave = (
                        nome_normalizado,
                        dia,
                    )

                    aulas_por_professor[chave] = (
                        aulas_por_professor.get(
                            chave,
                            0,
                        )
                        + 1
                    )

        for (
            nome_normalizado,
            dia,
        ), quantidade in aulas_por_professor.items():

            professor = professores_por_nome.get(
                nome_normalizado
            )

            if professor is None:
                continue

            if quantidade > professor.max_aulas_dia:

                erros.append(
                    (
                        f"Limite diário: {professor.nome} "
                        f"ficaria com {quantidade} aulas "
                        f"em {dia}. O máximo permitido é "
                        f"{professor.max_aulas_dia}."
                    )
                )

        return erros

    def _validar_carga_horaria(
        self,
        grades: dict,
    ) -> list[str]:
        """
        Confere se todos os professores mantêm
        sua carga horária semanal.
        """

        erros: list[str] = []

        professores = ProfessorService().listar(
            apenas_ativos=False,
        )

        professores_por_nome = {
            professor.nome.strip().casefold(): professor
            for professor in professores
        }

        carga_atual: dict[str, int] = {}

        for grade in grades.values():

            for aulas in grade.values():

                for nome_professor in aulas.values():

                    if not nome_professor:
                        continue

                    nome = nome_professor.strip().casefold()

                    if nome in {
                        "",
                        "-",
                        "livre",
                        "vago",
                    }:
                        continue

                    carga_atual[nome] = (
                        carga_atual.get(nome, 0)
                        + 1
                    )

        for nome, professor in professores_por_nome.items():

            quantidade = carga_atual.get(
                nome,
                0,
            )

            if quantidade != professor.carga_horaria:

                erros.append(
                    (
                        f"Carga horária: {professor.nome} "
                        f"possui {quantidade} aulas, "
                        f"mas deveria possuir "
                        f"{professor.carga_horaria}."
                    )
                )

        return erros
