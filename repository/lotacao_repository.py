"""
Repositório das lotações.
"""

from modelos.lotacao import Lotacao
from dados.lotacoes import LOTACOES


class LotacaoRepository:
    """
    Responsável pelo acesso às lotações.
    """

    @staticmethod
    def listar() -> list[Lotacao]:
        """
        Retorna todas as lotações cadastradas.
        """
        resultado = []

        for turma, professores in LOTACOES.items():
            for professor, quantidade in professores.items():
                resultado.append(
                    Lotacao(
                        turma=turma,
                        professor=professor,
                        quantidade=quantidade,
                    )
                )

        return resultado

    @staticmethod
    def listar_por_turma(
        codigo_turma: str,
    ) -> list[Lotacao]:
        """
        Retorna as lotações de uma turma.
        """

        if codigo_turma not in LOTACOES:
            raise ValueError(
                f"Turma {codigo_turma} não encontrada."
            )

        resultado = []

        for professor, quantidade in LOTACOES[codigo_turma].items():

            resultado.append(
                Lotacao(
                    turma=codigo_turma,
                    professor=professor,
                    quantidade=quantidade,
                )
            )

        return resultado

    @staticmethod
    def lotacao_solver(
        codigo_turma: str,
    ) -> dict[str, int]:
        """
        Retorna a estrutura utilizada pelo solver.
        """

        return {
            lotacao.professor: lotacao.quantidade
            for lotacao in
            LotacaoRepository.listar_por_turma(
                codigo_turma
            )
        }

    @staticmethod
    def lotacoes_solver() -> dict[str, dict[str, int]]:
        """
        Retorna as lotações de todas as turmas no formato
        utilizado pelo gerador de horários da escola.
        """
        return {
            turma: dict(professores)
            for turma, professores in LOTACOES.items()
        }

    @staticmethod
    def validar_cargas(
        quantidade_aulas: int = 35,
    ) -> None:
        """
        Valida a carga horária semanal de todas as turmas.
        """
        erros = []

        for turma, professores in LOTACOES.items():
            total = sum(professores.values())

            if total != quantidade_aulas:
                erros.append(
                    f"{turma}: {total} aulas "
                    f"(esperado: {quantidade_aulas})"
                )

        if erros:
            detalhes = "\n".join(erros)

            raise ValueError(
                "Foram encontradas cargas horárias inválidas:\n"
                f"{detalhes}"
            )

    @staticmethod
    def listar_restricoes() -> dict:
        """
        Retorna as restrições individuais de cada professor.
        """
        from repository.restricao_repository import RestricaoRepository

        return {
            "Wagner": [
                RestricaoRepository.pp_base(
                    minimo=15,
                    maximo=15,
                )
            ],

            "Luana": [
                RestricaoRepository.disponibilidade(
                    {
                        (dia, aula)
                        for dia in ["SEG", "TER", "QUA", "QUI", "SEX"]
                        for aula in range(5, 8)
                    }
                )
            ],

            "Ademildo": [
                RestricaoRepository.disponibilidade(
                    {
                        ("SEG", 5), ("SEG", 6), ("SEG", 7),
                        ("TER", 5), ("TER", 6), ("TER", 7),
                        ("QUA", 5), ("QUA", 6), ("QUA", 7),
                    }
                )
            ],
        }