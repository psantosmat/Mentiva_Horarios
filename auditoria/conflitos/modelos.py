"""
Modelos utilizados pelo Analisador de Conflitos.
"""

from dataclasses import dataclass, field
from enum import Enum


class MotivoBloqueio(Enum):
    """
    Motivos que tornam uma posição indisponível.
    """

    LIVRE = "Livre"
    FORA_DA_DISPONIBILIDADE = "Fora da disponibilidade"
    FORA_DO_PERIODO = "Fora do período"
    PROFESSOR_BASE = "Professor-base"
    PROFESSOR_OCUPADO = "Professor já possui aula"
    MAXIMO_DIARIO = "Máximo diário"
    CHOQUE_DE_TURMAS = "Choque entre turmas"
    OUTRA_RESTRICAO = "Outra restrição"


@dataclass(slots=True, frozen=True)
class PosicaoHorario:
    """
    Representa uma posição da grade de uma turma.
    """

    turma: str
    dia: str
    aula: int


@dataclass(slots=True)
class ResultadoPosicao:
    """
    Resultado da análise de uma posição.
    """

    posicao: PosicaoHorario
    utilizavel: bool = True
    motivos: list[MotivoBloqueio] = field(default_factory=list)

    @property
    def turma(self) -> str:
        return self.posicao.turma

    @property
    def dia(self) -> str:
        return self.posicao.dia

    @property
    def aula(self) -> int:
        return self.posicao.aula


@dataclass(slots=True)
class MatrizProfessorTurma:
    """
    Matriz de um professor em uma turma específica.
    """

    professor: str
    turma: str
    posicoes: list[ResultadoPosicao] = field(default_factory=list)


@dataclass(slots=True)
class DiagnosticoConflito:
    """
    Diagnóstico consolidado de um professor
    em uma turma específica.
    """

    professor: str
    turma: str
    carga_necessaria: int
    posicoes_utilizaveis: int
    matriz: MatrizProfessorTurma

    carga_alocada: int = 0

    bloqueios: dict[
        MotivoBloqueio,
        int,
    ] = field(default_factory=dict)

    observacoes: list[str] = field(default_factory=list)

    @property
    def carga_restante(self) -> int:
        """
        Retorna a quantidade de aulas que ainda
        precisam ser alocadas.
        """
        return max(
            self.carga_necessaria - self.carga_alocada,
            0,
        )

    @property
    def posicoes_bloqueadas(self) -> int:
        """
        Retorna o número de posições bloqueadas.
        """
        return sum(1 for resultado in self.matriz.posicoes if not resultado.utilizavel)

    @property
    def viavel(self) -> bool:
        """
        Indica se existem posições utilizáveis
        suficientes para completar a carga restante.
        """
        return (
            self.posicoes_utilizaveis
            >= self.carga_restante
        )
