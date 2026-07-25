"""
Auditoria das cargas horárias.
"""

from auditoria.base import AuditorBase
from auditoria.modelos import AuditoriaResultado


class AuditorCarga(AuditorBase):
    """
    Verifica a consistência das cargas horárias.
    """

    @property
    def nome(self) -> str:
        return "Carga"

    def auditar(self) -> AuditoriaResultado:
        resultado = AuditoriaResultado(self.nome)

        lotacoes = self.contexto.lotacoes

        if not lotacoes:
            resultado.adicionar_erro(
                "Lotações não encontradas",
                ("Nenhuma lotação foi informada para " "a auditoria."),
            )
            return resultado

        aulas_por_turma = int(
            self.contexto.parametros.get(
                "aulas_por_turma",
                35,
            )
        )

        total_aulas = 0
        cargas_professores: dict[str, int] = {}

        for turma, professores in lotacoes.items():
            carga_turma = sum(int(carga) for carga in professores.values())

            resultado.dados[turma] = {
                "carga": carga_turma,
                "esperado": aulas_por_turma,
            }

            total_aulas += carga_turma

            if carga_turma != aulas_por_turma:
                resultado.adicionar_erro(
                    "Carga da turma",
                    (
                        f"A turma '{turma}' possui "
                        f"{carga_turma} aulas. "
                        f"O esperado é "
                        f"{aulas_por_turma}."
                    ),
                )

            for professor, carga in professores.items():
                cargas_professores[professor] = cargas_professores.get(
                    professor,
                    0,
                ) + int(carga)

        resultado.dados["total_aulas"] = total_aulas
        resultado.dados["cargas_professores"] = cargas_professores

        resultado.adicionar_info(("Total de aulas cadastradas: " f"{total_aulas}."))

        resultado.adicionar_info(("Total de turmas auditadas: " f"{len(lotacoes)}."))

        resultado.adicionar_info(
            ("Total de professores com carga: " f"{len(cargas_professores)}.")
        )

        return resultado
