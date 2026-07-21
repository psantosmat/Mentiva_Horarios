"""
Diálogo de cadastro e edição de turmas.
"""

from collections.abc import Callable

import customtkinter as ctk


class TurmaDialog(ctk.CTkToplevel):
    """
    Janela modal utilizada para cadastrar ou editar turmas.
    """

    SITUACOES = (
        "Ativa",
        "Inativa",
    )

    def __init__(
        self,
        master,
        ao_salvar: Callable[[dict], None],
        turma=None,
    ):
        super().__init__(master)

        self.ao_salvar = ao_salvar
        self.turma = turma
        self.modo_edicao = turma is not None

        self.title(
            "Editar turma"
            if self.modo_edicao
            else "Cadastrar turma"
        )

        self.geometry("620x560")
        self.minsize(580, 540)

        self.transient(master)
        self.grab_set()

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        self.grid_rowconfigure(
            0,
            weight=1,
        )

        self._criar_interface()
        self._carregar_dados()
        self._centralizar_janela()

        self.after(
            100,
            self.entry_codigo.focus_set,
        )

        self.protocol(
            "WM_DELETE_WINDOW",
            self._fechar,
        )

    def _criar_interface(self):

        container = ctk.CTkScrollableFrame(
            self,
            corner_radius=0,
        )

        container.grid(
            row=0,
            column=0,
            sticky="nsew",
        )

        container.grid_columnconfigure(
            0,
            weight=1,
        )

        titulo = ctk.CTkLabel(
            container,
            text=(
                "Editar turma"
                if self.modo_edicao
                else "Nova turma"
            ),
            font=("Segoe UI", 24, "bold"),
        )

        titulo.grid(
            row=0,
            column=0,
            padx=30,
            pady=(25, 5),
            sticky="w",
        )

        subtitulo = ctk.CTkLabel(
            container,
            text=(
                "Atualize os dados da turma."
                if self.modo_edicao
                else "Preencha os dados da nova turma."
            ),
            font=("Segoe UI", 14),
            text_color=("gray40", "gray70"),
        )

        subtitulo.grid(
            row=1,
            column=0,
            padx=30,
            pady=(0, 25),
            sticky="w",
        )

        formulario = ctk.CTkFrame(
            container,
        )

        formulario.grid(
            row=2,
            column=0,
            padx=30,
            pady=(0, 20),
            sticky="ew",
        )

        formulario.grid_columnconfigure(
            0,
            weight=1,
        )

        ctk.CTkLabel(
            formulario,
            text="Código *",
            font=("Segoe UI", 14, "bold"),
        ).grid(
            row=0,
            column=0,
            padx=20,
            pady=(20, 5),
            sticky="w",
        )

        self.entry_codigo = ctk.CTkEntry(
            formulario,
            height=40,
            placeholder_text="Ex.: 1A",
        )

        self.entry_codigo.grid(
            row=1,
            column=0,
            padx=20,
            pady=(0, 15),
            sticky="ew",
        )

        ctk.CTkLabel(
            formulario,
            text="Nome *",
            font=("Segoe UI", 14, "bold"),
        ).grid(
            row=2,
            column=0,
            padx=20,
            pady=(0, 5),
            sticky="w",
        )

        self.entry_nome = ctk.CTkEntry(
            formulario,
            height=40,
            placeholder_text="Ex.: 1º Ano A",
        )

        self.entry_nome.grid(
            row=3,
            column=0,
            padx=20,
            pady=(0, 15),
            sticky="ew",
        )

        ctk.CTkLabel(
            formulario,
            text="Professor Base",
            font=("Segoe UI", 14, "bold"),
        ).grid(
            row=4,
            column=0,
            padx=20,
            pady=(0, 5),
            sticky="w",
        )

        self.entry_professor = ctk.CTkEntry(
            formulario,
            height=40,
            placeholder_text="Ex.: Wagner",
        )

        self.entry_professor.grid(
            row=5,
            column=0,
            padx=20,
            pady=(0, 15),
            sticky="ew",
        )

        ctk.CTkLabel(
            formulario,
            text="Situação",
            font=("Segoe UI", 14, "bold"),
        ).grid(
            row=6,
            column=0,
            padx=20,
            pady=(0, 5),
            sticky="w",
        )

        self.combo_situacao = ctk.CTkComboBox(
            formulario,
            values=list(self.SITUACOES),
            state="readonly",
            height=40,
        )

        self.combo_situacao.grid(
            row=7,
            column=0,
            padx=20,
            pady=(0, 15),
            sticky="ew",
        )

        self.combo_situacao.set(
            self.SITUACOES[0]
        )

        ctk.CTkLabel(
            formulario,
            text="Observações",
            font=("Segoe UI", 14, "bold"),
        ).grid(
            row=8,
            column=0,
            padx=20,
            pady=(0, 5),
            sticky="w",
        )

        self.text_observacoes = ctk.CTkTextbox(
            formulario,
            height=100,
        )

        self.text_observacoes.grid(
            row=9,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew",
        )

        self.label_erro = ctk.CTkLabel(
            container,
            text="",
            text_color="#D32F2F",
            anchor="w",
        )

        self.label_erro.grid(
            row=3,
            column=0,
            padx=30,
            sticky="ew",
        )

        botoes = ctk.CTkFrame(
            container,
            fg_color="transparent",
        )

        botoes.grid(
            row=4,
            column=0,
            padx=30,
            pady=(15, 25),
            sticky="ew",
        )

        botoes.grid_columnconfigure(
            (0, 1),
            weight=1,
        )

        ctk.CTkButton(
            botoes,
            text="Cancelar",
            command=self._fechar,
            fg_color="transparent",
            border_width=1,
        ).grid(
            row=0,
            column=0,
            padx=(0, 8),
            sticky="ew",
        )

        ctk.CTkButton(
            botoes,
            text=(
                "Salvar alterações"
                if self.modo_edicao
                else "Cadastrar turma"
            ),
            command=self._salvar,
        ).grid(
            row=0,
            column=1,
            padx=(8, 0),
            sticky="ew",
        )

    def _carregar_dados(self):

        if self.turma is None:
            return

        self.entry_codigo.insert(
            0,
            self.turma.codigo,
        )

        self.entry_nome.insert(
            0,
            self.turma.nome,
        )

        self.entry_professor.insert(
            0,
            self.turma.professor_base,
        )

        self.combo_situacao.set(
            self.turma.situacao,
        )

        self.text_observacoes.insert(
            "1.0",
            self.turma.observacoes,
        )

    def _obter_dados(self):

        dados = {
            "codigo": self.entry_codigo.get().strip().upper(),
            "nome": self.entry_nome.get().strip(),
            "professor_base": self.entry_professor.get().strip(),
            "situacao": self.combo_situacao.get(),
            "observacoes": self.text_observacoes.get(
                "1.0",
                "end",
            ).strip(),
        }

        if self.turma and self.turma.id is not None:
            dados["id"] = self.turma.id

        return dados

    def _validar(self, dados):

        self.label_erro.configure(text="")

        if not dados["codigo"]:
            self._erro(
                "Informe o código da turma.",
                self.entry_codigo,
            )
            return False

        if not dados["nome"]:
            self._erro(
                "Informe o nome da turma.",
                self.entry_nome,
            )
            return False

        return True

    def _erro(
        self,
        mensagem,
        campo=None,
    ):
        self.label_erro.configure(
            text=mensagem,
        )

        if campo:
            campo.focus_set()

    def _salvar(self):

        dados = self._obter_dados()

        if not self._validar(dados):
            return

        try:
            self.ao_salvar(dados)
        except Exception as erro:
            self._erro(str(erro))
            return

        self._fechar()

    def _centralizar_janela(self):

        self.update_idletasks()

        largura = self.winfo_width()
        altura = self.winfo_height()

        x = (
            self.winfo_screenwidth()
            - largura
        ) // 2

        y = (
            self.winfo_screenheight()
            - altura
        ) // 2

        self.geometry(
            f"{largura}x{altura}+{x}+{y}"
        )

    def _fechar(self):

        try:
            self.grab_release()
        except Exception:
            pass

        self.destroy()