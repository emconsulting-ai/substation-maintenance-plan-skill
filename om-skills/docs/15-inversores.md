# 15 · Inversores

[Índice da documentação](README.md) · [Baixar a skill](../skills/15-inversores.zip)

**Grupo:** Usina solar

**O equipamento:** Convertem a corrente contínua dos módulos em corrente alternada. **Por que manter:** Mantém disponibilidade e rendimento da usina.

## O que a skill faz

Gera quatro documentos Word (.docx) para inversores: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de inversores para a Usina Exemplo, documento DOC-001."*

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
| `inversores-inspecao.docx` | Ficha de inspeção visual |
| `inversores-preventiva.docx` | Ficha de manutenção preventiva |
| `inversores-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `inversores-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Ler alarmes
2. Verificar filtros de ar
3. Observar vedações
4. Conferir ruído dos ventiladores

### Manutenção preventiva · periodicidade sugerida: anual

1. Limpar filtros
2. Reapertar terminais CC e CA
3. Atualizar parâmetros conforme fabricante

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Termografar conexões
2. Comparar rendimento entre unidades
3. Testar proteções

## Como executar

Descompacte `15-inversores.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
