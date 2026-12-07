 
# AegisSIEM

Sistema modular de gerenciamento e análise de eventos de segurança (SIEM), desenvolvido em Python, com foco em defesa cibernética, Blue Team e operações de SOC.

## Objetivo

Desenvolver uma solução capaz de coletar, normalizar e analisar registros de segurança, identificar comportamentos potencialmente suspeitos e gerar alertas.

## Status do projeto

Em desenvolvimento — fase inicial de implementação.

Versão v0.1.0 planejada.

## Funcionalidades implementadas

- Laboratório de detecção básica por limite de tentativas.
- Laboratório interativo de detecção.
- Validação de entradas.
- Tratamento de exceções.
- Rejeição de valores inválidos.

## Testes realizados

| Laboratório | Testes manuais | Resultado |
|---|---:|---|
| Detecção básica | 5 | Aprovados |
| Detecção interativa | 9 | Aprovados |
| Total | 14 | Aprovados |

## Tecnologias

- Python 3.14
- Git
- GitHub

## Como executar os laboratórios

```bash
python labs/01_detection_basics.py
python labs/02_detection_input.py
```

## Arquitetura planejada

Monólito modular com separação de responsabilidades.

## Próximas funcionalidades

- Coleta de logs JSONL.
- Normalização de eventos.
- Motor de detecção.
- Geração de alertas.
- Banco de dados SQLite.
- Testes automatizados.
- Dashboard SOC.
- Correlação de eventos.

## Segurança e privacidade

Os laboratórios utilizam dados simulados. Os testes de segurança serão realizados exclusivamente em ambientes próprios, controlados ou explicitamente autorizados.

## Limitações atuais

O projeto ainda não constitui um SIEM operacional. As funcionalidades implementadas são laboratórios educacionais que servirão de base para o desenvolvimento do sistema.

## Licença

Este projeto está licenciado sob a licença MIT.
Consulte o arquivo [LICENSE](LICENSE) para mais detalhes.
