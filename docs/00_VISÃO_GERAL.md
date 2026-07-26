# Arquitetura do Mentiva

Versão do documento: 1.0

---

# Objetivo

Este documento descreve a arquitetura oficial do Mentiva, seus módulos, responsabilidades, princípios de projeto e fluxo de funcionamento.

A arquitetura foi concebida para garantir:

- baixo acoplamento;
- alta coesão;
- facilidade de manutenção;
- escalabilidade;
- rastreabilidade das decisões;
- evolução contínua.

---

# Visão Geral

O Mentiva é organizado em camadas especializadas.

Cada camada possui uma única responsabilidade e comunica-se com as demais por meio de interfaces bem definidas.

```

```
                 Interface

                     │

         ┌───────────┼───────────┐

         ▼           ▼           ▼

     Cadastros   Configuração  Relatórios

                     │

                     ▼

            Domínio Escolar

                     │

        ┌────────────┼────────────┐

        ▼            ▼            ▼

 Professores     Turmas      Componentes

                     │

                     ▼

                 Lotações

                     │

                     ▼

                Restrições

                     │

                     ▼

                   Solver

                     │

                     ▼

             Horário Gerado

         ┌───────────┴───────────┐

         ▼                       ▼

    Auditoria              Diagnóstico

         ▼                       ▼

     Relatórios            Sugestões
```

---

# Princípios Arquiteturais

O desenvolvimento segue os seguintes princípios:

## Responsabilidade Única

Cada módulo deve possuir apenas uma responsabilidade.

## Baixo Acoplamento

Os módulos não devem depender da implementação interna de outros módulos.

## Alta Coesão

Cada componente deve conter funcionalidades relacionadas ao mesmo domínio.

## Arquitetura Evolutiva

Novos módulos podem ser adicionados sem alterar significativamente os existentes.

## Orientação ao Domínio

As regras do negócio escolar são o centro da arquitetura.

---

# Camadas

## 1. Interface

Responsável pela interação com o usuário.

Exemplos:

- telas;
- menus;
- formulários;
- relatórios.

A interface nunca implementa regras de negócio.

---

## 2. Domínio Escolar

Representa os elementos reais da escola.

Principais entidades:

- Professor
- Turma
- Componente Curricular
- Lotação
- Restrição
- Calendário

Toda regra escolar pertence ao domínio.

---

## 3. Solver

Responsável exclusivamente pela modelagem matemática.

Funções:

- criar variáveis;
- criar restrições;
- otimizar;
- produzir solução.

O Solver não explica resultados.

---

## 4. Auditoria

Verifica automaticamente a consistência da solução.

Exemplos:

- carga horária;
- capacidade das turmas;
- capacidade dos professores;
- horários livres;
- distribuição das aulas.

---

## 5. Diagnóstico

Explica por que um problema ocorreu.

Exemplos:

- conflito de disponibilidade;
- excesso de carga diária;
- choque entre professores;
- incompatibilidade entre restrições.

---

## 6. Sugestões

Transforma diagnósticos em recomendações.

Exemplos:

- alterar disponibilidade;
- mover aulas;
- flexibilizar restrições;
- redistribuir carga.

---

## 7. Relatórios

Apresenta os resultados ao usuário.

Tipos:

- horário;
- auditoria;
- diagnóstico;
- indicadores;
- estatísticas.

---

# Fluxo do Sistema

```

```
Cadastro

↓

Domínio Escolar

↓

Solver

↓

Horário Gerado

↓

Auditoria

↓

Diagnóstico

↓

Sugestões

↓

Relatórios
```

---

# Organização do Código

```

```
Mentiva_Horarios/

docs/

dados/

modelos/

repository/

services/

solver/

auditoria/

diagnostico/

interface/

tests/

scripts/
```

---

# Auditoria

Cada auditor possui apenas uma responsabilidade.

Exemplos:

- AuditorCargaProfessor
- AuditorCargaTurma
- AuditorDisponibilidade
- AuditorConsistencia

Todos retornam um objeto comum:

```

```python
AuditoriaResultado
```

---

# Diagnóstico

O diagnóstico é baseado em regras independentes.

Exemplo:

```

```text
RegraDisponibilidade

↓

RegraProfessorBase

↓

RegraChoque

↓

RegraMaximoDiario

↓

RegraDistribuicao

↓

Diagnóstico Final
```

Cada regra responde apenas:

> Esta posição pode receber uma aula?

---

# Motor de Sugestões

O Motor de Sugestões utiliza os diagnósticos para produzir recomendações.

Fluxo:

```

```
Diagnóstico

↓

Análise

↓

Sugestões

↓

Priorização

↓

Relatório
```

---

# Dependências

A arquitetura estabelece as seguintes dependências permitidas:

```

```
Interface
      ↓
Domínio
      ↓
Solver
      ↓
Auditoria
      ↓
Diagnóstico
      ↓
Sugestões
```

Dependências inversas não são permitidas.

---

# Evolução

Novos módulos devem respeitar esta arquitetura.

Toda alteração arquitetural relevante deve ser registrada em um ADR (Architecture Decision Record).

---

# Objetivo Final

O Mentiva deverá ser capaz de responder quatro perguntas fundamentais:

1. Existe uma solução?
2. A solução é consistente?
3. Caso não exista solução, por quê?
4. O que pode ser alterado para que exista?

Essa capacidade diferencia o Mentiva de um simples gerador de horários, tornando-o uma plataforma de apoio à decisão para gestão escolar.

---

# Conclusão

A arquitetura do Mentiva foi projetada para ser modular, extensível e orientada ao domínio escolar.

Essa organização permitirá que o sistema evolua continuamente, incorporando novas funcionalidades sem comprometer a estabilidade e a qualidade do projeto.