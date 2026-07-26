"""
Modelos utilizados pela auditoria de viabilidade.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class ErroAuditoria:
    """
    Representa um erro encontrado durante a auditoria.
    """

    titulo: str
    descricao: str


@dataclass
class AvisoAuditoria:
    """
    Representa um aviso encontrado durante a auditoria.
    """

    titulo: str
    descricao: str


@dataclass
class AuditoriaResultado:
    """
    Resultado produzido por um auditor.
    """

    nome: str

    ok: bool = True

    erros: List[ErroAuditoria] = field(default_factory=list)

    avisos: List[AvisoAuditoria] = field(default_factory=list)

    informacoes: List[str] = field(default_factory=list)

    dados: dict = field(default_factory=dict)

    def adicionar_erro(self, titulo: str, descricao: str):
        self.ok = False
        self.erros.append(ErroAuditoria(titulo, descricao))

    def adicionar_aviso(self, titulo: str, descricao: str):
        self.avisos.append(AvisoAuditoria(titulo, descricao))

    def adicionar_info(self, mensagem: str):
        self.informacoes.append(mensagem)
