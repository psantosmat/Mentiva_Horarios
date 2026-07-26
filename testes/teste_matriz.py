from auditoria.contexto_auditoria import ContextoAuditoria
from auditoria.matriz_turma import MatrizTurma
from auditoria.bloqueador_turma import BloqueadorTurma

contexto = ContextoAuditoria()

matriz = MatrizTurma(contexto, "5A")

bloqueador = BloqueadorTurma(contexto)

bloqueador.aplicar(
    matriz,
    "Elvis",
)

matriz.imprimir()
