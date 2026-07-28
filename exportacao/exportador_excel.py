"""
Exportador base para arquivos Excel.
"""

from pathlib import Path

from openpyxl import Workbook


class ExportadorExcel:
    """
    Encapsula a criação e o salvamento de arquivos Excel.
    """

    def __init__(self) -> None:
        self._workbook = Workbook()

    @property
    def workbook(self) -> Workbook:
        return self._workbook

    @property
    def worksheet(self):
        return self._workbook.active

    def salvar(
        self,
        caminho: str,
    ) -> None:
        """
        Salva o arquivo Excel no caminho informado.
        """

        arquivo = Path(caminho)

        arquivo.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        try:
            self._workbook.save(arquivo)

        except PermissionError as erro:
            raise PermissionError(
                f"Não foi possível salvar o arquivo:\n"
                f"{arquivo}\n\n"
                "Verifique se ele está aberto no Excel "
                "e tente novamente."
            ) from erro
