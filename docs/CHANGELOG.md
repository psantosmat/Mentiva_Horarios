# Changelog

Todas as mudanças relevantes do Mentiva serão registradas neste documento.

O projeto segue o princípio de manter um histórico claro da evolução do sistema.

---

# [Em desenvolvimento]

## Adicionado

### Documentação

- Criação da documentação oficial do projeto.
- Documento de Visão Geral.
- Documento de Arquitetura.
- Roadmap oficial.
- Estrutura para documentação técnica.

### Arquitetura

- Definição da arquitetura em camadas.
- Separação entre Domínio, Solver, Auditoria, Diagnóstico e Sugestões.
- Padronização da camada de Auditoria utilizando `AuditoriaResultado`.
- Definição do Motor de Diagnóstico baseado em regras independentes.

### Auditoria

- Implementação do `ContextoAuditoria`.
- Refatoração dos auditores para utilização de `AuditoriaResultado`.
- Auditor de Capacidade do Professor.
- Auditor de Capacidade da Turma.

### Diagnóstico

- Estrutura inicial do Motor de Diagnóstico.
- Implementação da `ConsultaRestricoes`.
- Implementação da `RegraDisponibilidade`.
- Estruturação da matriz de conflitos.
- Definição dos modelos de diagnóstico.

### Solver

- Evolução contínua das restrições do modelo CP-SAT.
- Suporte a disponibilidade por período.
- Consolidação das regras de professores base.
- Auditoria integrada ao processo de geração.

---

## Alterado

### Arquitetura

- Reorganização dos módulos do projeto.
- Separação definitiva entre Solver e Diagnóstico.
- Definição do fluxo oficial do sistema.

### Auditoria

- Padronização do retorno dos auditores.
- Centralização das consultas de restrições.
- Evolução do `ContextoAuditoria`.

---

## Planejado

### Diagnóstico

- RegraProfessorBase
- RegraChoque
- RegraMaximoDiario
- RegraDistribuicao

### Sugestões

- Motor de recomendações.
- Priorização automática.
- Simulação de alterações.

### Relatórios

- Relatório técnico.
- Relatório gerencial.
- Indicadores de qualidade.

---

# Histórico de versões

## Fundação

- Estrutura inicial do projeto.
- Banco de dados.
- Interface inicial.

---

## Solver

- Integração com Google OR-Tools.
- Modelagem matemática.
- Primeira geração automática de horários.

---

## Auditoria

- Auditorias independentes.
- ContextoAuditoria.
- Padronização dos resultados.

---

## Diagnóstico

- Infraestrutura inicial.
- Consulta de restrições.
- Primeiras regras.

---

# Convenções

Este documento registra apenas alterações relevantes.

Mudanças pequenas de implementação ou correções internas não precisam ser registradas, salvo quando impactarem a arquitetura, o comportamento do sistema ou funcionalidades disponíveis ao usuário.