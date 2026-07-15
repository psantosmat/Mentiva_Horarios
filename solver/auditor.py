"""
Auditoria das lotações e das grades de horários.
"""

from collections import Counter


class AuditorHorario:
    """
    Realiza validações independentes sobre a grade gerada.
    """

    DIAS = ("SEG", "TER", "QUA", "QUI", "SEX")
    AULAS = range(1, 8)

    @staticmethod
    def validar_lotacao(lotacao: dict[str, int]) -> None:
        """
        Confirma que a lotação possui exatamente 35 aulas.
        """
        total = sum(lotacao.values())

        if total != 35:
            raise ValueError(
                f"A lotação possui {total} aulas. "
                "O total obrigatório é 35."
            )

        for professor, quantidade in lotacao.items():
            if quantidade <= 0:
                raise ValueError(
                    f"A carga de {professor} deve ser maior que zero."
                )

    @classmethod
    def validar_grade(
        cls,
        grade: dict[str, dict[int, str]],
        lotacao: dict[str, int],
        maximo_diario: int = 6,
    ) -> None:
        """
        Confere horários, cargas e limite diário da grade.
        """
        cls.validar_lotacao(lotacao)

        aulas_encontradas: list[str] = []

        for dia in cls.DIAS:
            if dia not in grade:
                raise ValueError(f"O dia {dia} não foi gerado.")

            for aula in cls.AULAS:
                professor = grade[dia].get(aula)

                if not professor:
                    raise ValueError(
                        f"Horário vazio: {dia}, {aula}ª aula."
                    )

                aulas_encontradas.append(professor)

        contagem = Counter(aulas_encontradas)

        for professor, quantidade_esperada in lotacao.items():
            quantidade_encontrada = contagem.get(professor, 0)

            if quantidade_encontrada != quantidade_esperada:
                raise ValueError(
                    f"{professor}: esperado {quantidade_esperada}, "
                    f"encontrado {quantidade_encontrada}."
                )

        for professor in lotacao:
            for dia in cls.DIAS:
                quantidade_dia = sum(
                    1
                    for aula in cls.AULAS
                    if grade[dia][aula] == professor
                )

                if quantidade_dia > maximo_diario:
                    raise ValueError(
                        f"{professor} possui {quantidade_dia} aulas "
                        f"na {dia}. Máximo permitido: {maximo_diario}."
                    )

    @classmethod
    def validar_pp_professor_base(
            cls,
            grade: dict[str, dict[int, str]],
            professor: str,
            minimo: int = 14,
            maximo: int = 16,
    ) -> None:
        """
        Valida a quantidade de aulas do professor base no PP.
        """

        quantidade = 0

        for dia in cls.DIAS:
            for aula in range(1, 5):
                if grade[dia][aula] == professor:
                    quantidade += 1

        if quantidade < minimo or quantidade > maximo:
            raise ValueError(
                f"{professor} possui {quantidade} aulas no PP. "
                f"Esperado entre {minimo} e {maximo}."
            )