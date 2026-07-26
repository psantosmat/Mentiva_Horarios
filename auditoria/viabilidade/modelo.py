"""
Modelos de dados do motor de diagnóstico de viabilidade.
"""

from dataclasses import dataclass, field


@dataclass(slots=True, frozen=True)
class PosicaoHorario:
    """
    Identifica uma posição da grade semanal.
    """

    dia: str
    aula: int


@dataclass(slots=True, frozen=True)
class ResultadoPosicao:
    """
    Representa o resultado da análise de uma posição.
    """

    professor: str
    turma: str
    dia: str
    aula: int
    permitido: bool
    motivo: str

    @property
    def posicao(self) -> PosicaoHorario:
        """
        Retorna a posição analisada.
        """
        return PosicaoHorario(
            dia=self.dia,
            aula=self.aula,
        )


@dataclass(slots=True)
class DiagnosticoProfessorTurma:
    """
    Consolida o diagnóstico de um professor em uma turma.
    """

    professor: str
    turma: str
    carga_necessaria: int

    posicoes_validas: list[ResultadoPosicao] = field(default_factory=list)

    posicoes_invalidas: list[ResultadoPosicao] = field(default_factory=list)

    @property
    def quantidade_posicoes_validas(self) -> int:
        """
        Retorna a quantidade de posições permitidas.
        """
        return len(self.posicoes_validas)

    @property
    def quantidade_posicoes_invalidas(self) -> int:
        """
        Retorna a quantidade de posições bloqueadas.
        """
        return len(self.posicoes_invalidas)

    @property
    def viavel(self) -> bool:
        """
        Indica se existem posições suficientes para a carga.
        """
        return self.quantidade_posicoes_validas >= self.carga_necessaria

    @property
    def deficit(self) -> int:
        """
        Retorna quantas posições faltam para atender a carga.
        """
        return max(
            0,
            self.carga_necessaria - self.quantidade_posicoes_validas,
        )

    def adicionar(
        self,
        resultado: ResultadoPosicao,
    ) -> None:
        """
        Adiciona o resultado da análise de uma posição.
        """
        if resultado.permitido:
            self.posicoes_validas.append(resultado)
            return

        self.posicoes_invalidas.append(resultado)


@dataclass(slots=True)
class DiagnosticoViabilidade:
    """
    Resultado consolidado do diagnóstico da escola.
    """

    diagnosticos: list[DiagnosticoProfessorTurma] = field(default_factory=list)

    @property
    def viavel(self) -> bool:
        """
        Indica se todos os diagnósticos são viáveis.
        """
        return all(diagnostico.viavel for diagnostico in self.diagnosticos)

    @property
    def inviabilidades(
        self,
    ) -> list[DiagnosticoProfessorTurma]:
        """
        Retorna somente os diagnósticos inviáveis.
        """
        return [
            diagnostico for diagnostico in self.diagnosticos if not diagnostico.viavel
        ]

    def adicionar(
        self,
        diagnostico: DiagnosticoProfessorTurma,
    ) -> None:
        """
        Adiciona um diagnóstico ao resultado consolidado.
        """
        self.diagnosticos.append(diagnostico)
