"""
Modelo de Restrição.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class Restricao:
    """
    Representa uma restrição de disponibilidade
    de um professor.
    """

    professor_id: int
    dia_semana: str
    aula_inicial: int
    aula_final: int
    disponivel: bool = True
    id: int | None = None

    def __post_init__(self) -> None:
        """
        Normaliza e valida os dados da restrição.
        """

        self.dia_semana = self._normalizar_dia(self.dia_semana)

        if self.professor_id <= 0:
            raise ValueError("O professor da restrição é inválido.")

        if not 1 <= self.aula_inicial <= 7:
            raise ValueError("A aula inicial deve estar entre 1 e 7.")

        if not 1 <= self.aula_final <= 7:
            raise ValueError("A aula final deve estar entre 1 e 7.")

        if self.aula_final < self.aula_inicial:
            raise ValueError("A aula final não pode ser menor " "que a aula inicial.")

    @staticmethod
    def _normalizar_dia(
        dia_semana: str,
    ) -> str:
        """
        Normaliza diferentes representações
        dos dias da semana.
        """

        if not isinstance(dia_semana, str):
            raise ValueError("O dia da semana da restrição é inválido.")

        dia = (
            dia_semana.strip()
            .lower()
            .replace("ç", "c")
            .replace("á", "a")
            .replace("à", "a")
            .replace("ã", "a")
            .replace("â", "a")
            .replace("é", "e")
            .replace("ê", "e")
            .replace("í", "i")
            .replace("ó", "o")
            .replace("ô", "o")
            .replace("õ", "o")
            .replace("ú", "u")
        )

        equivalencias = {
            "seg": "segunda",
            "segunda": "segunda",
            "segunda-feira": "segunda",
            "segunda feira": "segunda",
            "ter": "terca",
            "terca": "terca",
            "terça": "terca",
            "terca-feira": "terca",
            "terça-feira": "terca",
            "terca feira": "terca",
            "terça feira": "terca",
            "qua": "quarta",
            "quarta": "quarta",
            "quarta-feira": "quarta",
            "quarta feira": "quarta",
            "qui": "quinta",
            "quinta": "quinta",
            "quinta-feira": "quinta",
            "quinta feira": "quinta",
            "sex": "sexta",
            "sexta": "sexta",
            "sexta-feira": "sexta",
            "sexta feira": "sexta",
        }

        dia_normalizado = equivalencias.get(dia)

        if dia_normalizado is None:
            raise ValueError("O dia da semana da restrição é inválido.")

        return dia_normalizado

    def listar_aulas(self) -> list[int]:
        """
        Retorna todas as aulas abrangidas pela restrição.
        """

        return list(
            range(
                self.aula_inicial,
                self.aula_final + 1,
            )
        )

    def contem_aula(
        self,
        aula: int,
    ) -> bool:
        """
        Informa se a aula pertence ao intervalo.
        """

        return self.aula_inicial <= aula <= self.aula_final

    def __str__(self) -> str:
        """
        Retorna uma descrição legível da restrição.
        """

        situacao = "Disponível" if self.disponivel else "Indisponível"

        if self.aula_inicial == self.aula_final:
            intervalo = f"{self.aula_inicial}ª aula"
        else:
            intervalo = f"{self.aula_inicial}ª-" f"{self.aula_final}ª aulas"

        return f"{self.dia_semana} " f"{intervalo} — " f"{situacao}"
