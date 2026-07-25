"""
Serviço de auditoria das grades da escola.
"""

from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import TypeAlias

from repository.restricao_repository import (
    RestricaoRepository,
)


GradeTurma: TypeAlias = dict[str, dict[int, str]]

GradesEscola: TypeAlias = dict[
    str,
    GradeTurma,
]

LotacoesEscola: TypeAlias = dict[
    str,
    dict[str, int],
]


@dataclass
class ResultadoAuditoria:
    """
    Armazena o resultado completo da auditoria.
    """

    erros: list[str] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)
    verificacoes: list[str] = field(default_factory=list)

    @property
    def sucesso(self) -> bool:
        """
        Informa se a grade passou em todas as validações.
        """
        return not self.erros

    def adicionar_erro(self, mensagem: str) -> None:
        """
        Registra um erro de auditoria.
        """
        self.erros.append(mensagem)

    def adicionar_aviso(self, mensagem: str) -> None:
        """
        Registra um aviso que não invalida a grade.
        """
        self.avisos.append(mensagem)

    def adicionar_verificacao(self, mensagem: str) -> None:
        """
        Registra uma verificação concluída.
        """
        self.verificacoes.append(mensagem)

    def gerar_relatorio(self) -> str:
        """
        Gera o relatório textual da auditoria.
        """
        linhas = [
            "",
            "=" * 64,
            "AUDITORIA DA GRADE ESCOLAR",
            "=" * 64,
        ]

        for verificacao in self.verificacoes:
            linhas.append(
                f"✓ {verificacao}"
            )

        if self.avisos:
            linhas.extend(
                [
                    "",
                    "AVISOS",
                    "-" * 64,
                ]
            )

            for aviso in self.avisos:
                linhas.append(
                    f"⚠ {aviso}"
                )

        if self.erros:
            linhas.extend(
                [
                    "",
                    "ERROS ENCONTRADOS",
                    "-" * 64,
                ]
            )

            for erro in self.erros:
                linhas.append(
                    f"✗ {erro}"
                )

        linhas.extend(
            [
                "",
                "=" * 64,
            ]
        )

        if self.sucesso:
            linhas.append(
                "GRADE AUDITADA COM SUCESSO."
            )
        else:
            linhas.append(
                "GRADE REPROVADA NA AUDITORIA."
            )

        linhas.append(
            "=" * 64
        )

        return "\n".join(linhas)


class AuditoriaService:
    """
    Audita as grades geradas para todas as turmas.
    """

    DIAS = (
        "SEG",
        "TER",
        "QUA",
        "QUI",
        "SEX",
    )

    AULAS = tuple(
        range(1, 8)
    )

    AULAS_PP = {
        1,
        2,
        3,
        4,
    }

    TOTAL_AULAS_TURMA = 35

    @classmethod
    def auditar(
        cls,
        grades: GradesEscola,
        lotacoes: LotacoesEscola,
    ) -> ResultadoAuditoria:
        """
        Executa todas as verificações da grade.
        """
        resultado = ResultadoAuditoria()

        cls._auditar_turmas_existentes(
            grades,
            lotacoes,
            resultado,
        )

        cls._auditar_preenchimento(
            grades,
            lotacoes,
            resultado,
        )

        cls._auditar_cargas_por_turma(
            grades,
            lotacoes,
            resultado,
        )

        cls._auditar_lotacoes(
            grades,
            lotacoes,
            resultado,   
        )

        cls._auditar_choques(
            grades,
            resultado,
        )

        cls._auditar_disponibilidades(
            grades,
            lotacoes,
            resultado,
        )

        cls._auditar_pp_base(
            grades,
            lotacoes,
            resultado,
        )

        cls._auditar_maximo_diario(
            grades,
            lotacoes,
            resultado,
        )

        cls._auditar_carga_total_professores(
            grades,
            lotacoes,
            resultado,
        )

        return resultado

    @classmethod
    def _auditar_turmas_existentes(
        cls,
        grades: GradesEscola,
        lotacoes: LotacoesEscola,
        resultado: ResultadoAuditoria,
    ) -> None:
        """
        Confere se todas as turmas possuem grade.
        """
        turmas_esperadas = set(
            lotacoes
        )

        turmas_geradas = set(
            grades
        )

        turmas_ausentes = (
            turmas_esperadas
            - turmas_geradas
        )

        turmas_inesperadas = (
            turmas_geradas
            - turmas_esperadas
        )

        for turma in sorted(
            turmas_ausentes
        ):
            resultado.adicionar_erro(
                f"A turma {turma} não possui grade."
            )

        for turma in sorted(
            turmas_inesperadas
        ):
            resultado.adicionar_erro(
                f"A grade possui a turma desconhecida "
                f"{turma}."
            )

        if (
            not turmas_ausentes
            and not turmas_inesperadas
        ):
            resultado.adicionar_verificacao(
                "Todas as turmas esperadas possuem grade."
            )

    @classmethod
    def _auditar_preenchimento(
        cls,
        grades: GradesEscola,
        lotacoes: LotacoesEscola,
        resultado: ResultadoAuditoria,
    ) -> None:
        """
        Confere os 35 horários de cada turma.
        """
        encontrou_erro = False

        for turma in lotacoes:
            grade = grades.get(
                turma
            )

            if grade is None:
                continue

            quantidade_preenchida = 0

            for dia in cls.DIAS:
                grade_dia = grade.get(
                    dia
                )

                if grade_dia is None:
                    encontrou_erro = True

                    resultado.adicionar_erro(
                        f"Turma {turma}: o dia {dia} "
                        "não foi encontrado."
                    )

                    continue

                for aula in cls.AULAS:
                    professor = grade_dia.get(
                        aula
                    )

                    if not professor:
                        encontrou_erro = True

                        resultado.adicionar_erro(
                            f"Turma {turma}: horário vazio "
                            f"em {dia}, aula {aula}."
                        )

                        continue

                    quantidade_preenchida += 1

            if (
                quantidade_preenchida
                != cls.TOTAL_AULAS_TURMA
            ):
                encontrou_erro = True

                resultado.adicionar_erro(
                    f"Turma {turma}: possui "
                    f"{quantidade_preenchida} aulas "
                    f"preenchidas, mas deveria possuir "
                    f"{cls.TOTAL_AULAS_TURMA}."
                )

        if not encontrou_erro:
            resultado.adicionar_verificacao(
                "Todas as turmas possuem exatamente "
                "35 horários preenchidos."
            )

    @classmethod
    def _auditar_cargas_por_turma(
        cls,
        grades: GradesEscola,
        lotacoes: LotacoesEscola,
        resultado: ResultadoAuditoria,
    ) -> None:
        """
        Confere a carga de cada professor em cada turma.
        """
        encontrou_erro = False

        for turma, lotacao in lotacoes.items():
            grade = grades.get(turma)

            if grade is None:
                continue

            contagem = Counter(
                professor
                for dia in cls.DIAS
                for professor in grade.get(
                    dia,
                    {},
                ).values()
            )

            professores_esperados = set(lotacao)
            professores_encontrados = set(contagem)

            professores_inesperados = (
                professores_encontrados
                - professores_esperados
            )

            for professor in sorted(
                professores_inesperados
            ):
                encontrou_erro = True

                resultado.adicionar_erro(
                    f"Turma {turma}: {professor} aparece "
                    "na grade, mas não possui lotação "
                    "nessa turma."
                )

            for professor, carga_esperada in lotacao.items():

                carga_encontrada = contagem.get(
                    professor,
                    0,
                )

                if (
                    carga_encontrada
                    == carga_esperada
                ):
                    continue

                encontrou_erro = True

                resultado.adicionar_erro(
                    f"Turma {turma}: {professor} possui "
                    f"{carga_encontrada} aulas na grade, "
                    f"mas sua lotação exige "
                    f"{carga_esperada}."
                )

        if not encontrou_erro:
            resultado.adicionar_verificacao(
                "As cargas horárias por turma estão corretas."
            )

    @classmethod
    def _auditar_lotacoes(
        cls,
        grades: GradesEscola,
        lotacoes: LotacoesEscola,
        resultado: ResultadoAuditoria,
    ) -> None:
        """
        Auditoria das lotações oficiais.
        """
        pass       

    @classmethod
    def _auditar_choques(
        cls,
        grades: GradesEscola,
        resultado: ResultadoAuditoria,
    ) -> None:
        """
        Identifica professores em duas turmas no mesmo horário.
        """
        encontrou_erro = False

        for dia in cls.DIAS:
            for aula in cls.AULAS:
                ocupacoes: dict[
                    str,
                    list[str],
                ] = defaultdict(
                    list
                )

                for turma, grade in grades.items():
                    professor = grade.get(
                        dia,
                        {},
                    ).get(
                        aula
                    )

                    if professor:
                        ocupacoes[
                            professor
                        ].append(
                            turma
                        )

                for professor, turmas in (
                    ocupacoes.items()
                ):
                    if len(turmas) <= 1:
                        continue

                    encontrou_erro = True

                    resultado.adicionar_erro(
                        f"Choque: {professor} aparece nas "
                        f"turmas {', '.join(sorted(turmas))} "
                        f"em {dia}, aula {aula}."
                    )

        if not encontrou_erro:
            resultado.adicionar_verificacao(
                "Não existem choques entre professores."
            )

    @classmethod
    def _auditar_disponibilidades(
        cls,
        grades: GradesEscola,
        lotacoes: LotacoesEscola,
        resultado: ResultadoAuditoria,
    ) -> None:
        """
        Confere se os professores respeitam os horários permitidos.
        """
        encontrou_erro = False

        restricoes = (
            RestricaoRepository.listar()
        )

        for professor, regras in restricoes.items():
            if not cls._professor_esta_lotado(
                professor,
                lotacoes,
            ):
                continue

            for regra in regras:
                if (
                    regra.get("tipo")
                    != "disponibilidade"
                ):
                    continue

                horarios = regra.get(
                    "horarios"
                )

                if horarios is None:
                    encontrou_erro = True

                    resultado.adicionar_erro(
                        f"A disponibilidade de {professor} "
                        "não possui horários cadastrados."
                    )

                    continue

                horarios_permitidos = set(
                    horarios
                )

                for (
                    turma,
                    dia,
                    aula,
                ) in cls._ocupacoes_professor(
                    professor,
                    grades,
                ):
                    if (
                        dia,
                        aula,
                    ) in horarios_permitidos:
                        continue

                    encontrou_erro = True

                    resultado.adicionar_erro(
                        f"Disponibilidade: {professor} está "
                        f"na turma {turma}, em {dia}, "
                        f"aula {aula}, fora dos horários "
                        "permitidos."
                    )

        if not encontrou_erro:
            resultado.adicionar_verificacao(
                "As disponibilidades dos professores "
                "foram respeitadas."
            )

    @classmethod
    def _obter_turma_base(
        cls,
        professor: str,
        lotacoes: LotacoesEscola,
    ) -> str | None:
        """
        Localiza a turma em que o professor possui
        a maior carga horária.
        """
        turma_base = None
        maior_carga = 0

        for turma, professores in lotacoes.items():
            carga = professores.get(professor, 0)

            if carga > maior_carga:
                maior_carga = carga
                turma_base = turma

        return turma_base

    @classmethod
    def _auditar_pp_base(
        cls,
        grades: GradesEscola,
        lotacoes: LotacoesEscola,
        resultado: ResultadoAuditoria,
    ) -> None:
        """
        Confere o mínimo e o máximo de aulas no PP
        somente na turma-base do professor.
        """
        encontrou_erro = False

        restricoes = RestricaoRepository.listar()

        for professor, regras in restricoes.items():
            if not cls._professor_esta_lotado(
                professor,
                lotacoes,
            ):
                continue

            turma_base = cls._obter_turma_base(
                professor,
                lotacoes,
            )

            if turma_base is None:
                continue

            carga_base = lotacoes[turma_base].get(
                professor,
                0,
            )

            for regra in regras:
                if regra.get("tipo") != "pp_base":
                    continue

                minimo = int(
                    regra.get(
                        "minimo",
                        14,
                    )
                )

                maximo = int(
                    regra.get(
                        "maximo",
                        16,
                    )
                )

                # Não aplica PP base em lotações isoladas.
                if carga_base < minimo:
                    continue
                quantidade_pp = sum(
                    1
                    for aulas_do_dia in grades.get(
                        turma_base,
                        {},
                    ).values()
                    for aula, professor_aula in aulas_do_dia.items()
                    if professor_aula == professor
                    and aula in cls.AULAS_PP
)

                if minimo <= quantidade_pp <= maximo:
                    continue

                encontrou_erro = True

                resultado.adicionar_erro(
                    f"PP base: {professor} possui "
                    f"{quantidade_pp} aulas no PP na turma "
                    f"{turma_base}, mas deveria possuir "
                    f"entre {minimo} e {maximo}."
                )

        

        for professor, regras in restricoes.items():
            if not cls._professor_esta_lotado(
                professor,
                lotacoes,
            ):
                continue

            for regra in regras:
                if regra.get("tipo") != "pp_base":
                    continue

                minimo = int(
                    regra.get(
                        "minimo",
                        14,
                    )
                )

                maximo = int(
                    regra.get(
                        "maximo",
                        16,
                    )
                )

                quantidade_pp = sum(
                    1
                    for _, _, aula
                    in cls._ocupacoes_professor(
                        professor,
                        grades,
                    )
                    if aula in cls.AULAS_PP
                )

                if (
                    minimo
                    <= quantidade_pp
                    <= maximo
                ):
                    continue

                encontrou_erro = True

                resultado.adicionar_erro(
                    f"PP base: {professor} possui "
                    f"{quantidade_pp} aulas no PP na turma "
                    f"{turma_base}, mas deveria possuir "
                    f"entre {minimo} e {maximo}."
                )

        if not encontrou_erro:
            resultado.adicionar_verificacao(
                "Os limites de aulas no PP dos "
                "professores-base foram respeitados."
            )

    @classmethod
    def _auditar_maximo_diario(
        cls,
        grades: GradesEscola,
        lotacoes: LotacoesEscola,
        resultado: ResultadoAuditoria,
    ) -> None:
        """
        Confere o limite diário de todos os professores.

        Regra padrão:
            máximo de 6 aulas por dia.

        Exceções:
            utilizam o valor cadastrado na restrição
            "maximo_diario".
        """
        encontrou_erro = False

        restricoes = RestricaoRepository.listar()

        professores = {
            professor
            for lotacao in lotacoes.values()
            for professor in lotacao
        }

        for professor in sorted(professores):

            maximo = 6

            for regra in restricoes.get(professor, []):
                if regra.get("tipo") == "maximo_diario":
                    maximo = int(
                        regra.get("maximo", 6)
                    )
                    break

            contagem_dia = Counter(
                dia
                for _, dia, _
                in cls._ocupacoes_professor(
                    professor,
                    grades,
                )
            )

            for dia in cls.DIAS:

                quantidade = contagem_dia.get(
                    dia,
                    0,
                )

                if quantidade <= maximo:
                    continue

                encontrou_erro = True

                resultado.adicionar_erro(
                    f"Máximo diário: {professor} possui "
                    f"{quantidade} aulas em {dia}, "
                    f"mas o limite é {maximo}."
                )

        if not encontrou_erro:
            resultado.adicionar_verificacao(
                "Os limites diários dos professores foram respeitados."
            )

    @classmethod
    def _auditar_carga_total_professores(
        cls,
        grades: GradesEscola,
        lotacoes: LotacoesEscola,
        resultado: ResultadoAuditoria,
    ) -> None:
        """
        Confere a carga total semanal de cada professor.
        """
        encontrou_erro = False

        carga_esperada: Counter[str] = Counter()

        for lotacao in lotacoes.values():
            for professor, quantidade in lotacao.items():
                carga_esperada[
                    professor
                ] += quantidade

        carga_encontrada: Counter[str] = Counter()

        for grade in grades.values():
            for dia in cls.DIAS:
                for professor in grade.get(
                    dia,
                    {},
                ).values():
                    carga_encontrada[
                        professor
                    ] += 1

        professores = (
            set(carga_esperada)
            | set(carga_encontrada)
        )

        for professor in sorted(
            professores
        ):
            esperada = carga_esperada.get(
                professor,
                0,
            )

            encontrada = carga_encontrada.get(
                professor,
                0,
            )

            if esperada == encontrada:
                continue

            encontrou_erro = True

            resultado.adicionar_erro(
                f"Carga total: {professor} possui "
                f"{encontrada} aulas na grade, mas "
                f"deveria possuir {esperada}."
            )

        if not encontrou_erro:
            resultado.adicionar_verificacao(
                "As cargas semanais totais dos "
                "professores estão corretas."
            )

    @classmethod
    def _ocupacoes_professor(
        cls,
        professor: str,
        grades: GradesEscola,
    ) -> list[tuple[str, str, int]]:
        """
        Retorna turma, dia e aula de todas as ocupações
        de um professor.
        """
        ocupacoes: list[
            tuple[str, str, int]
        ] = []

        for turma, grade in grades.items():
            for dia in cls.DIAS:
                for aula, nome_professor in grade.get(
                    dia,
                    {},
                ).items():
                    if nome_professor != professor:
                        continue

                    ocupacoes.append(
                        (
                            turma,
                            dia,
                            aula,
                        )
                    )

        return ocupacoes

    @staticmethod
    def _professor_esta_lotado(
        professor: str,
        lotacoes: LotacoesEscola,
    ) -> bool:
        """
        Informa se o professor aparece em alguma lotação.
        """
        return any(
            professor in lotacao
            for lotacao in lotacoes.values()
        )

def _auditar_lotacoes(
    self,
    grades,
    lotacoes,
    resultado,
):
    """
    Confere se cada professor recebeu exatamente a
    quantidade de aulas prevista na lotação oficial
    de cada turma.
    """
    from collections import Counter

    for turma, grade in grades.items():

        previsto = lotacoes[turma]
        encontrado = Counter()

        for dia in self.DIAS:
            for aula in self.AULAS:
                professor = grade[dia][aula]
                encontrado[professor] += 1

        # Professores esperados
        for professor, carga in previsto.items():

            recebido = encontrado.get(
                professor,
                0,
            )

            if recebido != carga:
                resultado.erros.append(
                    (
                        f"Lotação: turma {turma}, "
                        f"{professor} recebeu "
                        f"{recebido} aulas, "
                        f"esperado {carga}."
                    )
                )

        # Professores não previstos
        for professor in encontrado:

            if professor not in previsto:
                resultado.erros.append(
                    (
                        f"Lotação: turma {turma} "
                        f"possui professor "
                        f"{professor} "
                        f"não cadastrado."
                    )
                )

    if not any(
        erro.startswith("Lotação:")
        for erro in resultado.erros
    ):
        resultado.sucessos.append(
            "Todas as lotações oficiais foram respeitadas."
        )
