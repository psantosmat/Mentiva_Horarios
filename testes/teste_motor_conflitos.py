from auditoria.contexto import ContextoAuditoria
from auditoria.conflitos.analisador import AnalisadorConflitos
from auditoria.conflitos.regras.disponibilidade import (
    RegraDisponibilidade,
)


class ConsultaRestricoesFake:
    """
    Simula indisponibilidade na terça-feira,
    durante a 2ª e a 3ª aulas.
    """

    @staticmethod
    def esta_disponivel(
        professor: str,
        dia: str,
        aula: int,
    ) -> bool:
        return not (professor == "João" and dia == "TER" and aula in {2, 3})


LOTACOES = {
    "2A": {
        "João": 20,
    }
}


contexto = ContextoAuditoria.criar(
    lotacoes=LOTACOES,
)

analisador = AnalisadorConflitos(contexto)

analisador.regras = (
    RegraDisponibilidade(
        contexto=contexto,
        consulta_restricoes=ConsultaRestricoesFake(),
    ),
)

matriz = analisador.analisar(
    professor="João",
    turma="2A",
)

for resultado in matriz.posicoes:
    print(
        resultado.dia,
        resultado.aula,
        resultado.utilizavel,
        resultado.motivos,
    )
