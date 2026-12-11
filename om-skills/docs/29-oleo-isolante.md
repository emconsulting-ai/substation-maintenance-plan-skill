# 29 · Óleo isolante

[Índice da documentação](README.md) · [Baixar a skill](../skills/29-oleo-isolante.zip)

**Grupo:** Subestação

**O equipamento:** Fluido que isola e refrigera transformadores. **Por que manter:** A análise do óleo revela defeitos internos antes de uma falha.

## O que a skill faz

Gera quatro documentos Word (.docx) para óleo isolante: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de óleo isolante para a Usina Exemplo, documento DOC-001."*

## Entradas

| Entrada | Parâmetro | Se não informar |
|---|---|---|
| Nome da instalação | `--instalacao` | Usina Exemplo |
| Número do documento | `--numero` | PREENCHER |
| Tipo de documento | `--tipo` (`inspecao`, `preventiva`, `preditiva`, `plano`, `todos`) | todos |
| Pasta de saída | `--saida` | saida |

## Saídas

| Arquivo | Conteúdo |
|---|---|
| `oleo-isolante-inspecao.docx` | Ficha de inspeção visual |
| `oleo-isolante-preventiva.docx` | Ficha de manutenção preventiva |
| `oleo-isolante-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `oleo-isolante-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Conferir ponto de coleta
2. Verificar frascos e seringas
3. Observar cor da amostra
4. Registrar temperatura

### Manutenção preventiva · periodicidade sugerida: anual

1. Coletar amostra
2. Identificar e acondicionar
3. Enviar ao laboratório

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Analisar gases dissolvidos
2. Medir rigidez dielétrica
3. Medir teor de água

## Como executar

Descompacte `29-oleo-isolante.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
