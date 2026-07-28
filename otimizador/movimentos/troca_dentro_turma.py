"""
Movimentos utilizados pela Busca Local.
"""
from copy import deepcopy
from solver.validador_escola import (
    ValidadorEscola,
)
from otimizador.avaliador_movimentos import (
    AvaliadorMovimentos,
)
from solver.avaliador.escola import (
    AvaliadorEscola,
)
from solver.pre_validador_movimentos import (
    PreValidadorMovimentos,
)
from otimizador.candidatos import (
    ClassificadorCandidatos,
)
from otimizador.disponibilidade import (
    IndiceDisponibilidade,
)

class Movimento:
    """
    Classe base para qualquer movimento.
    """

    def aplicar(self, grades):
        return deepcopy(grades)


class MovimentoNulo(Movimento):
    """
    Movimento que não altera a grade.
    """

    def aplicar(self, grades):
        return deepcopy(grades)


class MovimentoTrocaDentroTurma(Movimento):
    """
    Estrutura para movimentos realizados
    somente dentro da mesma turma.

    O objetivo será reduzir interrupções
    nos blocos de aulas dos professores.
    """

    def __init__(self) -> None:
        """
        Inicializa o índice de disponibilidade.
        """

        self._indice_disponibilidade = (
            IndiceDisponibilidade()
        )
        self._indice_disponibilidade.carregar()

    def localizar_aulas_turma(
        self,
        grades,
    ):
        """
        Organiza todas as posições por turma.
        """

        aulas_turma = {}

        for turma, dias in grades.items():

            aulas_turma[turma] = []

            for dia, aulas in dias.items():

                for aula, professor in aulas.items():

                    aulas_turma[turma].append(
                        (
                            dia,
                            aula,
                            professor,
                        )
                    )

        return aulas_turma

    def imprimir_resumo(
        self,
        aulas_turma,
    ):
        """
        Exibe a quantidade de posições
        encontradas em cada turma.
        """

        print()
        print("=" * 60)
        print("MOVIMENTO - TROCA DENTRO DA TURMA")
        print("=" * 60)

        for turma in sorted(aulas_turma):

            print(f"{turma:5} " f"{len(aulas_turma[turma])} posições")

        print("=" * 60)

    def localizar_interrupcoes(
        self,
        aulas_turma,
    ):
        """
        Localiza todos os padrões A-B-A dentro
        da mesma turma e do mesmo dia.

        Retorna uma lista contendo:

        (
            turma,
            dia,
            aula1,
            aula2,
            aula3,
        )
        """

        DIAS = [
            "SEG",
            "TER",
            "QUA",
            "QUI",
            "SEX",
        ]

        interrupcoes = []

        for turma in sorted(aulas_turma):

            aulas = aulas_turma[turma]

            for dia in DIAS:

                aulas_dia = [
                    registro
                    for registro in aulas
                    if registro[0] == dia
                ]

                aulas_dia.sort(
                    key=lambda registro: registro[1]
                )

                if len(aulas_dia) < 3:
                    continue

                for indice in range(
                    len(aulas_dia) - 2
                ):

                    _, aula1, professor1 = (
                        aulas_dia[indice]
                    )

                    _, aula2, professor2 = (
                        aulas_dia[indice + 1]
                    )

                    _, aula3, professor3 = (
                        aulas_dia[indice + 2]
                    )

                    if (
                        professor1 == professor3
                        and professor1 != professor2
                    ):

                        interrupcoes.append(
                            (
                                turma,
                                dia,
                                aula1,
                                aula2,
                                aula3,
                            )
                        )

                        print()
                        print("=" * 60)
                        print("INTERRUPÇÃO ENCONTRADA")
                        print("=" * 60)

                        print(
                            f"Turma: {turma}"
                        )

                        print(
                            f"Dia: {dia}"
                        )

                        print(
                            "Professor interrompido: "
                            f"{professor1}"
                        )

                        print(
                            "Professor intermediário: "
                            f"{professor2}"
                        )

                        print(
                            "Aulas: "
                            f"{aula1}-{aula2}-{aula3}"
                        )

                        print("=" * 60)

        print()
        print("=" * 60)
        print(
            "Total de interrupções encontradas: "
            f"{len(interrupcoes)}"
        )
        print("=" * 60)

        return interrupcoes

    def localizar_destinos(
        self,
        aulas_turma,
        movimento,
    ):
        """
        Localiza posições candidatas para troca
        dentro da mesma turma.

        Ignora:
        - a posição original;
        - aulas do professor intermediário;
        - aulas do professor interrompido.
        """

        if movimento is None:
            return []

        turma, dia, aula1, aula2, aula3 = movimento

        aulas = aulas_turma[turma]

        professor_intermediario = None
        professor_interrompido = None

        for d, a, professor in aulas:

            if d == dia and a == aula2:
                professor_intermediario = professor

            if d == dia and a == aula1:
                professor_interrompido = professor

        if professor_intermediario is None:
            return []

        if professor_interrompido is None:
            return []

        destinos = []

        for d, a, professor in aulas:

            # Ignora a própria posição de origem.
            if d == dia and a == aula2:
                continue

            # Trocar com outra aula do mesmo professor
            # não alteraria a grade.
            if professor == professor_intermediario:
                continue

            # Ignora, por enquanto, aulas do professor
            # que está sendo interrompido.
            if professor == professor_interrompido:
                continue

            destinos.append(
                (
                    d,
                    a,
                    professor,
                )
            )

        print()
        print("=" * 60)
        print("CANDIDATOS PARA TROCA")
        print("=" * 60)
        print(f"Turma: {turma}")
        print(
            "Origem: "
            f"{dia} Aula {aula2} "
            f"-> {professor_intermediario}"
        )
        print(
            "Professor interrompido: "
            f"{professor_interrompido}"
        )
        print("-" * 60)

        if not destinos:
            print(
                "Nenhum candidato encontrado."
            )
        else:
            for d, a, professor in destinos:

                print(
                    f"{d}  Aula {a} "
                    f"-> {professor}"
                )

        print("=" * 60)

        return destinos

    def filtrar_candidatos(
        self,
        grades,
        lotacoes,
        aulas_turma,
        turma,
        movimento,
        destinos,
    ):
        """
        Remove candidatos inviáveis antes da
        validação completa da escola.
        """

        candidatos = []

        total_possiveis = len(destinos)
        descartados_estrutura = 0
        descartados_disponibilidade = 0
        descartados_pre_validacao = 0

        if movimento is None:
            return candidatos

        (
            _,
            dia_origem,
            _,
            aula_origem,
            _,
        ) = movimento

        professor_origem = (
            grades[turma][dia_origem][aula_origem]
        )

        for destino in destinos:

            if not self._validar_destino(
                aulas_turma,
                turma,
                movimento,
                destino,
            ):
                descartados_estrutura += 1
                continue

            (
                dia_destino,
                aula_destino,
                professor_destino,
            ) = destino

            origem_pode_ir_ao_destino = (
                self._indice_disponibilidade.pode_lecionar(
                    professor=professor_origem,
                    dia=dia_destino,
                    aula=aula_destino,
                )
            )

            destino_pode_ir_a_origem = (
                self._indice_disponibilidade.pode_lecionar(
                    professor=professor_destino,
                    dia=dia_origem,
                    aula=aula_origem,
                )
            )

            if not (
                origem_pode_ir_ao_destino
                and destino_pode_ir_a_origem
            ):
                descartados_disponibilidade += 1
                continue

            if not PreValidadorMovimentos.validar_troca(
                grades=grades,
                lotacoes=lotacoes,
                turma=turma,
                movimento=movimento,
                destino=destino,
            ):
                descartados_pre_validacao += 1
                continue

            candidatos.append(destino)

        print()
        print("=" * 60)
        print("GERAÇÃO INTELIGENTE DE CANDIDATOS")
        print("=" * 60)
        print(
            f"Possíveis................"
            f"{total_possiveis}"
        )
        print(
            f"Descartados por estrutura"
            f".....{descartados_estrutura}"
        )
        print(
            f"Descartados por disponibilidade"
            f"...{descartados_disponibilidade}"
        )
        print(
            f"Descartados pela pré-validação"
            f".....{descartados_pre_validacao}"
        )
        print(
            f"Gerados.................."
            f"{len(candidatos)}"
        )
        print("=" * 60)

        print()
        print("=" * 60)
        print("CANDIDATOS APÓS FILTRO")
        print("=" * 60)

        if not candidatos:
            print(
                "Nenhum candidato aprovado "
                "pela geração inteligente."
            )
        else:
            for dia, aula, professor in candidatos:
                print(
                    f"{dia} Aula {aula} -> {professor}"
                )

        print("=" * 60)

        candidatos = ClassificadorCandidatos.ordenar(
            candidatos=candidatos,
            movimento=movimento,
            grades=grades,
            turma=turma,
        )

        return candidatos

    def _validar_destino(
        self,
        aulas_turma,
        turma,
        movimento,
        destino,
    ):
        """
        Faz uma pré-validação rápida de um destino
        antes da validação completa da escola.
        """

        if movimento is None or destino is None:
            return False

        _, dia_origem, _, aula_origem, _ = movimento
        dia_destino, aula_destino, professor_destino = destino

        # Não permite trocar a aula por ela mesma.
        if dia_destino == dia_origem and aula_destino == aula_origem:
            return False

        aulas = aulas_turma[turma]

        mapa = {(dia, aula): professor for dia, aula, professor in aulas}

        professor_anterior = mapa.get((dia_destino, aula_destino - 1))

        professor_posterior = mapa.get((dia_destino, aula_destino + 1))

        # Evita desmontar blocos já consolidados.
        if (
            professor_anterior == professor_destino
            or professor_posterior == professor_destino
        ):
            return False

        return True

    def trocar_posicoes(
        self,
        grades,
        movimento,
        destino,
    ):
        """
        Realiza uma troca em uma cópia da grade.

        Confirma que o professor informado no destino
        corresponde ao professor presente na grade.
        """

        from copy import deepcopy

        if movimento is None:
            return deepcopy(grades)

        if destino is None:
            return deepcopy(grades)

        (
            turma,
            dia_origem,
            _,
            aula_origem,
            _,
        ) = movimento

        (
            dia_destino,
            aula_destino,
            professor_destino_informado,
        ) = destino

        nova_grade = deepcopy(grades)

        professor_origem = (
            nova_grade
            .get(turma, {})
            .get(dia_origem, {})
            .get(aula_origem)
        )

        professor_destino_real = (
            nova_grade
            .get(turma, {})
            .get(dia_destino, {})
            .get(aula_destino)
        )

        if professor_origem is None:
            raise ValueError(
                "Professor da origem não encontrado: "
                f"{turma}, {dia_origem}, aula {aula_origem}."
            )

        if professor_destino_real is None:
            raise ValueError(
                "Professor do destino não encontrado: "
                f"{turma}, {dia_destino}, aula {aula_destino}."
            )

        if professor_destino_informado != professor_destino_real:
            raise ValueError(
                "Destino desatualizado ou inconsistente. "
                f"Professor informado: {professor_destino_informado}. "
                f"Professor presente na grade: {professor_destino_real}. "
                f"Posição: {turma}, {dia_destino}, "
                f"aula {aula_destino}."
            )

        nova_grade[turma][dia_origem][aula_origem] = (
            professor_destino_real
        )

        nova_grade[turma][dia_destino][aula_destino] = (
            professor_origem
        )

        print()
        print("=" * 60)
        print("SIMULAÇÃO DA TROCA")
        print("=" * 60)

        print(
            f"Origem : {dia_origem} "
            f"Aula {aula_origem}"
        )
        print(
            f"Professor: {professor_origem}"
        )

        print()

        print(
            f"Destino: {dia_destino} "
            f"Aula {aula_destino}"
        )
        print(
            f"Professor: {professor_destino_real}"
        )

        print()
        print("Após a troca:")

        print(
            f"{dia_origem} Aula {aula_origem} -> "
            f"{nova_grade[turma][dia_origem][aula_origem]}"
        )

        print(
            f"{dia_destino} Aula {aula_destino} -> "
            f"{nova_grade[turma][dia_destino][aula_destino]}"
        )

        print("=" * 60)

        return nova_grade

    def aplicar(
        self,
        grades,
        lotacoes,
    ):
        """
        Procura a primeira troca válida que
        melhora a pontuação da grade.
        """

        aulas_turma = self.localizar_aulas_turma(
            grades
        )

        self.imprimir_resumo(
            aulas_turma
        )

        interrupcoes = self.localizar_interrupcoes(
            aulas_turma,
        )

        if not interrupcoes:
            return deepcopy(grades)

        melhor_grade = deepcopy(grades)

        melhor_pontuacao = (
            AvaliadorMovimentos.calcular_pontuacao(
                grades
            )
        )

        print()
        print("=" * 60)
        print("BUSCA LOCAL GLOBAL")
        print("=" * 60)
        print(
            f"Pontuação inicial: {melhor_pontuacao}"
        )
        print(
            f"Interrupções encontradas: "
            f"{len(interrupcoes)}"
        )
        print("=" * 60)

        for numero_movimento, movimento in enumerate(
            interrupcoes,
            start=1,
        ):

            turma = movimento[0]

            print()
            print("=" * 60)
            print(
                f"INTERRUPÇÃO "
                f"{numero_movimento}/"
                f"{len(interrupcoes)}"
            )
            print("=" * 60)

            destinos = self.localizar_destinos(
                aulas_turma,
                movimento,
            )

            destinos = self.filtrar_candidatos(
                grades,
                lotacoes,
                aulas_turma,
                turma,
                movimento,
                destinos,
            )

            if not destinos:
                continue

            for destino in destinos:

                nova_grade = self.trocar_posicoes(
                    grades,
                    movimento,
                    destino,
                )

                validador = ValidadorEscola(
                    grades=nova_grade,
                    lotacoes=lotacoes,
                )

                resultado = validador.executar()

                if not resultado:

                    print()
                    print("=" * 70)
                    print("VALIDAÇÃO REPROVADA")
                    print("=" * 70)

                    for erro in validador.erros:
                        print(erro)

                    print("=" * 70)

                    continue

                pontuacao = (
                    AvaliadorMovimentos.calcular_pontuacao(
                        nova_grade
                    )
                )

                antes = AvaliadorEscola(
                    grades
                )

                depois = AvaliadorEscola(
                    nova_grade
                )

                print()
                print("-" * 60)
                print("COMPARAÇÃO DOS INDICADORES")
                print("-" * 60)

                print(
                    f"Aulas isoladas : "
                    f"{antes.total_aulas_isoladas()} -> "
                    f"{depois.total_aulas_isoladas()}"
                )

                print(
                    f"Interrupções   : "
                    f"{antes.total_interrupcoes()} -> "
                    f"{depois.total_interrupcoes()}"
                )

                print(
                    f"Trocas         : "
                    f"{antes.total_trocas_professor()} -> "
                    f"{depois.total_trocas_professor()}"
                )

                print(
                    f"Pontuação      : "
                    f"{melhor_pontuacao} -> "
                    f"{pontuacao}"
                )

                print("-" * 60)

                print(
                    f"Pontuação: "
                    f"{melhor_pontuacao} -> "
                    f"{pontuacao}"
                )

                if pontuacao < melhor_pontuacao:

                    dia, aula, professor = destino

                    print()
                    print(
                        ">>> MELHORIA ENCONTRADA <<<"
                    )

                    print(
                        f"Turma: {turma}"
                    )

                    print(
                        f"Destino: {dia} "
                        f"Aula {aula}"
                    )

                    print(
                        f"Professor: {professor}"
                    )

                    print(
                        f"Pontuação: "
                        f"{melhor_pontuacao} -> "
                        f"{pontuacao}"
                    )

                    return nova_grade

        print()
        print("=" * 60)
        print(
            "NENHUMA MELHORIA ENCONTRADA"
        )
        print("=" * 60)

        return melhor_grade

"""
Movimentos utilizados pela Busca Local.
"""
from copy import deepcopy
from solver.validador_escola import (
    ValidadorEscola,
)
from otimizador.avaliador_movimentos import (
    AvaliadorMovimentos,
)
from solver.avaliador.escola import (
    AvaliadorEscola,
)
from solver.pre_validador_movimentos import (
    PreValidadorMovimentos,
)
from otimizador.candidatos import (
    ClassificadorCandidatos,
)
from otimizador.disponibilidade import (
    IndiceDisponibilidade,
)

class Movimento:
    """
    Classe base para qualquer movimento.
    """

    def aplicar(self, grades):
        return deepcopy(grades)


class MovimentoNulo(Movimento):
    """
    Movimento que não altera a grade.
    """

    def aplicar(self, grades):
        return deepcopy(grades)


class MovimentoTrocaDentroTurma(Movimento):
    """
    Estrutura para movimentos realizados
    somente dentro da mesma turma.

    O objetivo será reduzir interrupções
    nos blocos de aulas dos professores.
    """

    def __init__(self) -> None:
        """
        Inicializa o índice de disponibilidade.
        """

        self._indice_disponibilidade = (
            IndiceDisponibilidade()
        )
        self._indice_disponibilidade.carregar()

    


    def localizar_aulas_turma(
        self,
        grades,
    ):
        """
        Organiza todas as posições por turma.
        """

        aulas_turma = {}

        for turma, dias in grades.items():

            aulas_turma[turma] = []

            for dia, aulas in dias.items():

                for aula, professor in aulas.items():

                    aulas_turma[turma].append(
                        (
                            dia,
                            aula,
                            professor,
                        )
                    )

        return aulas_turma

    def imprimir_resumo(
        self,
        aulas_turma,
    ):
        """
        Exibe a quantidade de posições
        encontradas em cada turma.
        """

        print()
        print("=" * 60)
        print("MOVIMENTO - TROCA DENTRO DA TURMA")
        print("=" * 60)

        for turma in sorted(aulas_turma):

            print(f"{turma:5} " f"{len(aulas_turma[turma])} posições")

        print("=" * 60)

    def localizar_interrupcoes(
        self,
        aulas_turma,
    ):
        """
        Localiza todos os padrões A-B-A dentro
        da mesma turma e do mesmo dia.

        Retorna uma lista contendo:

        (
            turma,
            dia,
            aula1,
            aula2,
            aula3,
        )
        """

        DIAS = [
            "SEG",
            "TER",
            "QUA",
            "QUI",
            "SEX",
        ]

        interrupcoes = []

        for turma in sorted(aulas_turma):

            aulas = aulas_turma[turma]

            for dia in DIAS:

                aulas_dia = [
                    registro
                    for registro in aulas
                    if registro[0] == dia
                ]

                aulas_dia.sort(
                    key=lambda registro: registro[1]
                )

                if len(aulas_dia) < 3:
                    continue

                for indice in range(
                    len(aulas_dia) - 2
                ):

                    _, aula1, professor1 = (
                        aulas_dia[indice]
                    )

                    _, aula2, professor2 = (
                        aulas_dia[indice + 1]
                    )

                    _, aula3, professor3 = (
                        aulas_dia[indice + 2]
                    )

                    if (
                        professor1 == professor3
                        and professor1 != professor2
                    ):

                        interrupcoes.append(
                            (
                                turma,
                                dia,
                                aula1,
                                aula2,
                                aula3,
                            )
                        )

                        print()
                        print("=" * 60)
                        print("INTERRUPÇÃO ENCONTRADA")
                        print("=" * 60)

                        print(
                            f"Turma: {turma}"
                        )

                        print(
                            f"Dia: {dia}"
                        )

                        print(
                            "Professor interrompido: "
                            f"{professor1}"
                        )

                        print(
                            "Professor intermediário: "
                            f"{professor2}"
                        )

                        print(
                            "Aulas: "
                            f"{aula1}-{aula2}-{aula3}"
                        )

                        print("=" * 60)

        print()
        print("=" * 60)
        print(
            "Total de interrupções encontradas: "
            f"{len(interrupcoes)}"
        )
        print("=" * 60)

        return interrupcoes

    def localizar_destinos(
        self,
        aulas_turma,
        movimento,
    ):
        """
        Localiza posições candidatas para troca
        dentro da mesma turma.

        Ignora:
        - a posição original;
        - aulas do professor intermediário;
        - aulas do professor interrompido.
        """

        if movimento is None:
            return []

        turma, dia, aula1, aula2, aula3 = movimento

        aulas = aulas_turma[turma]

        professor_intermediario = None
        professor_interrompido = None

        for d, a, professor in aulas:

            if d == dia and a == aula2:
                professor_intermediario = professor

            if d == dia and a == aula1:
                professor_interrompido = professor

        if professor_intermediario is None:
            return []

        if professor_interrompido is None:
            return []

        destinos = []

        for d, a, professor in aulas:

            # Ignora a própria posição de origem.
            if d == dia and a == aula2:
                continue

            # Trocar com outra aula do mesmo professor
            # não alteraria a grade.
            if professor == professor_intermediario:
                continue

            # Ignora, por enquanto, aulas do professor
            # que está sendo interrompido.
            if professor == professor_interrompido:
                continue

            destinos.append(
                (
                    d,
                    a,
                    professor,
                )
            )

        print()
        print("=" * 60)
        print("CANDIDATOS PARA TROCA")
        print("=" * 60)
        print(f"Turma: {turma}")
        print(
            "Origem: "
            f"{dia} Aula {aula2} "
            f"-> {professor_intermediario}"
        )
        print(
            "Professor interrompido: "
            f"{professor_interrompido}"
        )
        print("-" * 60)

        if not destinos:
            print(
                "Nenhum candidato encontrado."
            )
        else:
            for d, a, professor in destinos:

                print(
                    f"{d}  Aula {a} "
                    f"-> {professor}"
                )

        print("=" * 60)

        return destinos

    def filtrar_candidatos(
        self,
        grades,
        lotacoes,
        aulas_turma,
        turma,
        movimento,
        destinos,
    ):
        """
        Remove candidatos inviáveis antes da
        validação completa da escola.
        """

        candidatos = []

        total_possiveis = len(destinos)
        descartados_estrutura = 0
        descartados_disponibilidade = 0
        descartados_pre_validacao = 0

        if movimento is None:
            return candidatos

        (
            _,
            dia_origem,
            _,
            aula_origem,
            _,
        ) = movimento

        professor_origem = (
            grades[turma][dia_origem][aula_origem]
        )

        for destino in destinos:

            if not self._validar_destino(
                aulas_turma,
                turma,
                movimento,
                destino,
            ):
                descartados_estrutura += 1
                continue

            (
                dia_destino,
                aula_destino,
                professor_destino,
            ) = destino

            professor_destino_real = (
                grades
                .get(turma, {})
                .get(dia_destino, {})
                .get(aula_destino)
            )

            if professor_destino_real != professor_destino:
                print(
                    "DESTINO INCONSISTENTE:",
                    turma,
                    dia_destino,
                    aula_destino,
                    "informado=",
                    professor_destino,
                    "real=",
                    professor_destino_real,
                )

                descartados_estrutura += 1
                continue

            origem_pode_ir_ao_destino = (
                self._indice_disponibilidade.pode_lecionar(
                    professor=professor_origem,
                    dia=dia_destino,
                    aula=aula_destino,
                )
            )

            destino_pode_ir_a_origem = (
                self._indice_disponibilidade.pode_lecionar(
                    professor=professor_destino,
                    dia=dia_origem,
                    aula=aula_origem,
                )
            )

            if not (
                origem_pode_ir_ao_destino
                and destino_pode_ir_a_origem
            ):
                descartados_disponibilidade += 1
                continue

            if not PreValidadorMovimentos.validar_troca(
                grades=grades,
                lotacoes=lotacoes,
                turma=turma,
                movimento=movimento,
                destino=destino,
            ):
                descartados_pre_validacao += 1
                continue

            candidatos.append(destino)

        print()
        print("=" * 60)
        print("GERAÇÃO INTELIGENTE DE CANDIDATOS")
        print("=" * 60)
        print(
            f"Possíveis................"
            f"{total_possiveis}"
        )
        print(
            f"Descartados por estrutura"
            f".....{descartados_estrutura}"
        )
        print(
            f"Descartados por disponibilidade"
            f"...{descartados_disponibilidade}"
        )
        print(
            f"Descartados pela pré-validação"
            f".....{descartados_pre_validacao}"
        )
        print(
            f"Gerados.................."
            f"{len(candidatos)}"
        )
        print("=" * 60)

        print()
        print("=" * 60)
        print("CANDIDATOS APÓS FILTRO")
        print("=" * 60)

        if not candidatos:
            print(
                "Nenhum candidato aprovado "
                "pela geração inteligente."
            )
        else:
            for dia, aula, professor in candidatos:
                print(
                    f"{dia} Aula {aula} -> {professor}"
                )

        print("=" * 60)

        candidatos = ClassificadorCandidatos.ordenar(
            candidatos=candidatos,
            movimento=movimento,
            grades=grades,
            turma=turma,
        )

        return candidatos

    def _validar_destino(
        self,
        aulas_turma,
        turma,
        movimento,
        destino,
    ):
        """
        Faz uma pré-validação rápida de um destino
        antes da validação completa da escola.
        """

        if movimento is None or destino is None:
            return False

        _, dia_origem, _, aula_origem, _ = movimento
        dia_destino, aula_destino, professor_destino = destino

        # Não permite trocar a aula por ela mesma.
        if dia_destino == dia_origem and aula_destino == aula_origem:
            return False

        aulas = aulas_turma[turma]

        mapa = {(dia, aula): professor for dia, aula, professor in aulas}

        professor_anterior = mapa.get((dia_destino, aula_destino - 1))

        professor_posterior = mapa.get((dia_destino, aula_destino + 1))

        # Evita desmontar blocos já consolidados.
        if (
            professor_anterior == professor_destino
            or professor_posterior == professor_destino
        ):
            return False

        return True

    def trocar_posicoes(
        self,
        grades,
        movimento,
        destino,
    ):
        """
        Realiza uma troca em uma cópia da grade.

        Nesta etapa ainda não há validação.
        """

        from copy import deepcopy

        if movimento is None:
            return deepcopy(grades)

        if destino is None:
            return deepcopy(grades)

        turma, dia, aula1, aula2, aula3 = movimento

        dia_destino, aula_destino, _ = destino

        nova_grade = deepcopy(grades)

        professor_origem = (
            nova_grade[turma][dia][aula2]
        )

        professor_destino = (
            nova_grade[turma][dia_destino][aula_destino]
        )

        nova_grade[turma][dia][aula2] = professor_destino

        nova_grade[turma][dia_destino][aula_destino] = professor_origem

        print()
        print("=" * 60)
        print("SIMULAÇÃO DA TROCA")
        print("=" * 60)

        print(
            f"Origem : {dia} Aula {aula2}"
        )
        print(
            f"Professor: {professor_origem}"
        )

        print()

        print(
            f"Destino: {dia_destino} Aula {aula_destino}"
        )
        print(
            f"Professor: {professor_destino}"
        )

        print()

        print("Após a troca:")

        print(
            f"{dia} Aula {aula2} -> "
            f"{nova_grade[turma][dia][aula2]}"
        )

        print(
            f"{dia_destino} Aula {aula_destino} -> "
            f"{nova_grade[turma][dia_destino][aula_destino]}"
        )

        print("=" * 60)

        return nova_grade

    def aplicar(
        self,
        grades,
        lotacoes,
    ):
        """
        Procura a primeira troca válida que
        melhora a pontuação da grade.
        """

        aulas_turma = self.localizar_aulas_turma(
            grades
        )

        self.imprimir_resumo(
            aulas_turma
        )

        interrupcoes = self.localizar_interrupcoes(
            aulas_turma,
        )

        if not interrupcoes:
            return deepcopy(grades)

        melhor_grade = deepcopy(grades)

        melhor_pontuacao = (
            AvaliadorMovimentos.calcular_pontuacao(
                grades
            )
        )

        print()
        print("=" * 60)
        print("BUSCA LOCAL GLOBAL")
        print("=" * 60)
        print(
            f"Pontuação inicial: {melhor_pontuacao}"
        )
        print(
            f"Interrupções encontradas: "
            f"{len(interrupcoes)}"
        )
        print("=" * 60)

        for numero_movimento, movimento in enumerate(
            interrupcoes,
            start=1,
        ):

            turma = movimento[0]

            print()
            print("=" * 60)
            print(
                f"INTERRUPÇÃO "
                f"{numero_movimento}/"
                f"{len(interrupcoes)}"
            )
            print("=" * 60)

            destinos = self.localizar_destinos(
                aulas_turma,
                movimento,
            )

            destinos = self.filtrar_candidatos(
                grades,
                lotacoes,
                aulas_turma,
                turma,
                movimento,
                destinos,
            )

            if not destinos:
                continue

            for destino in destinos:

                nova_grade = self.trocar_posicoes(
                    grades,
                    movimento,
                    destino,
                )

                validador = ValidadorEscola(
                    grades=nova_grade,
                    lotacoes=lotacoes,
                )

                resultado = validador.executar()

                if not resultado:

                    print()
                    print("=" * 70)
                    print("VALIDAÇÃO REPROVADA")
                    print("=" * 70)

                    for erro in validador.erros:
                        print(erro)

                    print("=" * 70)

                    continue

                pontuacao = (
                    AvaliadorMovimentos.calcular_pontuacao(
                        nova_grade
                    )
                )

                antes = AvaliadorEscola(
                    grades
                )

                depois = AvaliadorEscola(
                    nova_grade
                )

                print()
                print("-" * 60)
                print("COMPARAÇÃO DOS INDICADORES")
                print("-" * 60)

                print(
                    f"Aulas isoladas : "
                    f"{antes.total_aulas_isoladas()} -> "
                    f"{depois.total_aulas_isoladas()}"
                )

                print(
                    f"Interrupções   : "
                    f"{antes.total_interrupcoes()} -> "
                    f"{depois.total_interrupcoes()}"
                )

                print(
                    f"Trocas         : "
                    f"{antes.total_trocas_professor()} -> "
                    f"{depois.total_trocas_professor()}"
                )

                print(
                    f"Pontuação      : "
                    f"{melhor_pontuacao} -> "
                    f"{pontuacao}"
                )

                print("-" * 60)

                print(
                    f"Pontuação: "
                    f"{melhor_pontuacao} -> "
                    f"{pontuacao}"
                )

                if pontuacao < melhor_pontuacao:

                    dia, aula, professor = destino

                    print()
                    print(
                        ">>> MELHORIA ENCONTRADA <<<"
                    )

                    print(
                        f"Turma: {turma}"
                    )

                    print(
                        f"Destino: {dia} "
                        f"Aula {aula}"
                    )

                    print(
                        f"Professor: {professor}"
                    )

                    print(
                        f"Pontuação: "
                        f"{melhor_pontuacao} -> "
                        f"{pontuacao}"
                    )

                    return nova_grade

        print()
        print("=" * 60)
        print(
            "NENHUMA MELHORIA ENCONTRADA"
        )
        print("=" * 60)

        return melhor_grade
