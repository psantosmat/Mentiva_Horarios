"""
Exportação dos horários por turma.
"""

from openpyxl.styles import Alignment
from openpyxl.styles import Border
from openpyxl.styles import Font
from openpyxl.styles import PatternFill
from openpyxl.styles import Side


class ExportadorHorarioTurma:
    """
    Cria uma planilha individual para cada
    turma dentro de um arquivo Excel.
    """

    DIAS = (
        "SEG",
        "TER",
        "QUA",
        "QUI",
        "SEX",
    )

    QUANTIDADE_AULAS = 7

    def __init__(
        self,
        workbook,
        grades,
    ) -> None:
        """
        Recebe o arquivo Excel e as grades.

        Estrutura esperada:

        grades[turma][dia][aula] = professor
        """

        self._workbook = workbook
        self._grades = grades

        lado = Side(
            style="thin",
            color="808080",
        )

        self._borda = Border(
            left=lado,
            right=lado,
            top=lado,
            bottom=lado,
        )

    def criar_planilhas(
        self,
    ) -> None:
        """
        Cria uma aba para cada turma.
        """

        for turma in sorted(self._grades):
            self._criar_planilha_turma(turma)

    def _criar_planilha_turma(
        self,
        turma: str,
    ) -> None:
        """
        Cria a planilha de uma turma.
        """

        titulo_aba = f"Turma {turma}"

        if titulo_aba in self._workbook.sheetnames:
            del self._workbook[titulo_aba]

        planilha = self._workbook.create_sheet(title=titulo_aba)

        self._configurar_planilha(planilha)

        self._criar_titulo(
            planilha,
            turma,
        )

        self._criar_cabecalho(planilha)

        self._preencher_horario(
            planilha,
            turma,
        )

        self._ajustar_dimensoes(planilha)

    def _configurar_planilha(
        self,
        planilha,
    ) -> None:
        """
        Configura visualização e impressão.
        """

        planilha.sheet_view.showGridLines = False
        planilha.freeze_panes = "A4"

        planilha.page_setup.orientation = "landscape"

        planilha.page_setup.paperSize = planilha.PAPERSIZE_A4

        planilha.page_setup.fitToWidth = 1
        planilha.page_setup.fitToHeight = 1

        planilha.sheet_properties.pageSetUpPr.fitToPage = True

        planilha.print_options.horizontalCentered = True

        planilha.print_options.verticalCentered = True

    def _criar_titulo(
        self,
        planilha,
        turma: str,
    ) -> None:
        """
        Cria o título da planilha.
        """

        planilha.merge_cells(
            start_row=1,
            start_column=1,
            end_row=1,
            end_column=6,
        )

        titulo = planilha.cell(
            row=1,
            column=1,
            value="MENTIVA HORÁRIOS",
        )

        titulo.font = Font(
            bold=True,
            size=16,
            color="FFFFFF",
        )

        titulo.fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78",
        )

        titulo.alignment = Alignment(
            horizontal="center",
            vertical="center",
        )

        planilha.row_dimensions[1].height = 28

        planilha.merge_cells(
            start_row=2,
            start_column=1,
            end_row=2,
            end_column=6,
        )

        subtitulo = planilha.cell(
            row=2,
            column=1,
            value=f"Horário da Turma {turma}",
        )

        subtitulo.font = Font(
            bold=True,
            size=13,
        )

        subtitulo.alignment = Alignment(
            horizontal="center",
            vertical="center",
        )

        planilha.row_dimensions[2].height = 24

    def _criar_cabecalho(
        self,
        planilha,
    ) -> None:
        """
        Cria os cabeçalhos dos dias.
        """

        cabecalhos = [
            "Aula",
            "Segunda",
            "Terça",
            "Quarta",
            "Quinta",
            "Sexta",
        ]

        for coluna, valor in enumerate(
            cabecalhos,
            start=1,
        ):
            celula = planilha.cell(
                row=3,
                column=coluna,
                value=valor,
            )

            celula.font = Font(
                bold=True,
                color="FFFFFF",
            )

            celula.fill = PatternFill(
                fill_type="solid",
                fgColor="4472C4",
            )

            celula.alignment = Alignment(
                horizontal="center",
                vertical="center",
            )

            celula.border = self._borda

        planilha.row_dimensions[3].height = 25

    def _preencher_horario(
        self,
        planilha,
        turma: str,
    ) -> None:
        """
        Preenche a tabela semanal da turma.
        """

        grade_turma = self._grades[turma]

        for aula in range(
            1,
            self.QUANTIDADE_AULAS + 1,
        ):
            linha = aula + 3

            celula_aula = planilha.cell(
                row=linha,
                column=1,
                value=f"{aula}ª aula",
            )

            celula_aula.font = Font(
                bold=True,
            )

            celula_aula.alignment = Alignment(
                horizontal="center",
                vertical="center",
            )

            celula_aula.border = self._borda

            celula_aula.fill = PatternFill(
                fill_type="solid",
                fgColor="D9EAF7",
            )

            for coluna, dia in enumerate(
                self.DIAS,
                start=2,
            ):
                professor = grade_turma.get(dia, {}).get(aula, "")

                celula = planilha.cell(
                    row=linha,
                    column=coluna,
                    value=professor,
                )

                celula.alignment = Alignment(
                    horizontal="center",
                    vertical="center",
                    wrap_text=True,
                )

                celula.border = self._borda

                if aula % 2 == 0:
                    celula.fill = PatternFill(
                        fill_type="solid",
                        fgColor="EEF5FB",
                    )

            planilha.row_dimensions[linha].height = 34

    def _ajustar_dimensoes(
        self,
        planilha,
    ) -> None:
        """
        Ajusta colunas e impressão.
        """

        planilha.column_dimensions["A"].width = 13
        planilha.column_dimensions["B"].width = 22
        planilha.column_dimensions["C"].width = 22
        planilha.column_dimensions["D"].width = 22
        planilha.column_dimensions["E"].width = 22
        planilha.column_dimensions["F"].width = 22

        planilha.print_area = "A1:F10"

        planilha.sheet_properties.pageSetUpPr.fitToPage = True
