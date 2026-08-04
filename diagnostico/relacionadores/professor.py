"""
Relaciona professores às turmas presentes
nos metadados de suas evidências.
"""

from __future__ import annotations

from diagnostico.grupo_entidade import GrupoEntidade


class ProfessorRelacionador:
    """
    Preenche os relacionamentos dos grupos
    referentes aos professores.
    """

    @classmethod
    def executar(
        cls,
        grupos: list[GrupoEntidade],
    ) -> list[GrupoEntidade]:
        """
        Relaciona cada professor às turmas
        informadas em suas evidências.
        """

        for grupo in grupos:
            cls._relacionar_grupo(
                grupo,
            )

        return grupos

    @staticmethod
    def _relacionar_grupo(
        grupo: GrupoEntidade,
    ) -> None:
        """
        Relaciona um grupo às turmas presentes
        nos metadados das evidências.
        """

        for evidencia in grupo.evidencias:
            if evidencia.categoria.casefold() != "professor":
                continue

            turmas = evidencia.obter_metadado(
                "turmas",
                [],
            )

            if not isinstance(
                turmas,
                (list, tuple, set),
            ):
                continue

            for turma in turmas:
                if isinstance(turma, str):
                    grupo.adicionar_relacionamento(
                        turma,
                    )

            grupo.adicionar_dependencia(
                evidencia.tipo,
            )
