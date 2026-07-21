"""
Extrai automaticamente as lotações oficiais
a partir do horário oficial da escola.
"""

from collections import defaultdict


class ExtratorLotacoes:

    def __init__(self):
        self.lotacoes = defaultdict(
            lambda: defaultdict(int)
        )

    def adicionar_aula(
        self,
        turma,
        professor,
    ):
        self.lotacoes[turma][professor] += 1

    def obter_lotacoes(self):
        return {
            turma: dict(professores)
            for turma, professores in self.lotacoes.items()
        }

    def validar(self):

        print()

        print("=" * 40)

        total_escola = 0

        for turma in sorted(self.lotacoes):

            total = sum(
                self.lotacoes[turma].values()
            )

            total_escola += total

            status = (
                "OK"
                if total == 35
                else "ERRO"
            )

            print(
                f"{turma:<5} "
                f"{total:>2} aulas   "
                f"{status}"
            )

        print("=" * 40)
        print(
            f"TOTAL ESCOLA: {total_escola}"
        )
        print("=" * 40)