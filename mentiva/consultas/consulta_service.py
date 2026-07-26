"""
Serviço central do módulo de consultas.

Toda consulta do sistema deve passar por esta classe.
"""

from consultas.consulta_professor import ConsultaProfessor
from consultas.consulta_turma import ConsultaTurma
from consultas.consulta_componente import ConsultaComponente
from consultas.consulta_sala import ConsultaSala
from consultas.consulta_livres import ConsultaLivres
from consultas.consulta_vagas import ConsultaVagas


class ConsultaService:
    """
    Serviço central responsável por encaminhar
    as consultas para o módulo correspondente.
    """

    def __init__(self) -> None:
        self._professor = ConsultaProfessor()
        self._turma = ConsultaTurma()
        self._componente = ConsultaComponente()
        self._sala = ConsultaSala()
        self._livres = ConsultaLivres()
        self._vagas = ConsultaVagas()

    def professor(self, nome: str):
        return self._professor.consultar(nome)

    def turma(self, turma: str):
        return self._turma.consultar(turma)

    def componente(self, componente: str):
        return self._componente.consultar(componente)

    def sala(self, sala: str):
        return self._sala.consultar(sala)

    def livres(self, professor: str):
        return self._livres.consultar(professor)

    def vagas(self):
        return self._vagas.consultar()
