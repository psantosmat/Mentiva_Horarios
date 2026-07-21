"""
Parte 1/8
"""
import customtkinter as ctk

from controllers.professor_controller import ProfessorController
from modelos import Professor

from interface.componentes.page_header import (
    PageHeader,
)
from interface.dialogs.professor_dialog import (
    ProfessorDialog,
)


class ProfessoresPage(ctk.CTkFrame):
    """
    Página de cadastro e gerenciamento de professores.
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

        self.controller = ProfessorController()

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

    def _criar_interface(self) -> None:
        """
        Monta todos os elementos visuais da página.
        """

        self._criar_cabecalho()
        self._criar_barra_pesquisa()
        self._criar_area_lista()
        self._criar_rodape()

    def _criar_cabecalho(self) -> None:
        """
        Cria o cabeçalho principal da página.
        """

        cabecalho = PageHeader(
            self,
            titulo="Professores",
            subtitulo=(
                "Cadastre e organize os professores "
                "utilizados na geração dos horários."
            ),
            texto_botao="+ Novo Professor",
            comando_botao=self._abrir_novo_professor,
        )

        cabecalho.grid(
            row=0,
            column=0,
            padx=28,
            pady=(26, 18),
            sticky="ew",
        )

    def _criar_barra_pesquisa(self) -> None:
        """
        Cria a área de pesquisa e os indicadores da listagem.
        """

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
                "Pesquisar por nome, nome no horário, "
                "tipo ou situação..."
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

    def _criar_area_lista(self) -> None:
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

    def _criar_cabecalho_tabela(self) -> None:
        """
        Cria os títulos das colunas da tabela.
        """

        cabecalho_tabela = ctk.CTkFrame(
            self.cartao_lista,
            height=50,
            corner_radius=0,
            fg_color=(
                self.COR_CABECALHO_CLARO,
                self.COR_CABECALHO_ESCURO,
            ),
        )

        cabecalho_tabela.grid(
            row=0,
            column=0,
            sticky="ew",
        )

        cabecalho_tabela.grid_propagate(False)

        cabecalho_tabela.grid_columnconfigure(
            0,
            weight=4,
            minsize=190,
        )

        cabecalho_tabela.grid_columnconfigure(
            1,
            weight=2,
            minsize=120,
        )

        cabecalho_tabela.grid_columnconfigure(
            2,
            weight=1,
            minsize=65,
        )

        cabecalho_tabela.grid_columnconfigure(
            3,
            weight=2,
            minsize=130,
        )

        cabecalho_tabela.grid_columnconfigure(
            4,
            weight=1,
            minsize=90,
        )

        cabecalho_tabela.grid_columnconfigure(
            5,
            weight=2,
            minsize=170,
        )

        colunas = (
            ("Nome", 0, "w"),
            ("Nome no horário", 1, "w"),
            ("CH", 2, "center"),
            ("Tipo", 3, "w"),
            ("Situação", 4, "center"),
            ("Ações", 5, "center"),
        )

        for texto, coluna, alinhamento in colunas:

            label = ctk.CTkLabel(
                cabecalho_tabela,
                text=texto,
                font=("Segoe UI", 13, "bold"),
                anchor=alinhamento,
            )

            label.grid(
                row=0,
                column=coluna,
                padx=12,
                pady=14,
                sticky="ew",
            )

    def _criar_rodape(self) -> None:
        """
        Cria o rodapé da página.
        """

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
            text="Total de professores: 0",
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

    def _limpar_pesquisa(self) -> None:
        self.variavel_pesquisa.set("")

    def _ao_alterar_pesquisa(
        self,
        *_,
    ) -> None:
        self._atualizar_lista()

    def _professores_filtrados(
        self,
    ) -> list[Professor]:

        professores = self.controller.listar()

        texto = (
            self.variavel_pesquisa
            .get()
            .strip()
            .lower()
        )

        if not texto:
            return professores

        resultado = []

        for professor in professores:

            campos = [
                professor.nome or "",
                professor.nome_horario or "",
                professor.tipo or "",
                professor.situacao or "",
                str(professor.carga_horaria),
            ]

            conteudo = " ".join(campos).lower()

            if texto in conteudo:
                resultado.append(professor)

        return resultado
    
    # ---------------------------------------------------------
    # Atualização da interface
    # ---------------------------------------------------------

    def _atualizar_lista(self) -> None:
        """
        Recria a tabela.
        """

        for widget in self.area_linhas.winfo_children():
            widget.destroy()

        professores = self._professores_filtrados()

        if not professores:

            self._mostrar_estado_vazio()

            self.label_total.configure(
                text="Total de professores: 0"
            )

            return

        for indice, professor in enumerate(
            professores
        ):
            self._criar_linha(
                indice,
                professor,
            )

        self.label_total.configure(
            text=(
                f"Total de professores: "
                f"{len(professores)}"
            )
        )

    def _mostrar_estado_vazio(self) -> None:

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

        titulo = ctk.CTkLabel(
            frame,
            text="Nenhum professor encontrado",
            font=(
                "Segoe UI",
                22,
                "bold",
            ),
        )

        titulo.pack(
            pady=(70, 10),
        )

        descricao = ctk.CTkLabel(
            frame,
            text=(
                "Clique em "
                "\"Novo Professor\" "
                "para realizar o primeiro cadastro."
            ),
            font=("Segoe UI", 14),
            text_color=(
                self.COR_TEXTO_SECUNDARIO_CLARO,
                self.COR_TEXTO_SECUNDARIO_ESCURO,
            ),
        )

        descricao.pack()

    # ---------------------------------------------------------
    # Linhas da tabela
    # ---------------------------------------------------------

    def _criar_linha(
        self,
        indice: int,
        professor: Professor,
    ) -> None:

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

        for coluna, peso, largura in (
            (0, 4, 190),
            (1, 2, 120),
            (2, 1, 65),
            (3, 2, 130),
            (4, 1, 90),
            (5, 2, 170),
        ):
            linha.grid_columnconfigure(
                coluna,
                weight=peso,
                minsize=largura,
            )

        self._criar_celula(
            linha,
            professor.nome,
            0,
            "w",
        )

        self._criar_celula(
            linha,
            professor.nome_horario,
            1,
            "w",
        )

        self._criar_celula(
            linha,
            str(professor.carga_horaria),
            2,
            "center",
        )

        self._criar_celula(
            linha,
            professor.tipo,
            3,
            "w",
        )

        self._criar_celula(
            linha,
            professor.situacao,
            4,
            "center",
        )

        self._criar_botoes(
            linha,
            professor,
        )

    def _criar_celula(
        self,
        master,
        texto,
        coluna,
        alinhamento,
    ) -> None:

        label = ctk.CTkLabel(
            master,
            text=texto,
            anchor=alinhamento,
            font=("Segoe UI", 13),
        )

        label.grid(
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
        professor: Professor,
    ) -> None:

        frame = ctk.CTkFrame(
            master,
            fg_color="transparent",
        )

        frame.grid(
            row=0,
            column=5,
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
            command=lambda p=professor: self._editar_professor(
                p
            ),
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
            command=lambda p=professor: self._confirmar_exclusao(
                p
            ),
        )

        excluir.pack(side="left")

    # ---------------------------------------------------------
    # Cadastro
    # ---------------------------------------------------------

    def _abrir_novo_professor(self) -> None:

        ProfessorDialog(
            master=self,
            ao_salvar=self._salvar_novo_professor,
        )

    def _salvar_novo_professor(
        self,
        dados: dict,
    ) -> None:

        self.controller.salvar(
            nome=dados["nome"],
            nome_horario=dados["nome_horario"],
            matricula=dados.get("matricula"),
            carga_horaria=dados["carga_horaria"],
            tipo=dados["tipo"],
            situacao=dados["situacao"],
            max_aulas_dia=dados["max_aulas_dia"],
            ativo=dados.get("ativo", True),
            observacoes=dados.get(
                "observacoes"
            ),
        )

        self._atualizar_lista()

    # ---------------------------------------------------------
    # Edição
    # ---------------------------------------------------------

    def _editar_professor(
        self,
        professor: Professor,
    ) -> None:

        ProfessorDialog(
            master=self,
            professor=professor,
            ao_salvar=self._salvar_edicao,
        )

    def _salvar_edicao(
        self,
        dados: dict,
    ) -> None:

        self.controller.salvar(
            professor_id=dados["id"],
            nome=dados["nome"],
            nome_horario=dados["nome_horario"],
            matricula=dados.get("matricula"),
            carga_horaria=dados["carga_horaria"],
            tipo=dados["tipo"],
            situacao=dados["situacao"],
            max_aulas_dia=dados["max_aulas_dia"],
            ativo=dados.get("ativo", True),
            observacoes=dados.get(
                "observacoes"
            ),
        )

        self._atualizar_lista()

    # ---------------------------------------------------------
    # Exclusão
    # ---------------------------------------------------------

    def _confirmar_exclusao(
        self,
        professor: Professor,
    ) -> None:

        janela = ctk.CTkToplevel(self)

        janela.title("Excluir Professor")
        janela.geometry("420x190")
        janela.resizable(False, False)
        janela.transient(self)
        janela.grab_set()

        texto = ctk.CTkLabel(
            janela,
            text=(
                "Deseja realmente excluir\n\n"
                f"{professor.nome}?"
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

        cancelar = ctk.CTkButton(
            botoes,
            text="Cancelar",
            width=110,
            command=janela.destroy,
        )

        cancelar.pack(
            side="left",
            padx=8,
        )

        confirmar = ctk.CTkButton(
            botoes,
            text="Excluir",
            width=110,
            fg_color=self.COR_PERIGO,
            hover_color=self.COR_PERIGO_HOVER,
            command=lambda: self._excluir_professor(
                professor,
                janela,
            ),
        )

        confirmar.pack(
            side="left",
            padx=8,
        )

    def _excluir_professor(
        self,
        professor: Professor,
        janela,
    ) -> None:

        self.controller.excluir(
            professor.id
        )

        janela.destroy()

        self._atualizar_lista()

    # ---------------------------------------------------------
    # Fechamento
    # ---------------------------------------------------------

    def destroy(self):

        try:
            self.controller.fechar()
        finally:
            super().destroy()

    # ---------------------------------------------------------
    # API pública
    # ---------------------------------------------------------

    def atualizar(self) -> None:
        """
        Atualiza a listagem de professores.
        """

        self._atualizar_lista()

    def obter_professores(
        self,
    ) -> list[Professor]:
        """
        Retorna os professores cadastrados.
        """

        return self.controller.listar()

    def obter_professor(
        self,
        professor_id: int,
    ) -> Professor | None:
        """
        Retorna um professor pelo ID.
        """

        return self.controller.buscar_por_id(
            professor_id
        )

    def recarregar(self) -> None:
        """
        Recarrega os dados da página.
        """

        self._atualizar_lista()

    def fechar(self) -> None:
        """
        Fecha os recursos utilizados pela página.
        """

        self.controller.fechar()

    def __del__(self):
        """
        Garante o fechamento do controller.
        """

        try:
            self.controller.fechar()
        except Exception:
            pass

