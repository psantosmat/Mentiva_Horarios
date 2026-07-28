"""
Auditoria da pré-validação dos movimentos.

Responsável por contabilizar os motivos pelos
quais um candidato foi reprovado durante a
pré-validação.
"""


class AuditorPreValidacao:
    """
    Mantém estatísticas da pré-validação.
    """

    _dados = {
        "analisados": 0,
        "aprovados": 0,
        "reprovados": {},
    }

    @classmethod
    def limpar(cls) -> None:
        """
        Reinicia todas as estatísticas.
        """

        cls._dados = {
            "analisados": 0,
            "aprovados": 0,
            "reprovados": {},
        }

    @classmethod
    def registrar_aprovado(cls) -> None:
        """
        Registra um candidato aprovado.
        """

        cls._dados["analisados"] += 1
        cls._dados["aprovados"] += 1

    @classmethod
    def registrar_reprovado(
        cls,
        motivo: str,
    ) -> None:
        """
        Registra um candidato reprovado.
        """

        cls._dados["analisados"] += 1

        reprovados = cls._dados["reprovados"]

        reprovados[motivo] = reprovados.get(motivo, 0) + 1

    @classmethod
    def obter_dados(cls) -> dict:
        """
        Retorna uma cópia das estatísticas.
        """

        return {
            "analisados": cls._dados["analisados"],
            "aprovados": cls._dados["aprovados"],
            "reprovados": dict(cls._dados["reprovados"]),
        }

    @classmethod
    def imprimir(cls) -> None:
        """
        Exibe o relatório da auditoria.
        """

        print()
        print("=" * 60)
        print("AUDITORIA DA PRÉ-VALIDAÇÃO")
        print("=" * 60)

        print(f"Candidatos analisados : " f"{cls._dados['analisados']}")

        print(f"Aprovados             : " f"{cls._dados['aprovados']}")

        total_reprovados = cls._dados["analisados"] - cls._dados["aprovados"]

        print(f"Reprovados            : " f"{total_reprovados}")

        print()
        print("Reprovações")
        print("-" * 60)

        if not cls._dados["reprovados"]:
            print("Nenhuma reprovação registrada.")

        else:
            for motivo, quantidade in sorted(
                cls._dados["reprovados"].items(),
                key=lambda item: (
                    -item[1],
                    item[0],
                ),
            ):
                print(f"{motivo:.<45}" f"{quantidade}")

        print("=" * 60)
