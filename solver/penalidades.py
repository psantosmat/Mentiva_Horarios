"""
Penalizações do solver.

Contém as soft constraints utilizadas para melhorar
a qualidade da grade sem impedir a geração de uma solução.
"""

from typing import Any

from ortools.sat.python import cp_model

from solver.pesos import PESO_AULA_ISOLADA


class AplicadorPenalidades:
    """
    Cria e registra as penalizações da grade.
    """

    def __init__(
        self,
        gerador: Any,
        objetivo: Any,
    ) -> None:
        self.gerador = gerador
        self.modelo: cp_model.CpModel = gerador.modelo
        self.objetivo = objetivo

    def aplicar(self) -> None:
        """
        Aplica todas as soft constraints do modelo.
        """
        self.penalizar_aulas_isoladas()

    def penalizar_aulas_isoladas(self) -> None:
        """
        Penaliza o padrão aula-livre-aula.

        Exemplo:

            1 0 1

        A regra não impede esse padrão. Apenas adiciona um
        custo para que o solver prefira soluções sem a lacuna.
        """
        primeira_aula = min(self.gerador.AULAS)
        ultima_aula = max(self.gerador.AULAS)

        for professor in self.gerador.lotacao:
            for dia in self.gerador.DIAS:
                for aula in range(
                    primeira_aula + 1,
                    ultima_aula,
                ):
                    self._criar_penalidade_aula_isolada(
                        professor=professor,
                        dia=dia,
                        aula=aula,
                    )

    def _criar_penalidade_aula_isolada(
        self,
        professor: str,
        dia: str,
        aula: int,
    ) -> None:
        """
        Cria uma variável booleana igual a 1 quando existe
        o padrão aula-livre-aula no horário informado.
        """
        anterior = self.gerador.obter_variavel(
            professor,
            dia,
            aula - 1,
        )

        atual = self.gerador.obter_variavel(
            professor,
            dia,
            aula,
        )

        posterior = self.gerador.obter_variavel(
            professor,
            dia,
            aula + 1,
        )

        isolada = self.modelo.new_bool_var(
            f"iso_{professor}_{dia}_{aula}"
        )

        # isolada <= anterior
        self.modelo.add(
            isolada <= anterior
        )

        # isolada <= NOT atual
        self.modelo.add(
            isolada + atual <= 1
        )

        # isolada <= posterior
        self.modelo.add(
            isolada <= posterior
        )

        # isolada >= anterior AND NOT atual AND posterior
        self.modelo.add(
            isolada
            >= anterior - atual + posterior - 1
        )

        self.objetivo.adicionar(
            isolada,
            PESO_AULA_ISOLADA,
        )