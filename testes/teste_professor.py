"""
Teste do modelo Professor.
"""

from modelos.professor import Professor


def executar():
    professor = Professor(
        id=1,
        nome="Auxiliadora",
        carga_horaria=20,
        tipo="BASE"
    )

    print(professor)
    print(professor.id)
    print(professor.carga_horaria)
    print(professor.professor_base)
    print(professor.professor_nao_base)


if __name__ == "__main__":
    executar()