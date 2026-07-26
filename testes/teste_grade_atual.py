from auditoria.grade_atual import GradeAtual

GRADES = {
    "2A": {
        "SEG": {
            1: "João",
            2: "Maria",
        },
        "TER": {
            1: "João",
        },
    },
    "3A": {
        "SEG": {
            1: "Carlos",
            2: "João",
        },
    },
}


grade = GradeAtual(GRADES)

assert (
    grade.professor_na_posicao(
        "2A",
        "SEG",
        1,
    )
    == "João"
)

assert grade.turma_ocupada(
    "2A",
    "SEG",
    2,
)

assert grade.professor_ocupado(
    "João",
    "SEG",
    2,
)

assert (
    grade.turma_do_professor(
        "João",
        "SEG",
        2,
    )
    == "3A"
)

assert (
    grade.aulas_do_professor_no_dia(
        "João",
        "SEG",
    )
    == 2
)

assert (
    grade.aulas_do_professor(
        "João",
    )
    == 3
)

assert not grade.professor_ocupado(
    "Maria",
    "SEX",
    7,
)

print("GradeAtual validada com sucesso.")
