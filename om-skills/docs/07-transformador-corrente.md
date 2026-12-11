# 07 · Transformador de corrente

[Índice da documentação](README.md) · [Baixar a skill](../skills/07-transformador-corrente.zip)

**Grupo:** Subestação

**O equipamento:** Reduz correntes elevadas para valores usados por medição e proteção. **Por que manter:** Mantém a exatidão da medição e a atuação correta dos relés.

## O que a skill faz

Gera quatro documentos Word (.docx) para transformador de corrente: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de transformador de corrente para a Usina Exemplo, documento DOC-001."*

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
| `transformador-corrente-inspecao.docx` | Ficha de inspeção visual |
| `transformador-corrente-preventiva.docx` | Ficha de manutenção preventiva |
| `transformador-corrente-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `transformador-corrente-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Procurar vazamentos
2. Observar nível de óleo
3. Verificar isolador
4. Conferir caixa secundária

### Manutenção preventiva · periodicidade sugerida: anual

1. Reapertar terminais primários e secundários
2. Limpar isolador
3. Vedar caixa de ligação

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Medir resistência de isolamento
2. Ensaiar relação de transformação
3. Medir fator de potência da isolação

## Como executar

Descompacte `07-transformador-corrente.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
