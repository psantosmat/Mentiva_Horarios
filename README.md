# Mentiva Horários

Sistema inteligente para geração, validação, análise e gestão de horários escolares.

O Mentiva Horários foi desenvolvido para apoiar equipes gestoras na organização da grade semanal, considerando lotações, disponibilidades, restrições, limites diários e regras pedagógicas da instituição de ensino.

## Funcionalidades

- Cadastro de professores.
- Cadastro de turmas.
- Cadastro de componentes.
- Cadastro de lotações.
- Cadastro de disponibilidades e restrições.
- Geração automática de horários com OR-Tools.
- Auditoria preventiva de viabilidade.
- Auditoria da grade gerada.
- Visualização dos horários por turma.
- Consulta das lotações por turma e por professor.
- Dashboard gerencial.
- Exportação de horários.
- Diagnóstico de inviabilidade em desenvolvimento.

## Tecnologias

- Python 3
- CustomTkinter
- SQLite
- Google OR-Tools
- pytest
- Git
- WSL 2

## Arquitetura

O Mentiva utiliza uma arquitetura organizada em camadas:

```text
Interface
    ↓
Controllers
    ↓
Services
    ↓
Repositories
    ↓
Banco de Dados