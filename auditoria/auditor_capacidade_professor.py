"""
Auditoria da capacidade de atendimento dos professores.
"""

from auditoria.consulta_restricoes import ConsultaRestricoes
from auditoria.contexto import ContextoAuditoria
from auditoria.modelos import AuditoriaResultado


class AuditorCapacidadeProfessor:
    """
    Verifica se a disponibilidade de cada professor é
    numericamente suficiente para atender sua carga semanal.
    """

    def __init__(
        self,
        contexto: ContextoAuditoria,
    ) -> None:
        self.contexto = contexto

    def auditar(self) -> AuditoriaResultado:
        """
        Retorna o diagnóstico de capacidade dos professores.
        """
        resultado = AuditoriaResultado(nome="Capacidade professor")

        consulta = ConsultaRestricoes()
        professores = self._listar_professores()
        detalhes: list[dict] = []

        total_horarios_semanais = len(self.contexto.horarios_semanais())

        for professor in professores:
            carga_total = self.contexto.carga_professor(professor)

            possui_disponibilidade = any(
                restricao["tipo"] == "disponibilidade"
                for restricao in consulta.restricoes(professor)
            )

            if possui_disponibilidade:
                quantidade_horarios = len(consulta.horarios(professor))
            else:
                quantidade_horarios = total_horarios_semanais

            capacidade_suficiente = quantidade_horarios >= carga_total

            turmas = self._obter_cargas_por_turma(professor)

            detalhe = {
                "professor": professor,
                "carga_total": carga_total,
                "horarios_disponiveis": (quantidade_horarios),
                "capacidade_suficiente": (capacidade_suficiente),
                "turmas": turmas,
            }

            detalhes.append(detalhe)

            if not capacidade_suficiente:
                deficit = carga_total - quantidade_horarios

                resultado.adicionar_erro(
                    titulo=(f"Capacidade insuficiente — " f"{professor}"),
                    descricao=(
                        f"O professor possui carga semanal "
                        f"de {carga_total} aulas, mas somente "
                        f"{quantidade_horarios} horários "
                        f"disponíveis. Déficit de {deficit} "
                        f"horário(s)."
                    ),
                )

        resultado.adicionar_info(f"Professores auditados: " f"{len(professores)}.")

        resultado.adicionar_info(
            f"Horários semanais considerados: " f"{total_horarios_semanais}."
        )

        resultado.dados = {
            "detalhes": detalhes,
            "total_professores": len(professores),
            "total_horarios_semanais": (total_horarios_semanais),
        }

        return resultado

    def _listar_professores(self) -> list[str]:
        """
        Retorna todos os professores presentes nas lotações.
        """
        professores: set[str] = set()

        for lotacao in self.contexto.lotacoes.values():
            professores.update(lotacao.keys())

        return sorted(professores)

    def _obter_cargas_por_turma(
        self,
        professor: str,
    ) -> list[dict]:
        """
        Lista as cargas do professor em cada turma.
        """
        cargas: list[dict] = []

        for turma in sorted(self.contexto.lotacoes):
            carga = self.contexto.carga_professor_turma(
                professor,
                turma,
            )

            if carga <= 0:
                continue

            cargas.append(
                {
                    "turma": turma,
                    "carga": carga,
                }
            )

        return cargas
