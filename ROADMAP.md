
# AegisSIEM — Roadmap

## Objetivo

Desenvolver incrementalmente um SIEM modular em Python,
com foco em defesa cibernética, Blue Team e operações de SOC.

## Fase inicial — Fundamentos

- [x] Planejamento do projeto.
- [x] Definição dos requisitos iniciais.
- [x] Definição da arquitetura.
- [x] Estudo de modelagem de ameaças.
- [x] Configuração do ambiente Python.
- [x] Configuração do Git.
- [x] Laboratório de detecção básica.
- [x] Laboratório de detecção interativa.
- [x] Validação de entradas.
- [x] Tratamento de exceções.
- [x] Execução de 14 testes manuais.
- [x] Primeira publicação no GitHub.
- [x] Criação da licença MIT.

## v0.1.0 — Log Analyzer

Status: Em desenvolvimento.

- [ ] Criar logs simulados em JSONL.
- [ ] Desenvolver o coletor de logs.
- [ ] Desenvolver o parser de eventos.
- [ ] Validar campos dos eventos.
- [ ] Implementar regras básicas de detecção.
- [ ] Gerar alertas no terminal.
- [ ] Implementar testes automatizados.
- [ ] Documentar a versão.
- [ ] Publicar a primeira release.

## v0.2.0 — Event Storage

- [ ] Implementar banco de dados SQLite.
- [ ] Armazenar eventos e alertas.
- [ ] Implementar consultas parametrizadas.
- [ ] Implementar consultas e filtros.

## v0.3.0 — Detection Engine

- [ ] Implementar regras configuráveis.
- [ ] Implementar níveis de severidade.
- [ ] Implementar janelas temporais.
- [ ] Implementar deduplicação de alertas.

## v0.4.0 — SOC Dashboard

- [ ] Desenvolver interface web com Flask.
- [ ] Visualizar eventos e alertas.
- [ ] Implementar gráficos e indicadores.
- [ ] Implementar filtros de pesquisa.

## v0.5.0 — Log Collectors

- [ ] Desenvolver coletores para Windows.
- [ ] Desenvolver coletores para Linux.
- [ ] Padronizar eventos de diferentes fontes.

## v0.6.0 — Event Correlation

- [ ] Implementar correlação de eventos.
- [ ] Identificar padrões suspeitos.
- [ ] Mapear detecções ao MITRE ATT&CK.

## v0.7.0 — Security Hardening

- [ ] Implementar autenticação.
- [ ] Implementar controle de acesso.
- [ ] Implementar registros de auditoria.
- [ ] Revisar dependências e vulnerabilidades.

## v0.8.0 — Deployment

- [ ] Implementar suporte ao Docker.
- [ ] Documentar instalação e implantação.
- [ ] Validar configurações de segurança.

## v1.0.0 — Stable Release

- [ ] Realizar testes de integração.
- [ ] Revisar arquitetura e segurança.
- [ ] Consolidar documentação técnica.
- [ ] Publicar versão estável.

## Pesquisa e evolução futura

- [ ] Threat Intelligence.
- [ ] Inteligência artificial aplicada à detecção.
- [ ] Detecção de anomalias.
- [ ] Automação de respostas a incidentes.
- [ ] Segurança de infraestruturas críticas.
- [ ] Monitoramento de ambientes em nuvem.

## Observações

O roadmap poderá ser atualizado conforme os resultados
dos testes, pesquisas e necessidades do projeto.

Todas as atividades de segurança serão realizadas em
ambientes próprios, simulados ou explicitamente autorizados.
