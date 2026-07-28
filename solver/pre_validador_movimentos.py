"""
Pré-validação rápida de movimentos da grade escolar.
"""

from otimizador.auditoria.auditor_pre_validacao import (
    AuditorPreValidacao,
)
from repository.professor_repository import (
    ProfessorRepository,
)
from repository.restricao_repository import (
    RestricaoRepository,
)
from solver.restricoes_escola import (
    AplicadorRestricoesEscola,
)


class PreValidadorMovimentos:
    """
    Executa verificações rápidas antes da validação
    completa realizada pelo ValidadorEscola.
    """

    @staticmethod
    def _normalizar_nome(
        nome: str,
    ) -> str:
        """
        Normaliza um nome para comparações.
        """

        return nome.strip().casefold()

    @staticmethod
    def _reprovar(
        motivo: str,
    ) -> bool:
        """
        Registra uma reprovação e retorna False.
        """

        AuditorPreValidacao.registrar_reprovado(motivo)

        return False

    @staticmethod
    def _aprovar() -> bool:
        """
        Registra uma aprovação e retorna True.
        """

        AuditorPreValidacao.registrar_aprovado()

        return True

    @classmethod
    def _localizar_nome_lotado(
        cls,
        lotacoes,
        professor: str,
    ) -> str | None:
        """
        Localiza o nome oficial do professor
        dentro das lotações.
        """

        nome_procurado = cls._normalizar_nome(professor)

        for lotacao in lotacoes.values():
            for nome_lotado in lotacao:
                if cls._normalizar_nome(nome_lotado) == nome_procurado:
                    return nome_lotado

        return None

    @staticmethod
    def _professor_ocupado(
        grades,
        professor,
        dia,
        aula,
        turma_ignorada,
    ) -> bool:
        """
        Verifica se o professor já possui aula no
        horário informado em outra turma.
        """

        for turma, grade_turma in grades.items():

            if turma == turma_ignorada:
                continue

            professor_horario = grade_turma.get(dia, {}).get(aula)

            if professor_horario == professor:
                return True

        return False

    @classmethod
    def _validar_disponibilidade(
        cls,
        lotacoes,
        professor: str,
        dia: str,
        aula: int,
    ) -> tuple[bool, str | None]:
        """
        Verifica a disponibilidade do professor.

        Retorna:
            (
                disponibilidade_valida,
                motivo_da_reprovacao,
            )
        """

        professor_lotado = (
            cls._localizar_nome_lotado(
                lotacoes,
                professor,
            )
        )

        if professor_lotado is None:
            return (
                False,
                "Professor não localizado "
                "nas lotações",
            )

        restricoes = RestricaoRepository.listar()

        nome_procurado = cls._normalizar_nome(
            professor_lotado
        )

        dia_normalizado = (
            AplicadorRestricoesEscola
            .normalizar_dia(dia)
        )

        encontrou_disponibilidade = False

        for professor_repositorio, regras in (
            restricoes.items()
        ):
            if (
                cls._normalizar_nome(
                    professor_repositorio
                )
                != nome_procurado
            ):
                continue

            for regra in regras:

                if (
                    regra.get("tipo")
                    != "disponibilidade"
                ):
                    continue

                encontrou_disponibilidade = True

                horarios_regra = regra.get(
                    "horarios"
                )

                if horarios_regra is None:
                    return (
                        False,
                        "Regra de disponibilidade "
                        "sem horários",
                    )

                horarios_permitidos = {
                    (
                        AplicadorRestricoesEscola
                        .normalizar_dia(
                            dia_regra
                        ),
                        int(aula_regra),
                    )
                    for dia_regra, aula_regra
                    in horarios_regra
                }

                if (
                    dia_normalizado,
                    int(aula),
                ) not in horarios_permitidos:
                    return (
                        False,
                        "Horário fora da "
                        "disponibilidade",
                    )

        if not encontrou_disponibilidade:
            return True, None

        return True, None

    @classmethod
    def validar_troca(
        cls,
        grades,
        lotacoes,
        turma,
        movimento,
        destino,
    ) -> bool:
        """
        Retorna True quando a troca pode seguir
        para a simulação e validação completa.

        Cada candidato analisado gera exatamente
        um registro na auditoria.
        """

        if not grades:
            return cls._reprovar("Grades ausentes")

        if not lotacoes:
            return cls._reprovar("Lotações ausentes")

        if turma not in grades:
            return cls._reprovar("Turma não encontrada")

        if movimento is None:
            return cls._reprovar("Movimento ausente")

        if destino is None:
            return cls._reprovar("Destino ausente")

        try:
            (
                turma_movimento,
                dia_origem,
                _,
                aula_origem,
                _,
            ) = movimento

            (
                dia_destino,
                aula_destino,
                professor_destino,
            ) = destino

        except (TypeError, ValueError):
            return cls._reprovar("Formato do movimento inválido")

        if turma_movimento != turma:
            return cls._reprovar("Turma do movimento divergente")

        professor_origem = grades.get(turma, {}).get(dia_origem, {}).get(aula_origem)

        if professor_origem is None:
            return cls._reprovar("Professor da origem não encontrado")

        if professor_destino is None:
            return cls._reprovar("Professor do destino não encontrado")

        # O professor da origem será colocado
        # no horário do destino.
        (
            origem_disponivel,
            motivo_origem,
        ) = cls._validar_disponibilidade(
            lotacoes=lotacoes,
            professor=professor_origem,
            dia=dia_destino,
            aula=aula_destino,
        )

        if not origem_disponivel:
            return cls._reprovar(
                "Origem: "
                f"{motivo_origem}"
            )

        # O professor do destino será colocado
        # no horário da origem.
        (
            destino_disponivel,
            motivo_destino,
        ) = cls._validar_disponibilidade(
            lotacoes=lotacoes,
            professor=professor_destino,
            dia=dia_origem,
            aula=aula_origem,
        )

        if not destino_disponivel:
            return cls._reprovar(
                "Destino: "
                f"{motivo_destino}"
            )
        # Verifica choque do professor da origem
        # no horário do destino.
        if cls._professor_ocupado(
            grades=grades,
            professor=professor_origem,
            dia=dia_destino,
            aula=aula_destino,
            turma_ignorada=turma,
        ):
            return cls._reprovar("Conflito do professor da origem")

        # Verifica choque do professor do destino
        # no horário da origem.
        if cls._professor_ocupado(
            grades=grades,
            professor=professor_destino,
            dia=dia_origem,
            aula=aula_origem,
            turma_ignorada=turma,
        ):
            return cls._reprovar("Conflito do professor do destino")

        return cls._aprovar()

    @classmethod
    def _localizar_professor_cadastrado(
        cls,
        nome_professor: str,
    ):
        """
        Localiza o cadastro do professor pelo nome
        utilizado na grade ou pelo nome completo.
        """

        nome_procurado = cls._normalizar_nome(nome_professor)

        repositorio = ProfessorRepository()

        for professor in repositorio.listar(apenas_ativos=True):
            nome_horario = cls._normalizar_nome(professor.nome_horario)

            nome_completo = cls._normalizar_nome(professor.nome)

            if nome_procurado in {
                nome_horario,
                nome_completo,
            }:
                return professor

        return None

    @staticmethod
    def _contar_aulas_professor_no_dia(
        grades,
        professor: str,
        dia: str,
    ) -> int:
        """
        Conta as aulas do professor em todas as
        turmas no dia informado.
        """

        quantidade = 0

        for grade_turma in grades.values():

            aulas_dia = grade_turma.get(
                dia,
                {},
            )

            for professor_horario in aulas_dia.values():
                if professor_horario == professor:
                    quantidade += 1

        return quantidade

    @classmethod
    def _validar_maximo_diario_troca(
        cls,
        grades,
        professor_origem: str,
        professor_destino: str,
        dia_origem: str,
        dia_destino: str,
    ) -> bool:
        """
        Verifica se a troca ultrapassará o máximo
        diário de algum dos professores.
        """

        cadastro_origem = cls._localizar_professor_cadastrado(professor_origem)

        cadastro_destino = cls._localizar_professor_cadastrado(professor_destino)

        if cadastro_origem is None:
            return False

        if cadastro_destino is None:
            return False

        # Quando a troca ocorre no mesmo dia,
        # cada professor perde uma aula e recebe outra.
        # Portanto, a quantidade diária não muda.
        if dia_origem == dia_destino:
            return True

        aulas_origem_no_destino = cls._contar_aulas_professor_no_dia(
            grades=grades,
            professor=professor_origem,
            dia=dia_destino,
        )

        aulas_destino_na_origem = cls._contar_aulas_professor_no_dia(
            grades=grades,
            professor=professor_destino,
            dia=dia_origem,
        )

        # O professor da origem receberá uma aula
        # no dia do destino.
        if aulas_origem_no_destino + 1 > cadastro_origem.max_aulas_dia:
            return False

        # O professor do destino receberá uma aula
        # no dia da origem.
        if aulas_destino_na_origem + 1 > cadastro_destino.max_aulas_dia:
            return False

        return True
