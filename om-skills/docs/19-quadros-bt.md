# 19 · Quadros elétricos de baixa tensão

[Índice da documentação](README.md) · [Baixar a skill](../skills/19-quadros-bt.zip)

**Grupo:** Sistemas auxiliares

**O equipamento:** Distribuem e protegem os circuitos de baixa tensão. **Por que manter:** Reduz aquecimentos, desarmes indevidos e risco de choque.

## O que a skill faz

Gera quatro documentos Word (.docx) para quadros elétricos de baixa tensão: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de quadros elétricos de baixa tensão para a Usina Exemplo, documento DOC-001."*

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
| `quadros-bt-inspecao.docx` | Ficha de inspeção visual |
| `quadros-bt-preventiva.docx` | Ficha de manutenção preventiva |
| `quadros-bt-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `quadros-bt-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Conferir identificação
2. Verificar sinalizadores
3. Observar sinais de aquecimento
4. Checar vedação

### Manutenção preventiva · periodicidade sugerida: anual

1. Limpar interior
2. Reapertar bornes
3. Testar dispositivos diferenciais

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Termografar sob carga
2. Medir tensões e equilíbrio de fases
3. Medir isolamento

## Como executar

Descompacte `19-quadros-bt.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
