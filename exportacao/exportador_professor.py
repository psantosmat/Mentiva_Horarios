"""
Exportação do horário individual de um professor.
"""

from time import perf_counter

from openpyxl.styles import Alignment
from openpyxl.styles import Border
from openpyxl.styles import Font
from openpyxl.styles import PatternFill
from openpyxl.styles import Side

from exportacao.exportador_excel import ExportadorExcel
from modelos.resultado_exportacao import ResultadoExportacao


class ExportadorHorarioProfessor:
    """
    Gera uma planilha com o horário individual
    de um professor.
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
        professor: str,
    ) -> None:
        """
        Inicializa o exportador.

        Estrutura esperada:

        grades[turma][dia][aula] = professor
        """

        professor_normalizado = professor.strip()

        if not professor_normalizado:
            raise ValueError("Informe o professor para gerar o horário.")

        self._grades = grades
        self._professor = professor_normalizado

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
        Monta e salva o horário individual
        do professor.

        Retorna o resultado padronizado
        da exportação.
        """

        inicio = perf_counter()

        try:
            self._validar_professor()
            self._configurar_planilha()
            self._criar_titulo()
            self._criar_cabecalho()
            self._preencher_horarios()
            self._ajustar_dimensoes()

            self._exportador.salvar(caminho)

            tempo_execucao = perf_counter() - inicio

            return ResultadoExportacao(
                sucesso=True,
                mensagem=(
                    f"Horário do professor " f"{self._professor} exportado com sucesso."
                ),
                arquivos_gerados=1,
                destino=str(caminho),
                tempo_execucao=tempo_execucao,
            )

        except Exception as erro:
            tempo_execucao = perf_counter() - inicio

            return ResultadoExportacao(
                sucesso=False,
                mensagem=(
                    f"Não foi possível exportar o horário "
                    f"do professor {self._professor}. "
                    f"Detalhes: {erro}"
                ),
                arquivos_gerados=0,
                destino=str(caminho),
                tempo_execucao=tempo_execucao,
            )

    def _validar_professor(
        self,
    ) -> None:
        """
        Verifica se o professor aparece em alguma
        aula das grades.
        """

        professor_localizado = False

        for grade_turma in self._grades.values():
            for grade_dia in grade_turma.values():
                for professor in grade_dia.values():
                    if self._mesmo_professor(professor):
                        professor_localizado = True
                        break

                if professor_localizado:
                    break

            if professor_localizado:
                break

        if not professor_localizado:
            raise ValueError(
                "O professor informado não possui aulas " "na grade gerada."
            )

    def _configurar_planilha(
        self,
    ) -> None:
        """
        Configura a planilha para impressão.
        """

        titulo_aba = self._criar_nome_aba(self._professor)

        self._planilha.title = titulo_aba

        self._planilha.freeze_panes = "B4"

        self._planilha.sheet_view.showGridLines = False

        self._planilha.page_setup.orientation = "landscape"

        self._planilha.page_setup.paperSize = self._planilha.PAPERSIZE_A4

        self._planilha.page_setup.fitToWidth = 1
        self._planilha.page_setup.fitToHeight = 1

        self._planilha.sheet_properties.pageSetUpPr.fitToPage = True

        self._planilha.print_options.horizontalCentered = True
        self._planilha.print_options.verticalCentered = True

        self._planilha.page_margins.left = 0.25
        self._planilha.page_margins.right = 0.25
        self._planilha.page_margins.top = 0.40
        self._planilha.page_margins.bottom = 0.40
        self._planilha.page_margins.header = 0.15
        self._planilha.page_margins.footer = 0.15

    def _criar_titulo(
        self,
    ) -> None:
        """
        Cria o título da planilha.
        """

        self._planilha.merge_cells(
            start_row=1,
            start_column=1,
            end_row=1,
            end_column=6,
        )

        titulo = self._planilha.cell(
            row=1,
            column=1,
            value="MENTIVA HORÁRIOS",
        )

        titulo.alignment = Alignment(
            horizontal="center",
            vertical="center",
        )

        titulo.fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78",
        )

        titulo.font = Font(
            bold=True,
            size=16,
            color="FFFFFF",
        )

        self._planilha.row_dimensions[1].height = 28

        self._planilha.merge_cells(
            start_row=2,
            start_column=1,
            end_row=2,
            end_column=6,
        )

        subtitulo = self._planilha.cell(
            row=2,
            column=1,
            value=(f"Horário do Professor: " f"{self._professor}"),
        )

        subtitulo.font = Font(
            bold=True,
            size=12,
        )

        subtitulo.alignment = Alignment(
            horizontal="center",
            vertical="center",
        )

        self._planilha.row_dimensions[2].height = 24

    def _criar_cabecalho(
        self,
    ) -> None:
        """
        Cria o cabeçalho da grade individual.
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
        Preenche as turmas atribuídas ao professor
        em cada dia e aula.
        """

        for aula in range(
            1,
            self.QUANTIDADE_AULAS + 1,
        ):
            linha = aula + 3

            celula_aula = self._planilha.cell(
                row=linha,
                column=1,
                value=f"{aula}ª",
            )

            celula_aula.font = Font(
                bold=True,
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

            for indice_dia, dia in enumerate(
                self.DIAS,
                start=2,
            ):
                turmas = self._localizar_turmas(
                    dia=dia,
                    aula=aula,
                )

                valor = "\n".join(turmas)

                celula = self._planilha.cell(
                    row=linha,
                    column=indice_dia,
                    value=valor,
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

            self._planilha.row_dimensions[linha].height = 42

    def _localizar_turmas(
        self,
        dia: str,
        aula: int,
    ) -> list[str]:
        """
        Localiza as turmas em que o professor
        leciona no dia e aula informados.
        """

        turmas_encontradas: list[str] = []

        for turma in sorted(self._grades):
            professor = self._grades.get(turma, {}).get(dia, {}).get(aula, "")

            if self._mesmo_professor(professor):
                turmas_encontradas.append(turma)

        return turmas_encontradas

    def _mesmo_professor(
        self,
        professor,
    ) -> bool:
        """
        Compara nomes de professores ignorando
        espaços extras e diferenças entre
        maiúsculas e minúsculas.
        """

        if professor is None:
            return False

        return str(professor).strip().casefold() == self._professor.casefold()

    def _ajustar_dimensoes(
        self,
    ) -> None:
        """
        Ajusta larguras, área de impressão
        e repetição do cabeçalho.
        """

        self._planilha.column_dimensions["A"].width = 10

        for coluna in (
            "B",
            "C",
            "D",
            "E",
            "F",
        ):
            self._planilha.column_dimensions[coluna].width = 20

        ultima_linha = 3 + self.QUANTIDADE_AULAS

        self._planilha.print_area = f"A1:F{ultima_linha}"

        self._planilha.print_title_rows = "1:3"

    @staticmethod
    def _criar_nome_aba(
        nome: str,
    ) -> str:
        """
        Cria um nome válido para a aba do Excel.
        """

        caracteres_invalidos = (
            "\\",
            "/",
            "*",
            "?",
            ":",
            "[",
            "]",
        )

        nome_aba = nome.strip()

        for caractere in caracteres_invalidos:
            nome_aba = nome_aba.replace(
                caractere,
                "-",
            )

        nome_aba = f"Prof. {nome_aba}"

        return nome_aba[:31]
