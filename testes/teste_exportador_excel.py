"""
Teste do exportador Excel.
"""

from exportacao.exportador_excel import (
    ExportadorExcel,
)

exportador = ExportadorExcel()

planilha = exportador.planilha

planilha["A1"] = "Mentiva Horários"
planilha["A2"] = "Teste de Exportação"

exportador.salvar("saida/excel/teste.xlsx")

print()
print("=" * 50)
print("ARQUIVO GERADO COM SUCESSO")
print("=" * 50)
