# 08 · Transformador de potencial

[Índice da documentação](README.md) · [Baixar a skill](../skills/08-transformador-potencial.zip)

**Grupo:** Subestação

**O equipamento:** Reduz tensões elevadas para valores usados por medição e proteção. **Por que manter:** Mantém a exatidão da medição e a referência de tensão da proteção.

## O que a skill faz

Gera quatro documentos Word (.docx) para transformador de potencial: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de transformador de potencial para a Usina Exemplo, documento DOC-001."*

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
| `transformador-potencial-inspecao.docx` | Ficha de inspeção visual |
| `transformador-potencial-preventiva.docx` | Ficha de manutenção preventiva |
| `transformador-potencial-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `transformador-potencial-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Procurar vazamentos
2. Observar isolador
3. Verificar aterramento
4. Conferir fusíveis secundários

### Manutenção preventiva · periodicidade sugerida: anual

1. Reapertar terminais
2. Limpar isolador
3. Revisar vedações

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Ensaiar relação e polaridade
2. Medir resistência de isolamento
3. Medir capacitância

## Como executar

Descompacte `08-transformador-potencial.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
