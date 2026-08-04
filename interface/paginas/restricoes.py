"""
Página de cadastro das restrições de horários dos professores.
"""

from __future__ import annotations

from typing import Any

import customtkinter as ctk

from controllers import ProfessorController
from controllers import RestricaoController

DIAS_SEMANA = (
    ("segunda", "Segunda-feira"),
    ("terca", "Terça-feira"),
    ("quarta", "Quarta-feira"),
    ("quinta", "Quinta-feira"),
    ("sexta", "Sexta-feira"),
)

QUANTIDADE_AULAS = 7

COR_FUNDO = "#F4F6F8"
COR_CARD = "#FFFFFF"
COR_PRIMARIA = "#1F6AA5"
COR_PRIMARIA_HOVER = "#17517D"
COR_SUCESSO = "#2E7D32"
COR_ERRO = "#C62828"
COR_TEXTO = "#263238"
COR_TEXTO_SECUNDARIO = "#607D8B"
COR_BORDA = "#D7DEE3"
COR_DISPONIVEL = "#E8F5E9"
COR_INDISPONIVEL = "#FFEBEE"


class RestricoesPage(ctk.CTkFrame):
    """
    Tela responsável pelo cadastro das indisponibilidades
    semanais dos professores.
    """

    def __init__(
        self,
        master: Any,
        **kwargs: Any,
    ) -> None:
        super().__init__(
            master,
            fg_color=COR_FUNDO,
            **kwargs,
        )

        self._professor_controller = ProfessorController()
        self._restricao_controller = RestricaoController()

        self._professores: list[Any] = []
        self._professores_por_nome: dict[str, Any] = {}
        self._professor_selecionado: Any | None = None

        self._variaveis_grade: dict[
            tuple[str, int],
            ctk.BooleanVar,
        ] = {}

        self._checkboxes_grade: dict[
            tuple[str, int],
            ctk.CTkCheckBox,
        ] = {}

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._construir_cabecalho()
        self._construir_conteudo()
        self._construir_rodape()

        self._carregar_professores()

    def _construir_cabecalho(self) -> None:
        """
        Cria o cabeçalho da página.
        """

        cabecalho = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )
        cabecalho.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=28,
            pady=(24, 16),
        )
        cabecalho.grid_columnconfigure(0, weight=1)

        titulo = ctk.CTkLabel(
            cabecalho,
            text="Restrições de Horários",
            text_color=COR_TEXTO,
            font=ctk.CTkFont(
                size=26,
                weight="bold",
            ),
            anchor="w",
        )
        titulo.grid(
            row=0,
            column=0,
            sticky="w",
        )

        subtitulo = ctk.CTkLabel(
            cabecalho,
            text=(
                "Selecione um professor e marque os horários "
                "em que ele está disponível."
            ),
            text_color=COR_TEXTO_SECUNDARIO,
            font=ctk.CTkFont(size=14),
            anchor="w",
        )
        subtitulo.grid(
            row=1,
            column=0,
            sticky="w",
            pady=(5, 0),
        )

    def _construir_conteudo(self) -> None:
        """
        Cria a área principal da página.
        """

        self._card = ctk.CTkFrame(
            self,
            fg_color=COR_CARD,
            corner_radius=12,
            border_width=1,
            border_color=COR_BORDA,
        )
        self._card.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=28,
            pady=(0, 16),
        )
        self._card.grid_columnconfigure(0, weight=1)
        self._card.grid_rowconfigure(2, weight=0)

        self._construir_seletor_professor()
        self._construir_legenda()
        self._construir_grade()

    def _construir_seletor_professor(self) -> None:
        """
        Cria o seletor de professor.
        """

        seletor_frame = ctk.CTkFrame(
            self._card,
            fg_color="transparent",
        )
        seletor_frame.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=24,
            pady=(22, 12),
        )
        seletor_frame.grid_columnconfigure(1, weight=1)

        label = ctk.CTkLabel(
            seletor_frame,
            text="Professor:",
            text_color=COR_TEXTO,
            font=ctk.CTkFont(
                size=14,
                weight="bold",
            ),
        )
        label.grid(
            row=0,
            column=0,
            sticky="w",
            padx=(0, 12),
        )

        self._professor_optionmenu = ctk.CTkOptionMenu(
            seletor_frame,
            values=["Carregando professores..."],
            command=self._ao_selecionar_professor,
            fg_color=COR_PRIMARIA,
            button_color=COR_PRIMARIA,
            button_hover_color=COR_PRIMARIA_HOVER,
            dropdown_fg_color=COR_CARD,
            dropdown_text_color=COR_TEXTO,
            text_color="#FFFFFF",
            height=38,
            dynamic_resizing=False,
        )
        self._professor_optionmenu.grid(
            row=0,
            column=1,
            sticky="ew",
        )

        self._professor_optionmenu.set("Carregando professores...")

    def _construir_legenda(self) -> None:
        """
        Cria a legenda da grade.
        """

        legenda = ctk.CTkFrame(
            self._card,
            fg_color="transparent",
        )
        legenda.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=24,
            pady=(0, 14),
        )

        texto = ctk.CTkLabel(
            legenda,
            text=("Marcado: disponível   •   " "Desmarcado: indisponível"),
            text_color=COR_TEXTO_SECUNDARIO,
            font=ctk.CTkFont(size=13),
            anchor="w",
        )
        texto.pack(side="left")

        self._status_label = ctk.CTkLabel(
            legenda,
            text="Selecione um professor.",
            text_color=COR_TEXTO_SECUNDARIO,
            font=ctk.CTkFont(size=13),
            anchor="e",
        )
        self._status_label.pack(side="right")

    def _construir_grade(self) -> None:
        """
        Cria a grade semanal de disponibilidade.

        As aulas são exibidas nas linhas e os dias
        da semana nas colunas.
        """

        container = ctk.CTkFrame(
            self._card,
            fg_color="transparent",
            corner_radius=0,
        )

        container.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=24,
            pady=(0, 14),
        )

        container.grid_columnconfigure(
            0,
            weight=1,
        )

        grade = ctk.CTkFrame(
            container,
            fg_color=COR_BORDA,
            corner_radius=8,
        )

        grade.grid(
            row=0,
            column=0,
            sticky="nsew",
        )

        # Coluna das aulas.
        grade.grid_columnconfigure(
            0,
            weight=1,
            minsize=90,
        )

        # Colunas dos dias da semana.
        for indice_dia in range(
            1,
            len(DIAS_SEMANA) + 1,
        ):
            grade.grid_columnconfigure(
                indice_dia,
                weight=1,
                minsize=105,
            )

        # Cabeçalho Aula.
        cabecalho_aula = ctk.CTkLabel(
            grade,
            text="Aula",
            fg_color="#E9EEF2",
            text_color=COR_TEXTO,
            font=ctk.CTkFont(
                size=12,
                weight="bold",
            ),
            height=34,
            corner_radius=0,
        )

        cabecalho_aula.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(1, 0),
            pady=1,
        )

        # Cabeçalhos dos dias.
        for indice_dia, (
            _codigo_dia,
            nome_dia,
        ) in enumerate(
            DIAS_SEMANA,
            start=1,
        ):
            cabecalho_dia = ctk.CTkLabel(
                grade,
                text=nome_dia,
                fg_color="#E9EEF2",
                text_color=COR_TEXTO,
                font=ctk.CTkFont(
                    size=12,
                    weight="bold",
                ),
                height=34,
                corner_radius=0,
            )

            cabecalho_dia.grid(
                row=0,
                column=indice_dia,
                sticky="nsew",
                padx=(1, 0),
                pady=1,
            )

        # Linhas das aulas.
        for numero_aula in range(
            1,
            QUANTIDADE_AULAS + 1,
        ):
            label_aula = ctk.CTkLabel(
                grade,
                text=f"{numero_aula}ª aula",
                fg_color=COR_CARD,
                text_color=COR_TEXTO,
                font=ctk.CTkFont(
                    size=12,
                    weight="bold",
                ),
                height=42,
                anchor="center",
            )

            label_aula.grid(
                row=numero_aula,
                column=0,
                sticky="nsew",
                padx=(1, 0),
                pady=(0, 1),
            )

            for indice_dia, (
                codigo_dia,
                _nome_dia,
            ) in enumerate(
                DIAS_SEMANA,
                start=1,
            ):
                variavel = ctk.BooleanVar(
                    value=True,
                )

                self._variaveis_grade[
                    (
                        codigo_dia,
                        numero_aula,
                    )
                ] = variavel

                celula = ctk.CTkFrame(
                    grade,
                    fg_color=COR_CARD,
                    corner_radius=0,
                    height=42,
                )

                celula.grid(
                    row=numero_aula,
                    column=indice_dia,
                    sticky="nsew",
                    padx=(1, 0),
                    pady=(0, 1),
                )

                celula.grid_propagate(False)

                celula.grid_columnconfigure(
                    0,
                    weight=1,
                )

                celula.grid_rowconfigure(
                    0,
                    weight=1,
                )

                checkbox = ctk.CTkCheckBox(
                    celula,
                    text="",
                    variable=variavel,
                    width=22,
                    checkbox_width=22,
                    checkbox_height=22,
                    border_width=2,
                    fg_color=COR_SUCESSO,
                    hover_color=COR_PRIMARIA,
                    border_color=COR_TEXTO_SECUNDARIO,
                    state="disabled",
                    command=(
                        lambda dia=codigo_dia,
                        aula=numero_aula:
                        self._atualizar_cor_celula(
                            dia,
                            aula,
                        )
                    ),
                )

                checkbox.grid(
                    row=0,
                    column=0,
                )

                self._checkboxes_grade[
                    (
                        codigo_dia,
                        numero_aula,
                    )
                ] = checkbox

        self._grade_frame = grade

    def _construir_rodape(self) -> None:
        """
        Cria os botões de ação.
        """

        rodape = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )
        rodape.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=28,
            pady=(0, 24),
        )
        rodape.grid_columnconfigure(0, weight=1)

        botoes_secundarios = ctk.CTkFrame(
            rodape,
            fg_color="transparent",
        )
        botoes_secundarios.grid(
            row=0,
            column=0,
            sticky="w",
        )

        self._botao_marcar_todos = ctk.CTkButton(
            botoes_secundarios,
            text="Marcar todos",
            command=self._marcar_todos,
            fg_color="transparent",
            hover_color="#E3F2FD",
            text_color=COR_PRIMARIA,
            border_width=1,
            border_color=COR_PRIMARIA,
            width=130,
            height=40,
            state="disabled",
        )
        self._botao_marcar_todos.pack(
            side="left",
            padx=(0, 10),
        )

        self._botao_desmarcar_todos = ctk.CTkButton(
            botoes_secundarios,
            text="Desmarcar todos",
            command=self._desmarcar_todos,
            fg_color="transparent",
            hover_color="#FFEBEE",
            text_color=COR_ERRO,
            border_width=1,
            border_color=COR_ERRO,
            width=150,
            height=40,
            state="disabled",
        )
        self._botao_desmarcar_todos.pack(
            side="left",
        )

        self._botao_salvar = ctk.CTkButton(
            rodape,
            text="Salvar restrições",
            command=self._salvar_restricoes,
            fg_color=COR_PRIMARIA,
            hover_color=COR_PRIMARIA_HOVER,
            text_color="#FFFFFF",
            width=170,
            height=42,
            state="disabled",
        )
        self._botao_salvar.grid(
            row=0,
            column=1,
            sticky="e",
        )

    def _carregar_professores(self) -> None:
        """
        Carrega os professores cadastrados.
        """

        try:
            professores = self._listar_professores()

            professores = [
                professor
                for professor in professores
                if self._professor_esta_ativo(professor)
            ]

            professores.sort(
                key=lambda professor: (self._obter_nome_professor(professor).casefold())
            )

            self._professores = professores
            self._professores_por_nome.clear()

            if not professores:
                self._professor_optionmenu.configure(
                    values=["Nenhum professor cadastrado"],
                    state="disabled",
                )
                self._professor_optionmenu.set("Nenhum professor cadastrado")
                self._mostrar_status(
                    "Cadastre um professor antes de definir restrições.",
                    erro=True,
                )
                return

            nomes: list[str] = []

            for professor in professores:
                nome = self._obter_nome_professor(professor)

                nome_exibicao = nome
                contador = 2

                while nome_exibicao in self._professores_por_nome:
                    nome_exibicao = f"{nome} ({contador})"
                    contador += 1

                nomes.append(nome_exibicao)
                self._professores_por_nome[nome_exibicao] = professor

            self._professor_optionmenu.configure(
                values=nomes,
                state="normal",
            )
            self._professor_optionmenu.set("Selecione um professor")

            self._mostrar_status(
                "Selecione um professor.",
                erro=False,
            )

        except Exception as erro:
            self._professor_optionmenu.configure(
                values=["Erro ao carregar professores"],
                state="disabled",
            )
            self._professor_optionmenu.set("Erro ao carregar professores")

            self._mostrar_status(
                f"Erro ao carregar professores: {erro}",
                erro=True,
            )

    def _listar_professores(self) -> list[Any]:
        """
        Compatibiliza a página com os nomes de métodos
        utilizados pelo ProfessorController.
        """

        if hasattr(
            self._professor_controller,
            "listar",
        ):
            return list(self._professor_controller.listar(apenas_ativos=True))

        if hasattr(
            self._professor_controller,
            "listarTodos",
        ):
            return list(self._professor_controller.listarTodos())

        if hasattr(
            self._professor_controller,
            "listar_todos",
        ):
            return list(self._professor_controller.listar_todos())

        raise AttributeError(
            "O ProfessorController não possui um método "
            "compatível para listar professores."
        )

    def _ao_selecionar_professor(
        self,
        nome_exibicao: str,
    ) -> None:
        """
        Carrega a disponibilidade semanal do
        professor selecionado.
        """

        professor = self._professores_por_nome.get(
            nome_exibicao
        )

        if professor is None:
            return

        self._professor_selecionado = professor
        self._habilitar_grade(True)

        try:
            professor_id = self._obter_id_professor(
                professor
            )

            disponibilidade = (
                self._restricao_controller
                .obter_disponibilidade(
                    professor_id
                )
            )

            for (
                codigo_dia,
                numero_aula,
            ), variavel in self._variaveis_grade.items():

                disponibilidade_dia = (
                    disponibilidade.get(
                        codigo_dia,
                        {},
                    )
                )

                disponivel = disponibilidade_dia.get(
                    numero_aula
                )

                if disponivel is None:
                    disponivel = disponibilidade_dia.get(
                        str(numero_aula),
                        True,
                    )

                variavel.set(
                    bool(disponivel)
                )

            self._atualizar_cores_grade()

            nome = self._obter_nome_professor(
                professor
            )

            self._mostrar_status(
                f"Disponibilidade de {nome} carregada.",
                erro=False,
            )

        except Exception as erro:
            self._definir_toda_grade(True)

            self._mostrar_status(
                (
                    "Não foi possível carregar a "
                    f"disponibilidade: {erro}"
                ),
                erro=True,
            )

    def _listar_restricoes(self) -> list[Any]:
        """
        Lista as restrições cadastradas.
        """

        professor_id = None

        if self._professor_selecionado is not None:
            professor_id = self._obter_id_professor(self._professor_selecionado)

        if hasattr(
            self._restricao_controller,
            "listar_por_professor",
        ):
            return list(self._restricao_controller.listar_por_professor(professor_id))

        if hasattr(
            self._restricao_controller,
            "listar",
        ):
            try:
                return list(
                    self._restricao_controller.listar(professor_id=professor_id)
                )
            except TypeError:
                return list(self._restricao_controller.listar())

        if hasattr(
            self._restricao_controller,
            "listarTodos",
        ):
            return list(self._restricao_controller.listarTodos())

        if hasattr(
            self._restricao_controller,
            "listar_todos",
        ):
            return list(self._restricao_controller.listar_todos())

        raise AttributeError(
            "O RestricaoController não possui um método "
            "compatível para listar restrições."
        )

    def _salvar_restricoes(self) -> None:
        """
        Salva toda a grade semanal de disponibilidade
        do professor selecionado.
        """

        if self._professor_selecionado is None:
            self._mostrar_status(
                "Selecione um professor.",
                erro=True,
            )
            return

        self._botao_salvar.configure(
            state="disabled",
            text="Salvando...",
        )

        self.update_idletasks()

        try:
            professor_id = self._obter_id_professor(
                self._professor_selecionado
            )

            disponibilidade: dict[
                str,
                dict[int, bool],
            ] = {}

            quantidade_indisponivel = 0

            for codigo_dia, _ in DIAS_SEMANA:
                disponibilidade[codigo_dia] = {}

                for numero_aula in range(
                    1,
                    QUANTIDADE_AULAS + 1,
                ):
                    disponivel = (
                        self._variaveis_grade[
                            (
                                codigo_dia,
                                numero_aula,
                            )
                        ].get()
                    )

                    disponibilidade[
                        codigo_dia
                    ][numero_aula] = disponivel

                    if not disponivel:
                        quantidade_indisponivel += 1

            self._restricao_controller.salvar_disponibilidade(
                professor_id,
                disponibilidade,
            )

            nome = self._obter_nome_professor(
                self._professor_selecionado
            )

            if quantidade_indisponivel == 0:
                mensagem = (
                    f"{nome} está disponível em todos "
                    "os horários."
                )
            elif quantidade_indisponivel == 1:
                mensagem = (
                    f"Disponibilidade de {nome} salva "
                    "com 1 horário indisponível."
                )
            else:
                mensagem = (
                    f"Disponibilidade de {nome} salva com "
                    f"{quantidade_indisponivel} horários "
                    "indisponíveis."
                )

            self._mostrar_status(
                mensagem,
                erro=False,
            )

        except Exception as erro:
            self._mostrar_status(
                (
                    "Erro ao salvar a disponibilidade: "
                    f"{erro}"
                ),
                erro=True,
            )

        finally:
            self._botao_salvar.configure(
                state="normal",
                text="Salvar restrições",
            )

    def _cadastrar_restricao(
        self,
        professor_id: int,
        dia_semana: str,
        aula: int,
    ) -> Any:
        """
        Cadastra uma indisponibilidade.
        """

        metodo = getattr(
            self._restricao_controller,
            "salvar",
            None,
        )

        if metodo is None:
            raise AttributeError("O RestricaoController não possui o " "método salvar.")

        tentativas = (
            lambda: metodo(
                professor_id=professor_id,
                dia_semana=dia_semana,
                aula=aula,
            ),
            lambda: metodo(
                professor_id=professor_id,
                dia=dia_semana,
                numero_aula=aula,
            ),
            lambda: metodo(
                professor_id,
                dia_semana,
                aula,
            ),
        )

        ultimo_erro: TypeError | None = None

        for tentativa in tentativas:
            try:
                return tentativa()
            except TypeError as erro:
                ultimo_erro = erro

        if ultimo_erro is not None:
            raise ultimo_erro

        raise RuntimeError("Não foi possível cadastrar a restrição.")

    def _remover_restricao(
        self,
        restricao: Any,
    ) -> None:
        """
        Remove uma restrição existente.
        """

        metodo = getattr(
            self._restricao_controller,
            "remover",
            None,
        )

        if metodo is None:
            metodo = getattr(
                self._restricao_controller,
                "excluir",
                None,
            )

        if metodo is None:
            raise AttributeError(
                "O RestricaoController não possui um " "método para remover restrições."
            )

        restricao_id = self._obter_valor(
            restricao,
            "id",
        )

        if restricao_id is not None:
            try:
                metodo(restricao_id)
                return
            except TypeError:
                pass

        metodo(restricao)

    def _marcar_todos(self) -> None:
        """
        Marca todos os horários como disponíveis.
        """

        self._definir_toda_grade(True)
        self._mostrar_status(
            "Todos os horários foram marcados como disponíveis.",
            erro=False,
        )

    def _desmarcar_todos(self) -> None:
        """
        Marca todos os horários como indisponíveis.
        """

        self._definir_toda_grade(False)
        self._mostrar_status(
            "Todos os horários foram marcados como indisponíveis.",
            erro=False,
        )

    def _definir_toda_grade(
        self,
        disponivel: bool,
    ) -> None:
        """
        Define o estado de todos os horários.
        """

        for variavel in self._variaveis_grade.values():
            variavel.set(disponivel)

        self._atualizar_cores_grade()

    def _habilitar_grade(
        self,
        habilitada: bool,
    ) -> None:
        """
        Habilita ou desabilita os controles da grade.
        """

        estado = "normal" if habilitada else "disabled"

        for checkbox in self._checkboxes_grade.values():
            checkbox.configure(state=estado)

        self._botao_marcar_todos.configure(state=estado)
        self._botao_desmarcar_todos.configure(state=estado)
        self._botao_salvar.configure(state=estado)

    def _atualizar_cores_grade(self) -> None:
        """
        Atualiza as cores de todas as células.
        """

        for codigo_dia, numero_aula in self._variaveis_grade:
            self._atualizar_cor_celula(
                codigo_dia,
                numero_aula,
            )

    def _atualizar_cor_celula(
        self,
        codigo_dia: str,
        numero_aula: int,
    ) -> None:
        """
        Atualiza visualmente uma célula da grade.
        """

        variavel = self._variaveis_grade.get((codigo_dia, numero_aula))

        checkbox = self._checkboxes_grade.get((codigo_dia, numero_aula))

        if variavel is None or checkbox is None:
            return

        celula = checkbox.master

        if variavel.get():
            celula.configure(fg_color=COR_DISPONIVEL)
        else:
            celula.configure(fg_color=COR_INDISPONIVEL)

    def _mostrar_status(
        self,
        mensagem: str,
        erro: bool,
    ) -> None:
        """
        Exibe uma mensagem de status na página.
        """

        self._status_label.configure(
            text=mensagem,
            text_color=(COR_ERRO if erro else COR_SUCESSO),
        )

    @staticmethod
    def _obter_valor(
        objeto: Any,
        atributo: str,
    ) -> Any:
        """
        Obtém um valor de um objeto ou dicionário.
        """

        if isinstance(objeto, dict):
            return objeto.get(atributo)

        return getattr(
            objeto,
            atributo,
            None,
        )

    def _obter_id_professor(
        self,
        professor: Any,
    ) -> int:
        """
        Obtém o identificador do professor.
        """

        professor_id = self._obter_valor(
            professor,
            "id",
        )

        if professor_id is None:
            raise ValueError("O professor selecionado não possui ID.")

        return int(professor_id)

    def _obter_nome_professor(
        self,
        professor: Any,
    ) -> str:
        """
        Obtém o nome do professor.
        """

        nome = self._obter_valor(
            professor,
            "nome",
        )

        if nome is None:
            return "Professor sem nome"

        return str(nome).strip()

    def _professor_esta_ativo(
        self,
        professor: Any,
    ) -> bool:
        """
        Verifica se o professor está ativo.
        """

        ativo = self._obter_valor(
            professor,
            "ativo",
        )

        if ativo is None:
            return True

        return bool(ativo)

    @staticmethod
    def _normalizar_dia(
        dia: Any,
    ) -> str:
        """
        Normaliza diferentes representações dos dias.
        """

        if dia is None:
            return ""

        texto = str(dia).strip().casefold()

        substituicoes = {
            "á": "a",
            "à": "a",
            "ã": "a",
            "â": "a",
            "é": "e",
            "ê": "e",
            "í": "i",
            "ó": "o",
            "ô": "o",
            "õ": "o",
            "ú": "u",
            "ç": "c",
            "_": "-",
        }

        for origem, destino in substituicoes.items():
            texto = texto.replace(
                origem,
                destino,
            )

        mapa = {
            "segunda": "segunda",
            "segunda-feira": "segunda",
            "seg": "segunda",
            "1": "segunda",
            "terca": "terca",
            "terca-feira": "terca",
            "ter": "terca",
            "2": "terca",
            "quarta": "quarta",
            "quarta-feira": "quarta",
            "qua": "quarta",
            "3": "quarta",
            "quinta": "quinta",
            "quinta-feira": "quinta",
            "qui": "quinta",
            "4": "quinta",
            "sexta": "sexta",
            "sexta-feira": "sexta",
            "sex": "sexta",
            "5": "sexta",
        }

        return mapa.get(
            texto,
            texto,
        )
