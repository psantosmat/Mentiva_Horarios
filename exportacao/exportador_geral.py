"""
Exportação do horário geral da escola.
"""

from time import perf_counter

from openpyxl.styles import Alignment
from openpyxl.styles import Border
from openpyxl.styles import Font
from openpyxl.styles import PatternFill
from openpyxl.styles import Side
from openpyxl.utils import get_column_letter

from exportacao.exportador_excel import (
    ExportadorExcel,
)
from exportacao.exportador_turma import (
    ExportadorHorarioTurma,
)
from modelos.resultado_exportacao import (
    ResultadoExportacao,
)


class ExportadorHorarioGeral:
    """
    Gera a planilha com o horário geral
    da escola.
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
        grades,
    ) -> None:
        """
        Inicializa o exportador.

        Estrutura esperada:

        grades[turma][dia][aula] = professor
        """

        self._grades = grades

        self._exportador = ExportadorExcel()

        self._workbook = self._exportador.workbook

        self._planilha = self._exportador.worksheet

        self._borda_fina = Border(
            left=Side(style="thin"),
            right=Side(style="thin"),
            top=Side(style="thin"),
            bottom=Side(style="thin"),
        )

    def exportar(
        self,
        caminho: str,
    ) -> ResultadoExportacao:
        """
        Monta e salva o horário geral.

        Retorna o resultado padronizado
        da exportação.
        """

        inicio = perf_counter()

        try:
            self._configurar_planilha()
            self._criar_titulo()
            self._criar_cabecalho()
            self._preencher_horarios()
            self._ajustar_dimensoes()

            exportador_turmas = ExportadorHorarioTurma(
                workbook=self._workbook,
                grades=self._grades,
            )

            exportador_turmas.criar_planilhas()

            self._exportador.salvar(caminho)

            tempo_execucao = perf_counter() - inicio

            return ResultadoExportacao(
                sucesso=True,
                mensagem=("Horário geral exportado com sucesso."),
                arquivos_gerados=1,
                destino=str(caminho),
                tempo_execucao=tempo_execucao,
            )

        except Exception as erro:
            tempo_execucao = perf_counter() - inicio

            return ResultadoExportacao(
                sucesso=False,
                mensagem=(
                    "Não foi possível exportar o horário geral. " f"Detalhes: {erro}"
                ),
                arquivos_gerados=0,
                destino=str(caminho),
                tempo_execucao=tempo_execucao,
            )

    def _configurar_planilha(
        self,
    ) -> None:
        """
        Configura impressão e visualização.
        """

        self._planilha.title = "Horário Geral"

        self._planilha.freeze_panes = "B4"

        self._planilha.sheet_view.showGridLines = False

        self._planilha.page_setup.orientation = "landscape"

        self._planilha.page_setup.paperSize = self._planilha.PAPERSIZE_A4

        self._planilha.page_setup.fitToWidth = 1

        self._planilha.page_setup.fitToHeight = 0

        self._planilha.sheet_properties.pageSetUpPr.fitToPage = True

        self._planilha.print_options.horizontalCentered = True

    def _criar_titulo(
        self,
    ) -> None:
        """
        Cria o título da planilha.
        """

        quantidade_colunas = len(self._grades) + 2

        self._planilha.merge_cells(
            start_row=1,
            start_column=1,
            end_row=1,
            end_column=quantidade_colunas,
        )

        celula = self._planilha.cell(
            row=1,
            column=1,
            value="MENTIVA HORÁRIOS",
        )

        celula.alignment = Alignment(
            horizontal="center",
            vertical="center",
        )

        celula.fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78",
        )

        celula.font = Font(
            bold=True,
            size=16,
            color="FFFFFF",
        )

        self._planilha.row_dimensions[1].height = 28

        self._planilha.merge_cells(
            start_row=2,
            start_column=1,
            end_row=2,
            end_column=quantidade_colunas,
        )

        subtitulo = self._planilha.cell(
            row=2,
            column=1,
            value="Horário Geral da Escola",
        )

        subtitulo.font = Font(
            bold=True,
            size=12,
        )

        subtitulo.alignment = Alignment(
            horizontal="center",
            vertical="center",
        )

        self._planilha.row_dimensions[2].height = 22

    def _criar_cabecalho(
        self,
    ) -> None:
        """
        Cria o cabeçalho das turmas.
        """

        cabecalhos = [
            "Dia",
            "Aula",
            *sorted(self._grades),
        ]

        for coluna, valor in enumerate(
            cabecalhos,
            start=1,
        ):
            celula = self._planilha.cell(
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

            celula.border = self._borda_fina

        self._planilha.row_dimensions[3].height = 24

    def _preencher_horarios(
        self,
    ) -> None:
        """
        Preenche os horários de todas as
        turmas.
        """

        linha = 4

        turmas = sorted(self._grades)

        for dia in self.DIAS:
            linha_inicial_dia = linha

            for aula in range(
                1,
                self.QUANTIDADE_AULAS + 1,
            ):
                celula_dia = self._planilha.cell(
                    row=linha,
                    column=1,
                    value=dia,
                )

                celula_dia.border = self._borda_fina

                celula_aula = self._planilha.cell(
                    row=linha,
                    column=2,
                    value=f"{aula}ª",
                )

                celula_aula.alignment = Alignment(
                    horizontal="center",
                    vertical="center",
                )

                celula_aula.border = self._borda_fina

                if aula % 2 == 0:
                    celula_aula.fill = PatternFill(
                        fill_type="solid",
                        fgColor="D9EAF7",
                    )

                for indice, turma in enumerate(
                    turmas,
                    start=3,
                ):
                    professor = self._grades.get(turma, {}).get(dia, {}).get(aula, "")

                    celula = self._planilha.cell(
                        row=linha,
                        column=indice,
                        value=professor,
                    )

                    celula.alignment = Alignment(
                        horizontal="center",
                        vertical="center",
                        wrap_text=True,
                    )

                    celula.border = self._borda_fina

                    if aula % 2 == 0:
                        celula.fill = PatternFill(
                            fill_type="solid",
                            fgColor="D9EAF7",
                        )

                linha += 1

            linha_final_dia = linha - 1

            self._planilha.merge_cells(
                start_row=linha_inicial_dia,
                start_column=1,
                end_row=linha_final_dia,
                end_column=1,
            )

            celula_dia = self._planilha.cell(
                row=linha_inicial_dia,
                column=1,
            )

            celula_dia.alignment = Alignment(
                horizontal="center",
                vertical="center",
                text_rotation=90,
            )

            celula_dia.font = Font(
                bold=True,
                color="FFFFFF",
            )

            celula_dia.fill = PatternFill(
                fill_type="solid",
                fgColor="5B9BD5",
            )

            for numero_linha in range(
                linha_inicial_dia,
                linha_final_dia + 1,
            ):
                self._planilha.cell(
                    row=numero_linha,
                    column=1,
                ).border = self._borda_fina

                self._planilha.row_dimensions[numero_linha].height = 26

    def _ajustar_dimensoes(
        self,
    ) -> None:
        """
        Ajusta larguras e área de impressão.
        """

        self._planilha.column_dimensions["A"].width = 6

        self._planilha.column_dimensions["B"].width = 8

        quantidade_colunas = len(self._grades) + 2

        for coluna in range(
            3,
            quantidade_colunas + 1,
        ):
            letra = get_column_letter(coluna)

            self._planilha.column_dimensions[letra].width = 16

        ultima_linha = 3 + len(self.DIAS) * self.QUANTIDADE_AULAS

        ultima_coluna = get_column_letter(quantidade_colunas)

        self._planilha.print_area = f"A1:{ultima_coluna}{ultima_linha}"
