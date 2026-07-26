# Roadmap do Mentiva

Versão do documento: 1.0

Última atualização: Julho/2026

---

# Objetivo

Este documento apresenta o planejamento de evolução do Mentiva.

Cada versão representa um conjunto de funcionalidades concluídas e validadas, servindo como referência para o desenvolvimento do projeto.

---

# Status Geral

Legenda:

- ✅ Concluído
- 🚧 Em desenvolvimento
- 📋 Planejado
- 💡 Ideia futura

---

# Versão 0.1 — Fundação

Objetivo: criar a base do projeto.

## Entregas

- ✅ Estrutura inicial do projeto
- ✅ Banco SQLite
- ✅ Modelos principais
- ✅ Repositórios
- ✅ Camada de serviços
- ✅ Interface inicial
- ✅ Persistência de dados

Status: Concluída

---

# Versão 0.5 — Solver

Objetivo: gerar horários automaticamente.

## Entregas

- ✅ Integração com Google OR-Tools (CP-SAT)
- ✅ Variáveis do modelo
- ✅ Restrições básicas
- ✅ Restrições de disponibilidade
- ✅ Professores base
- ✅ Distribuição por período (PP/SP)
- ✅ Geração automática da grade
- ✅ Primeiras auditorias

Status: Concluída

---

# Versão 0.8 — Auditoria

Objetivo: validar automaticamente as soluções.

## Entregas

- ✅ ContextoAuditoria
- ✅ AuditorCapacidadeProfessor
- ✅ AuditorCapacidadeTurma
- ✅ Padronização com AuditoriaResultado
- ✅ Auditorias independentes

Status: Concluída

---

# Versão 0.9 — Diagnóstico

Objetivo: explicar conflitos.

## Entregas

- 🚧 Estrutura do Motor de Diagnóstico
- 🚧 ConsultaRestricoes
- 🚧 RegraDisponibilidade
- 📋 RegraProfessorBase
- 📋 RegraChoque
- 📋 RegraMaximoDiario
- 📋 RegraDistribuicao
- 📋 Relatório de conflitos

Status: Em desenvolvimento

---

# Versão 1.0 — Plataforma

Objetivo: disponibilizar uma primeira versão completa para uso.

## Entregas

- 📋 Motor de Diagnóstico completo
- 📋 Motor de Sugestões
- 📋 Relatórios técnicos
- 📋 Documentação oficial
- 📋 Arquitetura consolidada
- 📋 Testes dos principais módulos

Status: Planejada

---

# Versão 1.5 — Inteligência

Objetivo: apoiar a tomada de decisão.

## Entregas

- 💡 Simulação de cenários
- 💡 Comparação entre soluções
- 💡 Indicadores de qualidade
- 💡 Ranking de conflitos
- 💡 Sugestões priorizadas

Status: Planejada

---

# Versão 2.0 — Plataforma Inteligente

Objetivo: tornar o Mentiva um sistema completo de apoio à gestão escolar.

## Entregas

- 💡 Diagnóstico avançado
- 💡 Sugestões automáticas
- 💡 Assistente de configuração
- 💡 Relatórios gerenciais
- 💡 Painéis de indicadores
- 💡 Exportação de dados
- 💡 APIs públicas

Status: Visão de longo prazo

---

# Documentação

Documentos oficiais:

- ✅ 00_VISÃO_GERAL.md
- ✅ 01_ARQUITETURA.md
- 🚧 ROADMAP.md
- 📋 CHANGELOG.md
- 📋 MANIFESTO.md
- 📋 CONTRIBUINDO.md

---

# Critérios para evolução de versão

Uma versão somente será considerada concluída quando:

- todas as funcionalidades planejadas estiverem implementadas;
- os testes forem aprovados;
- a documentação estiver atualizada;
- o changelog estiver registrado.

---

# Processo de desenvolvimento

Cada Sprint seguirá o fluxo:

Especificação
↓
Arquitetura
↓
Implementação
↓
Testes
↓
Documentação
↓
Entrega

---

# Visão de longo prazo

O Mentiva continuará evoluindo para oferecer:

- geração automática de horários;
- auditoria técnica;
- diagnóstico explicativo;
- sugestões inteligentes;
- indicadores de qualidade;
- simulações de cenários;
- apoio à decisão para gestores escolares.

---

# Missão

Construir uma plataforma robusta, transparente e evolutiva para apoiar instituições de ensino na elaboração de horários escolares de alta qualidade.