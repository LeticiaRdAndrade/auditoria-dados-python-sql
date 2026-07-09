# Pipeline de Automação e Auditoria de Dados (Python & SQL)

Este projeto demonstra a integração entre o desenvolvimento de software backend e o ecossistema de banco de dados relacional. Ele simula um cenário real de mercado (como validação de cargas de dados/EDI ou sistemas legados), onde rotinas automatizadas realizam operações de CRUD e auditorias de integridade para garantir a qualidade dos dados (QA).

## Fluxo de Funcionamento

1. **Camada de Dados (SQL):** Execução de consultas estruturadas para filtragem condicional (`WHERE`, `IS NULL`) e manipulação de registros de forma direta no banco.
2. **Camada de Processamento (Python):** Utilização do módulo nativo `sqlite3` para orquestrar as conexões, injetar parâmetros de forma segura (prevenção contra SQL Injection) e formatar relatórios dinâmicos diretamente no console.

## Tecnologias e Conceitos Utilizados
- **Python 3:** Estruturas condicionais, loops, passagem de parâmetros dinâmicos e tratamento de exceções (`try/except/finally`).
- **SQL / SQLite:** Criação de tabelas, inserções em lote, filtros condicionais (`WHERE`, `IS NULL`), cláusulas de exclusão (`DELETE`) e agregação (`COUNT`).
- **Segurança de Dados:** Implementação de *Prepared Statements* (`?`) para blindagem contra ataques de Injeção de SQL.

## Soluções Backend Implementadas
- **CRUD Completo:** Funções reutilizáveis e parametrizadas para inserção e remoção de registros.
- **Auditoria Automática (QA):** Varredura inteligente que identifica no banco produtos com quebras de regras de negócio (como preços ausentes ou negativos) e gera alertas formatados.