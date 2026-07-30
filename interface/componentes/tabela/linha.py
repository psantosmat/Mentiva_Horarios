"""
Modelo de uma linha da tabela.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class Linha:
    """
    Representa uma linha da tabela.
    """

    valores: dict[str, object]

    selecionada: bool = False
    habilitada: bool = True

    dados: dict[str, object] = field(default_factory=dict)

    def valor(
        self,
        campo: str,
    ) -> object:
        """
        Retorna o valor de uma coluna.
        """

        return self.valores.get(
            campo,
            "",
        )
