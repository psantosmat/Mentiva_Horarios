"""
Camada de consulta das restrições dos professores.
"""

from repository.restricao_repository import RestricaoRepository


class ConsultaRestricoes:
    """
    Fornece consultas padronizadas sobre as restrições
    cadastradas no sistema.
    """

    def __init__(self):
        self._restricoes = RestricaoRepository.listar()

    def atualizar(self):
        """
        Recarrega as restrições a partir do repositório.

        Pode ser utilizado quando alguma restrição for
        cadastrada, alterada ou removida durante a execução
        do sistema.
        """
        self._restricoes = RestricaoRepository.listar()

    def professores(self):
        """
        Retorna os nomes dos professores que possuem
        restrições cadastradas.
        """
        return set(self._restricoes.keys())

    def restricoes(self, professor):
        """
        Retorna todas as restrições do professor.
        """
        return self._restricoes.get(professor, [])

    def possui_restricao(self, professor):
        """
        Indica se o professor possui alguma restrição.
        """
        return bool(self.restricoes(professor))

    def restricoes_por_tipo(
        self,
        professor,
        tipo,
    ):
        """
        Retorna todas as restrições de determinado tipo
        cadastradas para o professor.
        """
        return [
            restricao
            for restricao in self.restricoes(professor)
            if restricao.get("tipo") == tipo
        ]

    def restricao_por_tipo(
        self,
        professor,
        tipo,
    ):
        """
        Retorna a primeira restrição do tipo informado.

        Retorna None quando a restrição não estiver
        cadastrada.
        """
        restricoes = self.restricoes_por_tipo(
            professor,
            tipo,
        )

        if not restricoes:
            return None

        return restricoes[0]

    def possui_disponibilidade(self, professor):
        """
        Indica se o professor possui uma restrição de
        disponibilidade cadastrada.
        """
        return (
            self.restricao_por_tipo(
                professor,
                "disponibilidade",
            )
            is not None
        )

    def horarios(self, professor):
        """
        Retorna todos os horários disponíveis do professor.

        Quando não existe uma restrição de disponibilidade,
        retorna um conjunto vazio. Para verificar se uma
        posição específica está permitida, deve-se utilizar
        o método esta_disponivel().
        """
        restricao = self.restricao_por_tipo(
            professor,
            "disponibilidade",
        )

        if restricao is None:
            return set()

        horarios = restricao.get(
            "horarios",
            set(),
        )

        return {tuple(horario) for horario in horarios}

    def esta_disponivel(
        self,
        professor,
        dia,
        aula,
    ):
        """
        Verifica se o professor está disponível em uma
        posição específica.

        Professor sem restrição de disponibilidade é
        considerado disponível em qualquer posição.

        Professor com restrição de disponibilidade somente
        pode ser alocado nos horários cadastrados.
        """
        if not self.possui_disponibilidade(professor):
            return True

        return (dia, aula) in self.horarios(professor)

    def horarios_pp(self, professor):
        """
        Retorna os horários disponíveis no primeiro período.

        Primeiro período:
        aulas 1, 2, 3 e 4.
        """
        return {
            horario for horario in self.horarios(professor) if horario[1] in range(1, 5)
        }

    def horarios_sp(self, professor):
        """
        Retorna os horários disponíveis no segundo período.

        Segundo período:
        aulas 5, 6 e 7.
        """
        return {
            horario for horario in self.horarios(professor) if horario[1] in range(5, 8)
        }

    def esta_disponivel_pp(
        self,
        professor,
        dia,
        aula,
    ):
        """
        Verifica se o professor está disponível na posição
        informada e se ela pertence ao primeiro período.
        """
        if aula not in range(1, 5):
            return False

        return self.esta_disponivel(
            professor,
            dia,
            aula,
        )

    def esta_disponivel_sp(
        self,
        professor,
        dia,
        aula,
    ):
        """
        Verifica se o professor está disponível na posição
        informada e se ela pertence ao segundo período.
        """
        if aula not in range(5, 8):
            return False

        return self.esta_disponivel(
            professor,
            dia,
            aula,
        )

    def pp_minimo(self, professor):
        """
        Retorna o mínimo de aulas no primeiro período.
        """
        restricao = self.restricao_por_tipo(
            professor,
            "pp_base",
        )

        if restricao is None:
            return None

        return restricao.get("minimo")

    def pp_maximo(self, professor):
        """
        Retorna o máximo de aulas no primeiro período.
        """
        restricao = self.restricao_por_tipo(
            professor,
            "pp_base",
        )

        if restricao is None:
            return None

        return restricao.get("maximo")

    def possui_limite_pp(self, professor):
        """
        Indica se o professor possui restrição de quantidade
        de aulas no primeiro período.
        """
        return (
            self.restricao_por_tipo(
                professor,
                "pp_base",
            )
            is not None
        )

    def maximo_diario(self, professor):
        """
        Retorna o máximo de aulas permitidas por dia.
        """
        restricao = self.restricao_por_tipo(
            professor,
            "maximo_diario",
        )

        if restricao is None:
            return None

        return restricao.get("maximo")

    def possui_maximo_diario(self, professor):
        """
        Indica se o professor possui limite máximo de aulas
        por dia.
        """
        return (
            self.restricao_por_tipo(
                professor,
                "maximo_diario",
            )
            is not None
        )
