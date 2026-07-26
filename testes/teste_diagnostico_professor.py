from types import SimpleNamespace

from auditoria.conflitos.modelos import (
    MatrizProfessorTurma,
    MotivoBloqueio,
    PosicaoHorario,
    ResultadoPosicao,
)
from auditoria.diagnostico import (
    DiagnosticoProfessor,
)
from auditoria.grade_atual import GradeAtual


class AnalisadorFake:
    """
    Simula o AnalisadorConflitos para testar
    somente a consolidação do diagnóstico.
    """

    def __init__(
        self,
        matriz: MatrizProfessorTurma,
    ) -> None:
        self.matriz = matriz

    def analisar(
        self,
        professor: str,
        turma: str,
    ) -> MatrizProfessorTurma:
        assert professor == self.matriz.professor
        assert turma == self.matriz.turma

        return self.matriz


matriz = MatrizProfessorTurma(
    professor="João",
    turma="3A",
    posicoes=[
        ResultadoPosicao(
            posicao=PosicaoHorario(
                turma="3A",
                dia="SEG",
                aula=1,
            ),
            utilizavel=True,
        ),
        ResultadoPosicao(
            posicao=PosicaoHorario(
                turma="3A",
                dia="SEG",
                aula=2,
            ),
            utilizavel=False,
            motivos=[
                MotivoBloqueio.FORA_DA_DISPONIBILIDADE,
            ],
        ),
        ResultadoPosicao(
            posicao=PosicaoHorario(
                turma="3A",
                dia="SEG",
                aula=3,
            ),
            utilizavel=False,
            motivos=[
                MotivoBloqueio.CHOQUE_DE_TURMAS,
                MotivoBloqueio.MAXIMO_DIARIO,
            ],
        ),
        ResultadoPosicao(
            posicao=PosicaoHorario(
                turma="3A",
                dia="TER",
                aula=1,
            ),
            utilizavel=True,
        ),
    ],
)

grade_atual = GradeAtual(
    {
        "3A": {
            "SEG": {
                1: "João",
            },
        },
    }
)

contexto = SimpleNamespace(
    lotacoes={
        "3A": {
            "João": 3,
        },
    },
    grade_atual=grade_atual,
)

diagnosticador = DiagnosticoProfessor(
    contexto=contexto,
    analisador=AnalisadorFake(matriz),
)

diagnostico = diagnosticador.gerar(
    professor="João",
    turma="3A",
)

assert diagnostico.professor == "João"
assert diagnostico.turma == "3A"

assert diagnostico.carga_necessaria == 3
assert diagnostico.carga_alocada == 1
assert diagnostico.carga_restante == 2

assert diagnostico.posicoes_utilizaveis == 2
assert diagnostico.posicoes_bloqueadas == 2

assert diagnostico.bloqueios[MotivoBloqueio.FORA_DA_DISPONIBILIDADE] == 1

assert diagnostico.bloqueios[MotivoBloqueio.CHOQUE_DE_TURMAS] == 1

assert diagnostico.bloqueios[MotivoBloqueio.MAXIMO_DIARIO] == 1

assert diagnostico.viavel
assert len(diagnostico.observacoes) == 2

print("DiagnosticoProfessor validado com sucesso.")
