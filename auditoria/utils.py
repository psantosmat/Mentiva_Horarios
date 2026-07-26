"""
Funções auxiliares utilizadas pelos auditores.
"""


def titulo(texto: str):
    """
    Imprime um título padronizado.
    """

    print()
    print("=" * 70)
    print(texto.upper())
    print("=" * 70)


def subtitulo(texto: str):
    """
    Imprime um subtítulo.
    """

    print()
    print(texto)
    print("-" * len(texto))
