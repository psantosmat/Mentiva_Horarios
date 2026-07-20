"""
Repositório responsável pelas definições de restrições.
"""


class RestricaoRepository:
    """
    Catálogo de tipos de restrições.
    """

    @staticmethod
    def pp_base(minimo: int = 14, maximo: int = 16) -> dict:
        return {
            "tipo": "pp_base",
            "minimo": minimo,
            "maximo": maximo,
        }

    @staticmethod
    def disponibilidade(horarios: set[tuple[str, int]]) -> dict:
        return {
            "tipo": "disponibilidade",
            "horarios": horarios,
        }