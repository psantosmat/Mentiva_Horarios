"""
Aplicação das restrições obrigatórias do solver da escola.

Este módulo concentra todas as hard constraints do
GeradorEscola.
"""

from typing import Any

from repository.restricao_repository import (
    RestricaoRepository,
)
import os

print("ARQUIVO CARREGADO:")
print(os.path.abspath(__file__))

RegraRestricao = dict[str, Any]


class AplicadorRestricoesEscola:
    """
    Aplica todas as restrições obrigatórias ao modelo
    da escola inteira.
    """

    MAPA_DIAS = {
        "seg": "SEG",
        "segunda": "SEG",
        "segunda-feira": "SEG",
        "ter": "TER",
        "terca": "TER",
        "terça": "TER",
        "terca-feira": "TER",
        "terça-feira": "TER",
        "qua": "QUA",
        "quarta": "QUA",
        "quarta-feira": "QUA",
        "qui": "QUI",
        "quinta": "QUI",
        "quinta-feira": "QUI",
        "sex": "SEX",
        "sexta": "SEX",
        "sexta-feira": "SEX",
    }

    def __init__(self, gerador) -> None:
        self.gerador = gerador
        self.modelo = gerador.modelo

    @staticmethod
    def normalizar_nome(nome: str) -> str:
        return nome.strip().casefold()

    @classmethod
    def normalizar_dia(cls, dia: str) -> str:
        dia_normalizado = dia.strip().casefold()

        if dia_normalizado not in cls.MAPA_DIAS:
            raise ValueError(f"Dia de semana desconhecido: {dia!r}.")

        return cls.MAPA_DIAS[dia_normalizado]

    def localizar_nome_lotado(
        self,
        professor: str,
    ) -> str | None:
        nome_procurado = self.normalizar_nome(professor)

        for lotacao in self.gerador.lotacoes.values():
            for nome_lotado in lotacao:
                if self.normalizar_nome(nome_lotado) == nome_procurado:
                    return nome_lotado

        return None

    def aplicar(self) -> None:

        print()
        print("=" * 60)
        print(">>> APLICADOR DE RESTRIÇÕES EXECUTOU <<<")
        print("=" * 60)

        self.gerador.adicionar_uma_aula_por_horario()
        self.gerador.adicionar_cargas_horarias()
        self.gerador.adicionar_sem_choques()
        self.gerador.adicionar_maximo_diario_por_turma(maximo=6)

        self.aplicar_restricoes_cadastradas()

    def aplicar_restricoes_cadastradas(
        self,
        tipos: set[str] | None = None,
    ) -> None:

        print(">>> ENTRANDO EM aplicar_restricoes_cadastradas() <<<")
        restricoes = RestricaoRepository.listar()

        print("\nRESTRIÇÕES LIDAS DO REPOSITÓRIO")
        print("=" * 60)

        for professor, regras in restricoes.items():
            print(professor)
            for regra in regras:
                print("   ", regra)

        print("=" * 60)

        for professor_repositorio, regras in restricoes.items():
            professor = self.localizar_nome_lotado(professor_repositorio)

            if professor is None:
                continue

            if self.gerador.professores_restritos is not None:
                professores_normalizados = {
                    self.normalizar_nome(nome)
                    for nome in self.gerador.professores_restritos
                }

                if (
                    self.normalizar_nome(professor_repositorio)
                    not in professores_normalizados
                ):
                    continue

            for regra in regras:
                tipo = regra.get("tipo")

                if tipos is not None and tipo not in tipos:
                    continue

                print(f"Aplicando: {professor} -> {tipo}")

                self._aplicar_regra(
                    professor,
                    regra,
                )

    def professor_esta_lotado(
        self,
        professor: str,
    ) -> bool:
        """
        Verifica se o professor possui lotação em alguma turma.
        """
        return self.localizar_nome_lotado(professor) is not None

    def obter_turma_base(
        self,
        professor: str,
    ) -> str:
        """
        Identifica a turma-base do professor.

        A turma-base é aquela em que o professor possui
        a maior carga horária.
        """
        cargas = {
            turma: lotacao[professor]
            for turma, lotacao in self.gerador.lotacoes.items()
            if professor in lotacao
        }

        if not cargas:
            raise ValueError(f"O professor {professor} não possui lotação.")

        maior_carga = max(cargas.values())

        turmas_principais = [
            turma for turma, carga in cargas.items() if carga == maior_carga
        ]

        if len(turmas_principais) > 1:
            raise ValueError(
                f"Não foi possível identificar uma turma-base "
                f"única para {professor}. Turmas com carga "
                f"máxima: {turmas_principais}."
            )

        return turmas_principais[0]

    def _aplicar_regra(
        self,
        professor: str,
        regra: RegraRestricao,
    ) -> None:
        """
        Direciona cada regra para o método correspondente.
        """
        tipo = regra.get("tipo")

        if tipo == "disponibilidade":
            horarios = regra.get("horarios")

            if horarios is None:
                raise ValueError(
                    f"A disponibilidade de {professor} " "não possui horários."
                )

            horarios_normalizados = {
                (
                    self.normalizar_dia(dia),
                    int(aula),
                )
                for dia, aula in horarios
            }

            self.aplicar_disponibilidade(
                professor,
                horarios_normalizados,
            )
            return

        if tipo == "pp_base":
            minimo = regra.get("minimo", 14)
            maximo = regra.get("maximo", 16)

            self.aplicar_pp_base(
                professor,
                minimo,
                maximo,
            )
            return

        if tipo == "maximo_diario":
            maximo = regra.get("maximo", 6)

            self.aplicar_maximo_diario_professor(
                professor,
                maximo,
            )
            return

        raise ValueError(
            f"Tipo de restrição desconhecido para " f"{professor}: {tipo}."
        )

    def aplicar_disponibilidade(
        self,
        professor: str,
        horarios_permitidos: set[tuple[str, int]],
    ) -> None:

        print(
            "MESMO MODELO:",
            self.modelo is self.gerador.modelo,
        )

        print(
            professor,
            "EXEMPLO HORÁRIOS:",
            sorted(horarios_permitidos)[:5],
        )

        total_disponivel = len(horarios_permitidos)

        carga_total = sum(
            lotacao.get(professor, 0)
            for lotacao in self.gerador.lotacoes.values()
        )

        print(
            f"{professor:15} "
            f"Carga={carga_total:2}  "
            f"Horários disponíveis={total_disponivel}"
        )

        if total_disponivel < carga_total:
            raise ValueError(
                f"{professor} possui carga de {carga_total} aulas, "
                f"mas somente {total_disponivel} horários disponíveis."
            )

        for turma, lotacao in self.gerador.lotacoes.items():
            if professor not in lotacao:
                continue

            for dia in self.gerador.DIAS:
                for aula in self.gerador.AULAS:
                    if (dia, aula) in horarios_permitidos:
                        continue

                    variavel = self.gerador.variaveis[
                        (
                            turma,
                            professor,
                            dia,
                            aula,
                        )
                    ]

                    self.modelo.add(variavel == 0)

    def aplicar_pp_base(
        self,
        professor: str,
        minimo: int,
        maximo: int,
    ) -> None:
        """
        Define a quantidade de aulas do professor-base no PP.
        """
        if minimo < 0:
            raise ValueError(
                f"O mínimo de aulas no PP de {professor} " "não pode ser negativo."
            )

        if maximo < minimo:
            raise ValueError(
                f"O máximo de aulas no PP de {professor} "
                "não pode ser menor que o mínimo."
            )

        turma_base = self.obter_turma_base(professor)

        carga_base = self.gerador.lotacoes[turma_base][professor]

        if carga_base < minimo:
            return

        if minimo > carga_base:
            raise ValueError(
                f"O mínimo de aulas no PP de {professor} "
                f"é maior que sua carga na turma-base "
                f"{turma_base}."
            )

        variaveis_pp = [
            self.gerador.variaveis[
                (
                    turma_base,
                    professor,
                    dia,
                    aula,
                )
            ]
            for dia in self.gerador.DIAS
            for aula in range(1, 5)
        ]

        self.modelo.add(sum(variaveis_pp) >= minimo)

        self.modelo.add(sum(variaveis_pp) <= min(maximo, carga_base))

    def aplicar_maximo_diario_professor(
        self,
        professor: str,
        maximo: int,
    ) -> None:
        """
        Aplica um máximo diário específico para um professor.
        """
        if maximo <= 0:
            raise ValueError(
                f"O máximo diário de {professor} " "deve ser maior que zero."
            )

        for dia in self.gerador.DIAS:
            variaveis = [
                self.gerador.variaveis[
                    (
                        turma,
                        professor,
                        dia,
                        aula,
                    )
                ]
                for turma, lotacao in self.gerador.lotacoes.items()
                if professor in lotacao
                for aula in self.gerador.AULAS
            ]

            if variaveis:
                self.modelo.add(sum(variaveis) <= maximo)
