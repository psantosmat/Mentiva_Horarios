"""
Penalizações do solver.

Contém as soft constraints utilizadas para melhorar
a qualidade da grade sem impedir a geração de uma solução.
"""

from typing import Any

from ortools.sat.python import cp_model

from solver.pesos import Pesos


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
        self.penalizar_janelas_duplas()
        self.penalizar_trocas_professor()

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

    def penalizar_janelas_duplas(self) -> None:
        """
        Penaliza o padrão:

            aula - livre - livre - aula

        Exemplo:

            1 0 0 1

        Essa penalidade incentiva o solver a
        compactar as aulas do professor.
        """
        primeira_aula = min(self.gerador.AULAS)
        ultima_aula = max(self.gerador.AULAS)

        for professor in self.gerador.lotacao:
            for dia in self.gerador.DIAS:
                for aula in range(
                    primeira_aula,
                    ultima_aula - 2,
                ):
                    self._criar_penalidade_janela_dupla(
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

        isolada = self.modelo.new_bool_var(f"iso_{professor}_{dia}_{aula}")

        self.modelo.add(isolada <= anterior)

        self.modelo.add(isolada + atual <= 1)

        self.modelo.add(isolada <= posterior)

        self.modelo.add(isolada >= anterior - atual + posterior - 1)

        self.objetivo.adicionar(
            variavel=isolada,
            peso=Pesos.AULA_ISOLADA,
        )

    def _criar_penalidade_janela_dupla(
        self,
        professor: str,
        dia: str,
        aula: int,
    ) -> None:
        """
        Cria uma variável booleana igual a 1 quando existe
        o padrão aula-livre-livre-aula.
        """

        primeira = self.gerador.obter_variavel(
            professor,
            dia,
            aula,
        )

        segunda = self.gerador.obter_variavel(
            professor,
            dia,
            aula + 1,
        )

        terceira = self.gerador.obter_variavel(
            professor,
            dia,
            aula + 2,
        )

        quarta = self.gerador.obter_variavel(
            professor,
            dia,
            aula + 3,
        )

        janela = self.modelo.new_bool_var(
            f"janela_dupla_{professor}_{dia}_{aula}"
        )

        self.modelo.add(janela <= primeira)
        self.modelo.add(janela + segunda <= 1)
        self.modelo.add(janela + terceira <= 1)
        self.modelo.add(janela <= quarta)

        self.modelo.add(
            janela
            >= primeira
            - segunda
            - terceira
            + quarta
            - 1
        )

        self.objetivo.adicionar(
            variavel=janela,
            peso=Pesos.JANELA,
        )

    def _criar_penalidade_troca_professor(
        self,
        professor: str,
        dia: str,
        aula: int,
    ) -> None:
        """
        Cria uma variável booleana igual a 1 quando o professor
        inicia um novo bloco em relação à aula anterior.

        Padrão detectado para o professor:

            0 1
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

        troca = self.modelo.new_bool_var(
            f"troca_{professor}_{dia}_{aula}"
        )

        self.modelo.add(troca <= atual)
        self.modelo.add(troca + anterior <= 1)
        self.modelo.add(troca >= atual - anterior)

        self.objetivo.adicionar(
            variavel=troca,
            peso=Pesos.TROCA_PROFESSOR,
        )

    def penalizar_trocas_professor(self) -> None:
        """
        Penaliza o início de um novo bloco de aulas de um
        professor entre duas aulas consecutivas.

        Quando ocorre uma mudança de professor, somente o
        professor que inicia o novo bloco recebe a penalidade.
        """
        primeira_aula = min(self.gerador.AULAS)
        ultima_aula = max(self.gerador.AULAS)

        for professor in self.gerador.lotacao:
            for dia in self.gerador.DIAS:
                for aula in range(
                    primeira_aula + 1,
                    ultima_aula + 1,
                ):
                    self._criar_penalidade_troca_professor(
                        professor=professor,
                        dia=dia,
                        aula=aula,
                    )
