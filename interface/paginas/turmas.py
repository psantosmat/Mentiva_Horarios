import customtkinter as ctk

from controllers.turma_controller import TurmaController
from modelos import Turma

from interface.componentes.page_header import (
    PageHeader,
)

from interface.dialogs.turma_dialog import (
    TurmaDialog,
)


class TurmasPage(ctk.CTkFrame):
    """
    Página de cadastro e gerenciamento de turmas.
    """

    COR_PRINCIPAL = "#2563EB"
    COR_PRINCIPAL_HOVER = "#1D4ED8"

    COR_PERIGO = "#DC2626"
    COR_PERIGO_HOVER = "#B91C1C"

    COR_SUCESSO = "#15803D"
    COR_ATENCAO = "#B45309"

    COR_BORDA_CLARA = "#D7DEE8"
    COR_BORDA_ESCURA = "#334155"

    COR_CABECALHO_CLARO = "#E8EEF7"
    COR_CABECALHO_ESCURO = "#1E293B"

    COR_LINHA_CLARA = "#FFFFFF"
    COR_LINHA_ESCURO = "#172033"

    COR_LINHA_ALTERNADA_CLARA = "#F8FAFC"
    COR_LINHA_ALTERNADA_ESCURO = "#111827"

    COR_TEXTO_SECUNDARIO_CLARO = "#475569"
    COR_TEXTO_SECUNDARIO_ESCURO = "#94A3B8"

    def __init__(self, master):
        super().__init__(
            master,
            fg_color="transparent",
        )

        self.controller = TurmaController()

        self.variavel_pesquisa = ctk.StringVar()
        self.variavel_pesquisa.trace_add(
            "write",
            self._ao_alterar_pesquisa,
        )

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        self.grid_rowconfigure(
            2,
            weight=1,
        )

        self._criar_interface()
        self._atualizar_lista()

    # ---------------------------------------------------------

    def _criar_interface(self):

        self._criar_cabecalho()
        self._criar_barra_pesquisa()
        self._criar_area_lista()
        self._criar_rodape()

    # ---------------------------------------------------------

    def _criar_cabecalho(self):

        cabecalho = PageHeader(
            self,
            titulo="Turmas",
            subtitulo=(
                "Cadastre e organize as turmas "
                "utilizadas na geração dos horários."
            ),
            texto_botao="+ Nova Turma",
            comando_botao=self._abrir_nova_turma,
        )

        cabecalho.grid(
            row=0,
            column=0,
            padx=28,
            pady=(26, 18),
            sticky="ew",
        )

    # ---------------------------------------------------------

    def _criar_barra_pesquisa(self):

        barra = ctk.CTkFrame(
            self,
            corner_radius=12,
        )

        barra.grid(
            row=1,
            column=0,
            padx=28,
            pady=(0, 14),
            sticky="ew",
        )

        barra.grid_columnconfigure(
            0,
            weight=1,
        )

        self.entry_pesquisa = ctk.CTkEntry(
            barra,
            textvariable=self.variavel_pesquisa,
            placeholder_text=(
                "Pesquisar por código, nome, "
                "professor base ou situação..."
            ),
            height=42,
            font=("Segoe UI", 14),
        )

        self.entry_pesquisa.grid(
            row=0,
            column=0,
            padx=(16, 10),
            pady=16,
            sticky="ew",
        )

        self.botao_limpar_pesquisa = ctk.CTkButton(
            barra,
            text="Limpar",
            command=self._limpar_pesquisa,
            width=90,
            height=42,
            fg_color="transparent",
            border_width=1,
            text_color=("gray20", "gray90"),
            hover_color=("gray85", "gray25"),
        )

        self.botao_limpar_pesquisa.grid(
            row=0,
            column=1,
            padx=(0, 16),
            pady=16,
        )

    # ---------------------------------------------------------

    def _criar_area_lista(self):

        self.cartao_lista = ctk.CTkFrame(
            self,
            corner_radius=12,
            border_width=1,
            border_color=(
                self.COR_BORDA_CLARA,
                self.COR_BORDA_ESCURA,
            ),
        )

        self.cartao_lista.grid(
            row=2,
            column=0,
            padx=28,
            pady=(0, 14),
            sticky="nsew",
        )

        self.cartao_lista.grid_columnconfigure(
            0,
            weight=1,
        )

        self.cartao_lista.grid_rowconfigure(
            1,
            weight=1,
        )

        self._criar_cabecalho_tabela()

        self.area_linhas = ctk.CTkScrollableFrame(
            self.cartao_lista,
            corner_radius=0,
            fg_color="transparent",
        )

        self.area_linhas.grid(
            row=1,
            column=0,
            sticky="nsew",
        )

        self.area_linhas.grid_columnconfigure(
            0,
            weight=1,
        )

    # ---------------------------------------------------------

    def _criar_cabecalho_tabela(self):

        cabecalho = ctk.CTkFrame(
            self.cartao_lista,
            height=50,
            corner_radius=0,
            fg_color=(
                self.COR_CABECALHO_CLARO,
                self.COR_CABECALHO_ESCURO,
            ),
        )

        cabecalho.grid(
            row=0,
            column=0,
            sticky="ew",
        )

        cabecalho.grid_propagate(False)

        cabecalho.grid_columnconfigure(0, weight=1, minsize=90)
        cabecalho.grid_columnconfigure(1, weight=3, minsize=220)
        cabecalho.grid_columnconfigure(2, weight=3, minsize=220)
        cabecalho.grid_columnconfigure(3, weight=1, minsize=110)
        cabecalho.grid_columnconfigure(4, weight=2, minsize=170)

        colunas = (
            ("Código", 0, "center"),
            ("Nome", 1, "w"),
            ("Professor Base", 2, "w"),
            ("Situação", 3, "center"),
            ("Ações", 4, "center"),
        )

        for texto, coluna, alinhamento in colunas:

            ctk.CTkLabel(
                cabecalho,
                text=texto,
                font=("Segoe UI", 13, "bold"),
                anchor=alinhamento,
            ).grid(
                row=0,
                column=coluna,
                padx=12,
                pady=14,
                sticky="ew",
            )

    # ---------------------------------------------------------

    def _criar_rodape(self):

        rodape = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        rodape.grid(
            row=3,
            column=0,
            padx=28,
            pady=(0, 20),
            sticky="ew",
        )

        rodape.grid_columnconfigure(
            0,
            weight=1,
        )

        self.label_total = ctk.CTkLabel(
            rodape,
            text="Total de turmas: 0",
            font=("Segoe UI", 13),
            text_color=(
                self.COR_TEXTO_SECUNDARIO_CLARO,
                self.COR_TEXTO_SECUNDARIO_ESCURO,
            ),
        )

        self.label_total.grid(
            row=0,
            column=0,
            sticky="w",
        )

    # ---------------------------------------------------------
    # Pesquisa
    # ---------------------------------------------------------

    def _limpar_pesquisa(self):

        self.variavel_pesquisa.set("")

    def _ao_alterar_pesquisa(
        self,
        *_,
    ):

        self._atualizar_lista()

    def _turmas_filtradas(self) -> list[Turma]:

        turmas = self.controller.listar()

        texto = (
            self.variavel_pesquisa
            .get()
            .strip()
            .lower()
        )

        if not texto:
            return turmas

        resultado = []

        for turma in turmas:

            conteudo = " ".join(
                [
                    turma.codigo or "",
                    turma.nome or "",
                    turma.professor_base or "",
                    turma.situacao or "",
                ]
            ).lower()

            if texto in conteudo:
                resultado.append(turma)

        return resultado

    # ---------------------------------------------------------
    # Atualização da tela
    # ---------------------------------------------------------

    def _atualizar_lista(self):

        for widget in self.area_linhas.winfo_children():
            widget.destroy()

        turmas = self._turmas_filtradas()

        if not turmas:

            self._mostrar_estado_vazio()

            self.label_total.configure(
                text="Total de turmas: 0",
            )

            return

        for indice, turma in enumerate(turmas):

            self._criar_linha(
                indice,
                turma,
            )

        self.label_total.configure(
            text=f"Total de turmas: {len(turmas)}",
        )

    def _mostrar_estado_vazio(self):

        frame = ctk.CTkFrame(
            self.area_linhas,
            fg_color="transparent",
            height=260,
        )

        frame.pack(
            fill="both",
            expand=True,
        )

        frame.pack_propagate(False)

        ctk.CTkLabel(
            frame,
            text="Nenhuma turma cadastrada",
            font=("Segoe UI", 22, "bold"),
        ).pack(
            pady=(70, 10),
        )

        ctk.CTkLabel(
            frame,
            text=(
                'Clique em "Nova Turma" '
                "para realizar o primeiro cadastro."
            ),
            font=("Segoe UI", 14),
            text_color=(
                self.COR_TEXTO_SECUNDARIO_CLARO,
                self.COR_TEXTO_SECUNDARIO_ESCURO,
            ),
        ).pack()

    # ---------------------------------------------------------
    # Linhas
    # ---------------------------------------------------------

    def _criar_linha(
        self,
        indice: int,
        turma: Turma,
    ):

        if indice % 2 == 0:

            cor = (
                self.COR_LINHA_CLARA,
                self.COR_LINHA_ESCURO,
            )

        else:

            cor = (
                self.COR_LINHA_ALTERNADA_CLARA,
                self.COR_LINHA_ALTERNADA_ESCURO,
            )

        linha = ctk.CTkFrame(
            self.area_linhas,
            fg_color=cor,
            corner_radius=0,
            height=54,
        )

        linha.pack(fill="x")
        linha.pack_propagate(False)

        linha.grid_columnconfigure(0, weight=1, minsize=90)
        linha.grid_columnconfigure(1, weight=3, minsize=220)
        linha.grid_columnconfigure(2, weight=3, minsize=220)
        linha.grid_columnconfigure(3, weight=1, minsize=110)
        linha.grid_columnconfigure(4, weight=2, minsize=170)

        self._criar_celula(
            linha,
            turma.codigo,
            0,
            "center",
        )

        self._criar_celula(
            linha,
            turma.nome,
            1,
            "w",
        )

        self._criar_celula(
            linha,
            turma.professor_base,
            2,
            "w",
        )

        self._criar_celula(
            linha,
            turma.situacao,
            3,
            "center",
        )

        self._criar_botoes(
            linha,
            turma,
        )

    def _criar_celula(
        self,
        master,
        texto,
        coluna,
        alinhamento,
    ):

        ctk.CTkLabel(
            master,
            text=texto,
            anchor=alinhamento,
            font=("Segoe UI", 13),
        ).grid(
            row=0,
            column=coluna,
            padx=12,
            sticky="ew",
        )

    # ---------------------------------------------------------
    # Botões de ação
    # ---------------------------------------------------------

    def _criar_botoes(
        self,
        master,
        turma: Turma,
    ):

        frame = ctk.CTkFrame(
            master,
            fg_color="transparent",
        )

        frame.grid(
            row=0,
            column=4,
            padx=8,
            pady=6,
        )

        editar = ctk.CTkButton(
            frame,
            text="Editar",
            width=70,
            height=32,
            fg_color=self.COR_PRINCIPAL,
            hover_color=self.COR_PRINCIPAL_HOVER,
            command=lambda t=turma: self._editar_turma(t),
        )

        editar.pack(
            side="left",
            padx=(0, 6),
        )

        excluir = ctk.CTkButton(
            frame,
            text="Excluir",
            width=70,
            height=32,
            fg_color=self.COR_PERIGO,
            hover_color=self.COR_PERIGO_HOVER,
            command=lambda t=turma: self._confirmar_exclusao(t),
        )

        excluir.pack(
            side="left",
        )

    # ---------------------------------------------------------
    # Cadastro
    # ---------------------------------------------------------

    def _abrir_nova_turma(self):

        TurmaDialog(
            master=self,
            ao_salvar=self._salvar_nova_turma,
        )

    def _salvar_nova_turma(
        self,
        dados: dict,
    ):

        self.controller.salvar(
            codigo=dados["codigo"],
            nome=dados["nome"],
            professor_base=dados["professor_base"],
            situacao=dados["situacao"],
            observacoes=dados.get(
                "observacoes",
                "",
            ),
        )

        self._atualizar_lista()

    # ---------------------------------------------------------
    # Edição
    # ---------------------------------------------------------

    def _editar_turma(
        self,
        turma: Turma,
    ):

        TurmaDialog(
            master=self,
            turma=turma,
            ao_salvar=self._salvar_edicao,
        )

    def _salvar_edicao(
        self,
        dados: dict,
    ):

        self.controller.salvar(
            turma_id=dados["id"],
            codigo=dados["codigo"],
            nome=dados["nome"],
            professor_base=dados["professor_base"],
            situacao=dados["situacao"],
            observacoes=dados.get(
                "observacoes",
                "",
            ),
        )

        self._atualizar_lista()

    # ---------------------------------------------------------
    # Exclusão
    # ---------------------------------------------------------

    def _confirmar_exclusao(
        self,
        turma: Turma,
    ):

        janela = ctk.CTkToplevel(self)

        janela.title("Excluir Turma")
        janela.geometry("420x190")
        janela.resizable(False, False)
        janela.transient(self)
        janela.grab_set()

        texto = ctk.CTkLabel(
            janela,
            text=(
                "Deseja realmente excluir\n\n"
                f"{turma.nome}?"
            ),
            font=("Segoe UI", 15),
            justify="center",
        )

        texto.pack(
            pady=(28, 18),
        )

        botoes = ctk.CTkFrame(
            janela,
            fg_color="transparent",
        )

        botoes.pack()

        ctk.CTkButton(
            botoes,
            text="Cancelar",
            width=110,
            command=janela.destroy,
        ).pack(
            side="left",
            padx=8,
        )

        ctk.CTkButton(
            botoes,
            text="Excluir",
            width=110,
            fg_color=self.COR_PERIGO,
            hover_color=self.COR_PERIGO_HOVER,
            command=lambda: self._excluir_turma(
                turma,
                janela,
            ),
        ).pack(
            side="left",
            padx=8,
        )

    def _excluir_turma(
        self,
        turma: Turma,
        janela,
    ):

        self.controller.excluir(
            turma.id,
        )

        janela.destroy()

        self._atualizar_lista()

    # ---------------------------------------------------------
    # Encerramento
    # ---------------------------------------------------------

    def destroy(self):

        try:
            self.controller.fechar()
        finally:
            super().destroy()

    # ---------------------------------------------------------
    # API pública
    # ---------------------------------------------------------

    def atualizar(self):

        self._atualizar_lista()

    def obter_turmas(self) -> list[Turma]:

        return self.controller.listar()

    def obter_turma(
        self,
        turma_id: int,
    ) -> Turma | None:

        return self.controller.buscar_por_id(
            turma_id,
        )

    def recarregar(self):

        self._atualizar_lista()

    def fechar(self):

        self.controller.fechar()

    def __del__(self):

        try:
            self.controller.fechar()
        except Exception:
            pass