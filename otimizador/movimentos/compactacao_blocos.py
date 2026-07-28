"""
Movimento de compactação de blocos.
"""

from copy import deepcopy

from otimizador.avaliador_movimentos import (
    AvaliadorMovimentos,
)

from solver.validador_escola import (
    ValidadorEscola,
)

class MovimentoCompactacaoBlocos:
    """
    Operador responsável por localizar padrões
    de aulas que podem ser compactados.
    """

    DIAS = [
        "SEG",
        "TER",
        "QUA",
        "QUI",
        "SEX",
    ]

    def localizar_aulas_turma(
        self,
        grades,
    ):
        """
        Organiza todas as posições da grade
        separadas por turma.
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

    def localizar_candidatos(
        self,
        grades,
    ):
        """
        Localiza professores com aulas separadas
        por uma ou mais aulas na mesma turma e dia.

        Estrutura esperada:

        grades[turma][dia][aula] = professor
        """

        candidatos = []

        for turma in sorted(grades):

            grade_turma = grades[turma]

            for dia in self.DIAS:

                aulas_dia = grade_turma.get(
                    dia,
                    {},
                )

                posicoes_professor = {}

                for aula, professor in sorted(
                    aulas_dia.items()
                ):

                    posicoes_professor.setdefault(
                        professor,
                        [],
                    ).append(aula)

                for professor, posicoes in (
                    posicoes_professor.items()
                ):

                    if len(posicoes) < 2:
                        continue

                    for indice in range(
                        len(posicoes) - 1
                    ):

                        aula_inicial = (
                            posicoes[indice]
                        )

                        aula_final = (
                            posicoes[indice + 1]
                        )

                        distancia = (
                            aula_final - aula_inicial
                        )

                        if distancia <= 1:
                            continue

                        candidatos.append(
                            {
                                "turma": turma,
                                "dia": dia,
                                "professor": professor,
                                "aula_inicial": aula_inicial,
                                "aula_final": aula_final,
                            }
                        )

        return candidatos

    def gerar_destinos(
        self,
        grades,
        candidato,
    ):
        """
        Gera os possíveis destinos para
        compactação do bloco.

        Considera somente os vizinhos imediatos
        externos ao bloco e ignora posições que
        já pertencem ao professor que será
        compactado.
        """

        (
            turma,
            dia,
            professor,
            aula_inicial,
            aula_final,
        ) = candidato

        destinos = []

        aulas_dia = grades[turma][dia]

        # Posição imediatamente anterior ao bloco.
        aula_anterior = aula_inicial - 1

        if aula_anterior in aulas_dia:

            professor_anterior = (
                aulas_dia[aula_anterior]
            )

            if professor_anterior != professor:

                destinos.append(
                    (
                        dia,
                        aula_anterior,
                        professor_anterior,
                    )
                )

        # Posição imediatamente posterior ao bloco.
        aula_posterior = aula_final + 1

        if aula_posterior in aulas_dia:

            professor_posterior = (
                aulas_dia[aula_posterior]
            )

            if professor_posterior != professor:

                destinos.append(
                    (
                        dia,
                        aula_posterior,
                        professor_posterior,
                    )
                )

        return destinos

    def gerar_simulacoes(
        self,
        grades,
        candidato,
    ):
        """
        Gera possíveis compactações para um
        candidato.

        Cada aula localizada entre as duas aulas
        do professor pode trocar de posição com
        uma das extremidades do bloco.

        Exemplo:

        A _ _ A

        São testadas as aproximações da aula da
        esquerda e da aula da direita.
        """

        turma = candidato["turma"]
        dia = candidato["dia"]
        professor = candidato["professor"]
        aula_inicial = candidato["aula_inicial"]
        aula_final = candidato["aula_final"]

        simulacoes = []
        chaves_geradas = set()

        aulas_dia = grades[turma][dia]

        for aula_intermediaria in range(
            aula_inicial + 1,
            aula_final,
        ):
            if aula_intermediaria not in aulas_dia:
                continue

            professor_intermediario = (
                aulas_dia[aula_intermediaria]
            )

            if professor_intermediario == professor:
                continue

            # Aproxima a aula da extremidade esquerda.
            simulacao_esquerda = {
                "turma": turma,
                "dia": dia,
                "professor": professor,
                "origem": aula_inicial,
                "destino": aula_intermediaria,
            }

            chave_esquerda = (
                aula_inicial,
                aula_intermediaria,
            )

            if chave_esquerda not in chaves_geradas:
                simulacoes.append(simulacao_esquerda)
                chaves_geradas.add(chave_esquerda)

            # Aproxima a aula da extremidade direita.
            simulacao_direita = {
                "turma": turma,
                "dia": dia,
                "professor": professor,
                "origem": aula_final,
                "destino": aula_intermediaria,
            }

            chave_direita = (
                aula_final,
                aula_intermediaria,
            )

            if chave_direita not in chaves_geradas:
                simulacoes.append(simulacao_direita)
                chaves_geradas.add(chave_direita)

        return simulacoes

    def simular_compactacao(
        self,
        grades,
        simulacao,
    ):
        """
        Cria uma cópia da grade e realiza a troca
        indicada pela simulação de compactação.

        A grade original não é modificada.
        """

        nova_grade = deepcopy(grades)

        turma = simulacao["turma"]
        dia = simulacao["dia"]
        origem = simulacao["origem"]
        destino = simulacao["destino"]

        professor_origem = (
            nova_grade[turma][dia][origem]
        )

        professor_destino = (
            nova_grade[turma][dia][destino]
        )

        nova_grade[turma][dia][origem] = (
            professor_destino
        )

        nova_grade[turma][dia][destino] = (
            professor_origem
        )

        return nova_grade

    def contar_interrupcoes(
        self,
        grades,
        turma,
        dia,
        professor,
    ):
        """
        Conta quantas interrupções existem
        para um professor em um determinado dia.

        Exemplo:

        A B A -> 1 interrupção
        A A B A -> 1 interrupção
        A B A B A -> 2 interrupções
        """

        aulas = grades[turma][dia]

        posicoes = []

        for aula in sorted(aulas):

            if aulas[aula] == professor:

                posicoes.append(aula)

        interrupcoes = 0

        for i in range(
            len(posicoes) - 1
        ):

            if (
                posicoes[i + 1]
                - posicoes[i]
            ) > 1:

                interrupcoes += 1

        return interrupcoes

    def imprimir_candidatos(
        self,
        candidatos,
    ):
        """
        Exibe os padrões encontrados.
        """

        print()
        print("=" * 60)
        print("CANDIDATOS À COMPACTAÇÃO")
        print("=" * 60)

        if not candidatos:

            print("Nenhum candidato encontrado.")

        else:

            for candidato in candidatos:

                print(
                    f"{candidato['turma']} | "
                    f"{candidato['dia']} | "
                    f"{candidato['professor']} | "
                    f"Aulas "
                    f"{candidato['aula_inicial']} e "
                    f"{candidato['aula_final']}"
                )

        print("=" * 60)
        print(
            f"Total de candidatos: "
            f"{len(candidatos)}"
        )
        print("=" * 60)

    def aplicar(
        self,
        grades,
        lotacoes,
    ):
        """
        Procura a melhor compactação válida em toda a escola.

        Somente são consideradas simulações que:

        1. Reduzem as interrupções do professor;
        2. Mantêm a grade válida;
        3. Melhoram a pontuação global.
        """

        candidatos = self.localizar_candidatos(
            grades
        )

        print()
        print("=" * 60)
        print("DEPURAÇÃO DA COMPACTAÇÃO")
        print("=" * 60)
        print(
            f"Candidatos encontrados: "
            f"{len(candidatos)}"
        )

        if not candidatos:

            print(
                "Nenhum candidato de compactação "
                "foi encontrado."
            )

            print("=" * 60)

            return deepcopy(grades)

        melhor_grade = deepcopy(grades)

        melhor_pontuacao = (
            AvaliadorMovimentos.calcular_pontuacao(
                grades
            )
        )

        print()
        print("=" * 60)
        print("SIMULAÇÕES DE COMPACTAÇÃO")
        print("=" * 60)

        total_simulacoes = 0
        total_validas = 0
        total_reduziram_interrupcoes = 0
        total_melhoraram_pontuacao = 0

        for candidato in candidatos:

            turma = candidato["turma"]
            dia = candidato["dia"]
            professor = candidato["professor"]

            simulacoes = self.gerar_simulacoes(
                grades,
                candidato,
            )

            print()
            print(
                f"{turma} | "
                f"{dia} | "
                f"{professor}"
            )

            print(
                f"Simulações geradas: "
                f"{len(simulacoes)}"
            )

            if not simulacoes:

                print(
                    "Nenhuma simulação gerada "
                    "para este candidato."
                )

                continue

            movimento_impresso = False

            for simulacao in simulacoes:

                total_simulacoes += 1

                nova_grade = self.simular_compactacao(
                    grades,
                    simulacao,
                )

                validador = ValidadorEscola(
                    grades=nova_grade,
                    lotacoes=lotacoes,
                )

                resultado_validacao = (
                    validador.executar()
                )

                origem = simulacao["origem"]
                destino = simulacao["destino"]

                if not resultado_validacao:

                    #print(
                     #   f"{origem} -> {destino} | "
                    #    "inválida"
                    #)

                    continue

                total_validas += 1

                antes = self.contar_interrupcoes(
                    grades,
                    turma,
                    dia,
                    professor,
                )

                depois = self.contar_interrupcoes(
                    nova_grade,
                    turma,
                    dia,
                    professor,
                )

                if depois >= antes:

                    ##   f"{origem} -> {destino} | "
                     #   f"interrupções: "
                     #   f"{antes} -> {depois} | "
                      #  "sem melhoria"
                    #)

                    continue

                total_reduziram_interrupcoes += 1

                pontuacao = (
                    AvaliadorMovimentos.calcular_pontuacao(
                        nova_grade
                    )
                )

                if not movimento_impresso:

                    print("-" * 60)

                    movimento_impresso = True

                #print(
                 #   f"{origem} -> {destino} | "
                  #  f"interrupções: "
                  #  f"{antes} -> {depois} | "
                 #   f"pontuação: {pontuacao}"
                #)

                if pontuacao < melhor_pontuacao:

                    melhor_grade = nova_grade
                    melhor_pontuacao = pontuacao

                    total_melhoraram_pontuacao += 1

                    print(
                        f">>> NOVA MELHOR COMPACTAÇÃO: "
                        f"{melhor_pontuacao}"
                    )

        print()
        print("=" * 60)
        print("RESUMO DA COMPACTAÇÃO")
        print("=" * 60)

        print(
            f"Candidatos encontrados: "
            f"{len(candidatos)}"
        )

        print(
            f"Simulações geradas: "
            f"{total_simulacoes}"
        )

        print(
            f"Simulações válidas: "
            f"{total_validas}"
        )

        print(
            "Simulações que reduziram interrupções: "
            f"{total_reduziram_interrupcoes}"
        )

        print(
            "Novas melhores pontuações encontradas: "
            f"{total_melhoraram_pontuacao}"
        )

        print(
            f"Pontuação obtida: "
            f"{melhor_pontuacao}"
        )

        print("=" * 60)

        self.imprimir_candidatos(
            candidatos
        )

        return melhor_grade
