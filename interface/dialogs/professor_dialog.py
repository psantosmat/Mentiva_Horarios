"""
Diálogo de cadastro e edição de professores.
"""

from collections.abc import Callable

import customtkinter as ctk


class ProfessorDialog(ctk.CTkToplevel):
    """
    Janela modal utilizada para cadastrar ou editar professores.
    """

    TIPOS_PROFESSOR = (
        "Professor base",
        "Professor não base",
    )

    SITUACOES = (
        "Ativo",
        "Inativo",
    )

    def __init__(
        self,
        master,
        ao_salvar: Callable[[dict], None],
        professor: dict | None = None,
    ):
        super().__init__(master)

        self.ao_salvar = ao_salvar
        self.professor = professor
        self.modo_edicao = professor is not None

        self.title(
            "Editar professor"
            if self.modo_edicao
            else "Cadastrar professor"
        )

        self.geometry("620x650")
        self.minsize(580, 600)
        self.resizable(True, True)

        self.transient(master)
        self.grab_set()

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._criar_interface()
        self._carregar_dados()
        self._centralizar_janela()

        self.after(
            100,
            self.entry_nome.focus_set,
        )

        self.protocol(
            "WM_DELETE_WINDOW",
            self._fechar,
        )

    def _criar_interface(self):
        """
        Cria os componentes visuais do diálogo.
        """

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
                "Editar professor"
                if self.modo_edicao
                else "Novo professor"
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
                "Atualize os dados do professor."
                if self.modo_edicao
                else "Preencha os dados do novo professor."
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

        label_nome = ctk.CTkLabel(
            formulario,
            text="Nome completo *",
            font=("Segoe UI", 14, "bold"),
        )

        label_nome.grid(
            row=0,
            column=0,
            padx=20,
            pady=(20, 5),
            sticky="w",
        )

        self.entry_nome = ctk.CTkEntry(
            formulario,
            placeholder_text="Digite o nome completo",
            height=40,
        )

        self.entry_nome.grid(
            row=1,
            column=0,
            padx=20,
            pady=(0, 15),
            sticky="ew",
        )

        label_nome_horario = ctk.CTkLabel(
            formulario,
            text="Nome utilizado no horário *",
            font=("Segoe UI", 14, "bold"),
        )

        label_nome_horario.grid(
            row=2,
            column=0,
            padx=20,
            pady=(0, 5),
            sticky="w",
        )

        self.entry_nome_horario = ctk.CTkEntry(
            formulario,
            placeholder_text="Exemplo: Wagner",
            height=40,
        )

        self.entry_nome_horario.grid(
            row=3,
            column=0,
            padx=20,
            pady=(0, 15),
            sticky="ew",
        )

        label_carga_horaria = ctk.CTkLabel(
            formulario,
            text="Carga horária semanal *",
            font=("Segoe UI", 14, "bold"),
        )

        label_carga_horaria.grid(
            row=4,
            column=0,
            padx=20,
            pady=(0, 5),
            sticky="w",
        )

        self.entry_carga_horaria = ctk.CTkEntry(
            formulario,
            placeholder_text="Exemplo: 30",
            height=40,
        )

        self.entry_carga_horaria.grid(
            row=5,
            column=0,
            padx=20,
            pady=(0, 15),
            sticky="ew",
        )

        label_tipo = ctk.CTkLabel(
            formulario,
            text="Tipo de professor *",
            font=("Segoe UI", 14, "bold"),
        )

        label_tipo.grid(
            row=6,
            column=0,
            padx=20,
            pady=(0, 5),
            sticky="w",
        )

        self.combo_tipo = ctk.CTkComboBox(
            formulario,
            values=list(self.TIPOS_PROFESSOR),
            state="readonly",
            height=40,
        )

        self.combo_tipo.grid(
            row=7,
            column=0,
            padx=20,
            pady=(0, 15),
            sticky="ew",
        )

        self.combo_tipo.set(
            self.TIPOS_PROFESSOR[0]
        )

        label_situacao = ctk.CTkLabel(
            formulario,
            text="Situação *",
            font=("Segoe UI", 14, "bold"),
        )

        label_situacao.grid(
            row=8,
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
            row=9,
            column=0,
            padx=20,
            pady=(0, 15),
            sticky="ew",
        )

        self.combo_situacao.set(
            self.SITUACOES[0]
        )

        label_observacoes = ctk.CTkLabel(
            formulario,
            text="Observações",
            font=("Segoe UI", 14, "bold"),
        )

        label_observacoes.grid(
            row=10,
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
            row=11,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew",
        )

        self.label_erro = ctk.CTkLabel(
            container,
            text="",
            font=("Segoe UI", 13),
            text_color="#D32F2F",
            anchor="w",
            justify="left",
        )

        self.label_erro.grid(
            row=3,
            column=0,
            padx=30,
            pady=(0, 10),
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
            pady=(0, 25),
            sticky="ew",
        )

        botoes.grid_columnconfigure(
            0,
            weight=1,
        )

        botoes.grid_columnconfigure(
            1,
            weight=1,
        )

        self.botao_cancelar = ctk.CTkButton(
            botoes,
            text="Cancelar",
            command=self._fechar,
            height=42,
            fg_color="transparent",
            border_width=1,
            text_color=(
                "gray10",
                "gray90",
            ),
        )

        self.botao_cancelar.grid(
            row=0,
            column=0,
            padx=(0, 8),
            sticky="ew",
        )

        self.botao_salvar = ctk.CTkButton(
            botoes,
            text=(
                "Salvar alterações"
                if self.modo_edicao
                else "Cadastrar professor"
            ),
            command=self._salvar,
            height=42,
            font=("Segoe UI", 14, "bold"),
        )

        self.botao_salvar.grid(
            row=0,
            column=1,
            padx=(8, 0),
            sticky="ew",
        )

    def _carregar_dados(self):
        """
        Preenche o formulário quando o diálogo está no modo de edição.
        """

        if self.professor is None:
            return

        nome = str(
            self.professor.nome or ""
        )

        nome_horario = str(
            self.professor.nome_horario or ""
        )

        carga_horaria = (
            self.professor.carga_horaria
        )

        tipo = str(
            self.professor.tipo
            or self.TIPOS_PROFESSOR[0]
        )

        situacao = str(
            self.professor.situacao
            or self.SITUACOES[0]
        )

        observacoes = str(
            self.professor.observacoes or ""
        )

        self.entry_nome.insert(
            0,
            nome,
        )

        self.entry_nome_horario.insert(
            0,
            nome_horario,
        )

        self.entry_carga_horaria.insert(
            0,
            str(carga_horaria),
        )

        if tipo in self.TIPOS_PROFESSOR:
            self.combo_tipo.set(tipo)

        if situacao in self.SITUACOES:
            self.combo_situacao.set(situacao)

        self.text_observacoes.insert(
            "1.0",
            observacoes,
        )

    def _obter_dados(self) -> dict:
        """
        Obtém e normaliza os dados preenchidos no formulário.
        """

        dados = {
            "nome": self.entry_nome.get().strip(),
            "nome_horario": (
                self.entry_nome_horario
                .get()
                .strip()
            ),
            "carga_horaria": (
                self.entry_carga_horaria
                .get()
                .strip()
            ),
            "tipo": self.combo_tipo.get().strip(),
            "situacao": (
                self.combo_situacao
                .get()
                .strip()
            ),
            "max_aulas_dia": 6,
            "observacoes": (
                self.text_observacoes
                .get(
                    "1.0",
                    "end",
                )
                .strip()
            ),
        }

        if self.professor is not None:
            professor_id = self.professor.id

            if professor_id is not None:
                dados["id"] = professor_id

        return dados

    def _validar(self, dados: dict) -> bool:
        """
        Valida os campos obrigatórios do formulário.
        """

        self.label_erro.configure(
            text="",
        )

        if not dados["nome"]:
            self._mostrar_erro(
                "Informe o nome completo do professor.",
                self.entry_nome,
            )

            return False

        if len(dados["nome"]) < 3:
            self._mostrar_erro(
                "O nome completo deve possuir pelo menos 3 caracteres.",
                self.entry_nome,
            )

            return False

        if not dados["nome_horario"]:
            self._mostrar_erro(
                "Informe o nome que será utilizado no horário.",
                self.entry_nome_horario,
            )

            return False

        if len(dados["nome_horario"]) < 2:
            self._mostrar_erro(
                "O nome utilizado no horário deve possuir pelo menos 2 caracteres.",
                self.entry_nome_horario,
            )

            return False

        if not dados["carga_horaria"]:
            self._mostrar_erro(
                "Informe a carga horária semanal.",
                self.entry_carga_horaria,
            )

            return False

        try:
            carga_horaria = int(
                dados["carga_horaria"]
            )
        except ValueError:
            self._mostrar_erro(
                "A carga horária semanal deve ser um número inteiro.",
                self.entry_carga_horaria,
            )

            return False

        if carga_horaria <= 0:
            self._mostrar_erro(
                "A carga horária semanal deve ser maior que zero.",
                self.entry_carga_horaria,
            )

            return False

        if carga_horaria > 60:
            self._mostrar_erro(
                "A carga horária semanal não pode ser maior que 60.",
                self.entry_carga_horaria,
            )

            return False

        if dados["tipo"] not in self.TIPOS_PROFESSOR:
            self._mostrar_erro(
                "Selecione um tipo de professor válido."
            )

            return False

        if dados["situacao"] not in self.SITUACOES:
            self._mostrar_erro(
                "Selecione uma situação válida."
            )

            return False

        dados["carga_horaria"] = carga_horaria

        return True

    def _mostrar_erro(
        self,
        mensagem: str,
        campo=None,
    ):
        """
        Exibe uma mensagem de validação e posiciona o foco no campo.
        """

        self.label_erro.configure(
            text=mensagem,
        )

        if campo is not None:
            campo.focus_set()

    def _salvar(self):
        """
        Valida e encaminha os dados para a página responsável pelo CRUD.
        """

        dados = self._obter_dados()

        if not self._validar(dados):
            return

        try:
            resultado = self.ao_salvar(dados)

            if resultado is False:
                return

        except ValueError as erro:
            self._mostrar_erro(
                str(erro)
            )

            return

        except Exception as erro:
            self._mostrar_erro(
                f"Não foi possível salvar o professor: {erro}"
            )

            return

        self._fechar()

    def _centralizar_janela(self):
        """
        Centraliza o diálogo em relação à janela principal.
        """

        self.update_idletasks()

        largura = self.winfo_width()
        altura = self.winfo_height()

        largura_tela = self.winfo_screenwidth()
        altura_tela = self.winfo_screenheight()

        posicao_x = (
            largura_tela - largura
        ) // 2

        posicao_y = (
            altura_tela - altura
        ) // 2

        self.geometry(
            f"{largura}x{altura}"
            f"+{posicao_x}+{posicao_y}"
        )

    def _fechar(self):
        """
        Fecha o diálogo e libera a janela principal.
        """

        try:
            self.grab_release()
        except Exception:
            pass

        self.destroy()