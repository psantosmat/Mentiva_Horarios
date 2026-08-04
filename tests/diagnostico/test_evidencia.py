"""
Testes do modelo de evidência.
"""

import pytest

from diagnostico.evidencia import Evidencia


def test_cria_evidencia_valida() -> None:
    """
    Verifica a criação de uma evidência válida.
    """

    evidencia = Evidencia(
        categoria="Professor",
        entidade="Wagner",
        tipo="Disponibilidade",
        descricao="O professor não possui margem semanal.",
        criticidade=90,
        sugestoes=[
            "Liberar novos horários.",
        ],
        metadados={
            "carga": 30,
            "disponibilidade": 30,
        },
    )

    assert evidencia.categoria == "Professor"
    assert evidencia.entidade == "Wagner"
    assert evidencia.tipo == "Disponibilidade"
    assert evidencia.criticidade == 90
    assert evidencia.critica
    assert evidencia.possui_sugestoes
    assert evidencia.obter_metadado("carga") == 30


def test_normaliza_textos_e_sugestoes() -> None:
    """
    Verifica a normalização dos campos textuais.
    """

    evidencia = Evidencia(
        categoria="  Turma  ",
        entidade="  5B  ",
        tipo="  Carga semanal  ",
        descricao="  Carga incompleta.  ",
        criticidade=80,
        sugestoes=[
            "  Revisar lotação.  ",
            "   ",
        ],
    )

    assert evidencia.categoria == "Turma"
    assert evidencia.entidade == "5B"
    assert evidencia.tipo == "Carga semanal"
    assert evidencia.descricao == "Carga incompleta."
    assert evidencia.sugestoes == [
        "Revisar lotação.",
    ]


@pytest.mark.parametrize(
    (
        "campo",
        "valor",
        "mensagem",
    ),
    [
        (
            "categoria",
            "",
            "categoria da evidência",
        ),
        (
            "entidade",
            "",
            "entidade da evidência",
        ),
        (
            "tipo",
            "",
            "tipo da evidência",
        ),
        (
            "descricao",
            "",
            "descrição da evidência",
        ),
    ],
)
def test_rejeita_texto_obrigatorio_vazio(
    campo: str,
    valor: str,
    mensagem: str,
) -> None:
    """
    Verifica a validação dos campos obrigatórios.
    """

    dados = {
        "categoria": "Professor",
        "entidade": "Wagner",
        "tipo": "Disponibilidade",
        "descricao": "Sem margem.",
        "criticidade": 90,
    }

    dados[campo] = valor

    with pytest.raises(
        ValueError,
        match=mensagem,
    ):
        Evidencia(
            **dados,
        )


@pytest.mark.parametrize(
    "criticidade",
    [
        -1,
        101,
    ],
)
def test_rejeita_criticidade_invalida(
    criticidade: int,
) -> None:
    """
    Verifica os limites da criticidade.
    """

    with pytest.raises(
        ValueError,
        match="entre 0 e 100",
    ):
        Evidencia(
            categoria="Professor",
            entidade="Wagner",
            tipo="Disponibilidade",
            descricao="Sem margem.",
            criticidade=criticidade,
        )


def test_retorna_metadado_padrao() -> None:
    """
    Verifica o retorno de um valor padrão
    para metadado inexistente.
    """

    evidencia = Evidencia(
        categoria="Professor",
        entidade="Ivan",
        tipo="Disponibilidade",
        descricao="Margem pequena.",
        criticidade=75,
    )

    assert (
        evidencia.obter_metadado(
            "turma",
            "não informada",
        )
        == "não informada"
    )
