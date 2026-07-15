"""
Aplica as restrições ao modelo.
"""

from dados.restricoes import RESTRICOES


class AplicadorRestricoes:

    def __init__(self, gerador):
        self.gerador = gerador

    def aplicar(self):

        for professor, regras in RESTRICOES.items():

            if professor not in self.gerador.lotacao:
                continue

            if "maximo_dia" in regras:
                self.gerador.adicionar_restricao_maximo_diario(
                    professor,
                    regras["maximo_dia"]
                )

            if "pp_min" in regras:
                self.gerador.adicionar_restricao_pp_professor_base(
                    professor,
                    regras["pp_min"],
                    regras["pp_max"]
                )

            if "dias" in regras:
                self.gerador.aplicar_restricao_dias(
                    professor,
                    regras
                )

            if "periodo" in regras:
                self.gerador.aplicar_restricao_periodo(
                    professor,
                    regras["periodo"]
                )