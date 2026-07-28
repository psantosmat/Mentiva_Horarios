"""
Índice de disponibilidade dos professores.

Carrega as disponibilidades cadastradas e
permite consultas rápidas em O(1).
"""


from repository.restricao_repository import (
    RestricaoRepository,
)


class IndiceDisponibilidade:
    """
    Índice de disponibilidade dos professores.
    """

    def __init__(self) -> None:

        self._indice = {}

    @staticmethod
    def _normalizar_nome(nome: str) -> str:
        """
        Normaliza nomes para comparação.
        """

        return (
            nome.strip()
            .upper()
            .replace("Á", "A")
            .replace("À", "A")
            .replace("Ã", "A")
            .replace("Â", "A")
            .replace("É", "E")
            .replace("Ê", "E")
            .replace("Í", "I")
            .replace("Ó", "O")
            .replace("Ô", "O")
            .replace("Õ", "O")
            .replace("Ú", "U")
            .replace("Ç", "C")
        )

    @staticmethod
    def _normalizar_dia(dia: str) -> str:
        """
        Normaliza o dia da semana.
        """

        dia_normalizado = (
            dia.strip()
            .upper()
            .replace("-FEIRA", "")
            .replace("FEIRA", "")
            .replace("Á", "A")
            .replace("À", "A")
            .replace("Ã", "A")
            .replace("Â", "A")
            .replace("É", "E")
            .replace("Ê", "E")
            .replace("Í", "I")
            .replace("Ó", "O")
            .replace("Ô", "O")
            .replace("Õ", "O")
            .replace("Ú", "U")
            .replace("Ç", "C")
            .strip()
        )

        equivalencias = {
            "SEG": "SEG",
            "SEGUNDA": "SEG",
            "TER": "TER",
            "TERCA": "TER",
            "QUA": "QUA",
            "QUARTA": "QUA",
            "QUI": "QUI",
            "QUINTA": "QUI",
            "SEX": "SEX",
            "SEXTA": "SEX",
        }

        return equivalencias.get(
            dia_normalizado,
            dia_normalizado,
        )

    def carregar(self) -> None:
        """
        Carrega todas as disponibilidades
        cadastradas.
        """

        self._indice.clear()

        restricoes = RestricaoRepository.listar()

        for professor, regras in restricoes.items():

            nome = self._normalizar_nome(professor)

            horarios = set()

            possui_disponibilidade = False

            for regra in regras:

                if regra.get("tipo") != "disponibilidade":
                    continue

                possui_disponibilidade = True

                for (
                    dia,
                    aula,
                ) in regra.get(
                    "horarios",
                    [],
                ):

                    horarios.add(
                        (
                            self._normalizar_dia(dia),
                            int(aula),
                        )
                    )

            if possui_disponibilidade:

                self._indice[nome] = horarios

    def pode_lecionar(
        self,
        professor: str,
        dia: str,
        aula: int,
    ) -> bool:
        """
        Consulta rápida da disponibilidade.
        """

        nome = self._normalizar_nome(professor)

        if nome not in self._indice:

            return True

        return (
            self._normalizar_dia(dia),
            int(aula),
        ) in self._indice[nome]

    def total_professores(self) -> int:
        """
        Quantidade de professores indexados.
        """

        return len(self._indice)
