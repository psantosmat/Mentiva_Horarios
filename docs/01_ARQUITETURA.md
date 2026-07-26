# Arquitetura do Mentiva

Versão: 2.0
Status: Em desenvolvimento

---

# 1. Visão Geral

O Mentiva é uma plataforma para planejamento, geração, auditoria, diagnóstico e evolução inteligente de horários escolares.

O objetivo do projeto é ir além da simples geração de horários, oferecendo ferramentas que auxiliem gestores escolares a compreender, validar e melhorar automaticamente uma grade horária.

O sistema utiliza otimização matemática (Google OR-Tools CP-SAT) combinada com módulos especializados de auditoria e diagnóstico.

---

# 2. Objetivos

O Mentiva possui cinco objetivos principais:

- gerar horários viáveis;
- validar automaticamente a solução encontrada;
- explicar conflitos e inviabilidades;
- sugerir melhorias na configuração das restrições;
- permitir simulações antes da geração definitiva.

---

# 3. Princípios Arquiteturais

O desenvolvimento segue os seguintes princípios:

- Responsabilidade Única (Single Responsibility Principle);
- Baixo Acoplamento;
- Alta Coesão;
- Separação entre domínio e infraestrutura;
- Componentes reutilizáveis;
- Regras independentes;
- Arquitetura evolutiva;
- Código orientado ao domínio escolar.

---

# 4. Arquitetura Geral

O Mentiva está organizado em módulos independentes.
