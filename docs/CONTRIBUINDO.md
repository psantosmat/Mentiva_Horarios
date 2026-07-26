# Guia de Contribuição

Versão do documento: 1.0

---

# Objetivo

Este documento estabelece os padrões de desenvolvimento do Mentiva.

Seu objetivo é garantir que toda evolução do projeto mantenha a mesma qualidade de arquitetura, organização e documentação.

Todos os desenvolvimentos devem seguir estas diretrizes.

---

# Filosofia

Antes de escrever código, devemos compreender o problema.

Antes de implementar uma solução, devemos definir sua arquitetura.

Antes de concluir uma Sprint, devemos garantir que a documentação esteja atualizada.

---

# Fluxo Oficial de Desenvolvimento

Toda funcionalidade deverá seguir o seguinte fluxo:

```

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

```

Nenhuma etapa deve ser ignorada.

---

# Organização do Código

Cada módulo deve possuir uma responsabilidade única.

Exemplo:

```

solver/

auditoria/

diagnostico/

repository/

services/

interface/

```

Não misturar responsabilidades.

---

# Padrões de Código

## Legibilidade

Priorize código simples e claro.

Prefira nomes descritivos.

Evite abreviações desnecessárias.

---

## Responsabilidade Única

Cada classe deve possuir apenas uma responsabilidade.

Cada função deve resolver um único problema.

---

## Baixo Acoplamento

Sempre que possível, utilize abstrações em vez de depender diretamente da implementação de outros módulos.

---

## Tratamento de Erros

Mensagens de erro devem ser:

- objetivas;
- compreensíveis;
- úteis para o usuário ou desenvolvedor.

---

# Documentação

Toda funcionalidade relevante deve atualizar, quando necessário:

- Visão Geral
- Arquitetura
- Roadmap
- Changelog

Mudanças arquiteturais importantes também devem gerar um ADR.

---

# Testes

Sempre que possível:

- criar testes para novas funcionalidades;
- validar regras existentes;
- evitar regressões.

Nenhuma funcionalidade deve ser considerada concluída sem validação.

---

# Commits

Utilizar mensagens claras.

Exemplos:

```

feat: adiciona auditor de disponibilidade

fix: corrige validação de carga horária

refactor: reorganiza ConsultaRestricoes

docs: atualiza arquitetura do diagnóstico

test: adiciona testes da auditoria

```

---

# Estrutura de Sprints

Cada Sprint deverá conter:

- objetivo;
- funcionalidades;
- critérios de conclusão;
- validação;
- documentação.

---

# Critérios para Encerramento de uma Sprint

Uma Sprint somente será considerada concluída quando:

- a funcionalidade estiver implementada;
- os testes forem aprovados;
- a documentação estiver atualizada;
- o código estiver organizado;
- o projeto permanecer compilando e executando normalmente.

---

# Qualidade

Antes de adicionar novas funcionalidades, devemos garantir a estabilidade das existentes.

Correções e refatorações são parte natural do desenvolvimento.

---

# Decisões Arquiteturais

Mudanças significativas devem ser registradas em ADRs (Architecture Decision Records).

Cada ADR deve responder:

- Qual problema existia?
- Quais alternativas foram consideradas?
- Qual decisão foi tomada?
- Quais as consequências dessa decisão?

---

# Colaboração

Toda contribuição deve buscar:

- simplicidade;
- clareza;
- consistência;
- reutilização;
- facilidade de manutenção.

---

# Compromisso

O Mentiva é um projeto de longo prazo.

Cada contribuição deve fortalecer sua arquitetura, melhorar sua qualidade e facilitar sua evolução.

O objetivo não é apenas adicionar funcionalidades, mas construir uma plataforma sólida, confiável e sustentável.