# Mentiva Horários

## Arquitetura Oficial

Versão: 1.0

---

# Objetivo

O Mentiva Horários é um sistema para gestão escolar, planejamento e geração inteligente de horários, desenvolvido com foco em organização, escalabilidade, reutilização de componentes e facilidade de manutenção.

A arquitetura prioriza:

- Código limpo (Clean Code)
- Responsabilidade única (SRP)
- Baixo acoplamento
- Alta coesão
- Componentes reutilizáveis
- Interface padronizada
- Evolução contínua por sprints

---

# Arquitetura em Camadas

```
Interface
     │
Controllers
     │
Services
     │
Repositories
     │
Database
```

Cada camada possui responsabilidade única.

---

# Estrutura do Projeto

```
Mentiva_Horarios/
│
├── application/
├── controllers/
├── database/
├── domain/
├── exports/
├── infrastructure/
├── interface/
│   ├── componentes/
│   ├── dialogs/
│   ├── layout/
│   ├── paginas/
│   └── tema/
│
├── modelos/
├── repository/
├── services/
└── tests/
```

---

# Design System

Toda a interface deverá utilizar componentes reutilizáveis.

## Tema

```
interface/tema/
```

Componentes:

- cores.py
- fontes.py
- espacamentos.py
- icones.py
- estilos.py

Nenhum componente visual deverá utilizar cores, fontes ou espaçamentos definidos diretamente no código.

---

# Componentes Base

Todos os componentes reutilizáveis deverão ficar em:

```
interface/componentes/
```

Exemplos:

- tabela/
- formulario/
- botoes/
- dialogs/
- indicadores/
- layout/

---

# Hierarquia das Páginas

```
BasePage
      │
BaseCrudPage
      │
Páginas específicas
```

As páginas devem conter apenas a lógica específica do módulo.

Toda funcionalidade comum deverá permanecer nas classes base.

---

# Fluxo de Desenvolvimento

Cada funcionalidade seguirá o seguinte ciclo:

1. Planejamento
2. Arquitetura
3. Modelagem
4. Repository
5. Service
6. Controller
7. Interface
8. Testes
9. Auditoria
10. Encerramento da Sprint

---

# Convenções

## Modelos

Representam entidades do domínio.

Não acessam banco de dados.

---

## Repository

Responsável exclusivamente pelo acesso aos dados.

Não implementa regras de negócio.

---

## Service

Contém todas as regras de negócio.

---

## Controller

Comunicação entre Interface e Service.

---

## Interface

Responsável apenas pela apresentação.

Nunca implementa regras de negócio.

---

# Princípios

- Uma classe, uma responsabilidade.
- Evitar duplicação de código.
- Componentes reutilizáveis.
- Tipagem completa.
- Docstrings em classes e métodos públicos.
- Código simples e legível.

---

# Padrões de Qualidade

Antes de concluir uma sprint:

- Código revisado
- Imports organizados
- Tipagem validada
- Auditoria aprovada
- Interface padronizada
- Testes executados

---

# Roadmap Técnico

## Design System

- [ ] Componentes Base
- [ ] BasePage
- [ ] BaseCrudPage

## Interface

- [ ] Painel de Lotações
- [ ] Disponibilidades
- [ ] Restrições
- [ ] Consultas

## Inteligência

- [ ] Dashboard
- [ ] Estatísticas
- [ ] Sugestões automáticas
- [ ] IA para geração de horários

---

# Filosofia

Construir um sistema simples de entender, fácil de manter e preparado para crescer.

Cada decisão de arquitetura deve priorizar qualidade, reutilização e clareza do código.