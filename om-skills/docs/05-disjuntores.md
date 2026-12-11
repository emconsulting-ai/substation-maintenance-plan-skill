# 05 · Disjuntores de alta tensão

[Índice da documentação](README.md) · [Baixar a skill](../skills/05-disjuntores.zip)

**Grupo:** Subestação

**O equipamento:** Interrompem correntes de carga e de falta sob comando ou atuação da proteção. **Por que manter:** Garante que o equipamento abra quando for exigido.

## O que a skill faz

Gera quatro documentos Word (.docx) para disjuntores de alta tensão: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de disjuntores de alta tensão para a Usina Exemplo, documento DOC-001."*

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
| `disjuntores-inspecao.docx` | Ficha de inspeção visual |
| `disjuntores-preventiva.docx` | Ficha de manutenção preventiva |
| `disjuntores-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `disjuntores-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Conferir pressão do meio isolante
2. Ler contador de operações
3. Verificar armário de comando
4. Observar indicador de mola

### Manutenção preventiva · periodicidade sugerida: anual

1. Lubrificar mecanismo
2. Testar bobinas de abertura e fechamento
3. Reapertar bornes

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Medir tempos de operação
2. Medir resistência de contato
3. Analisar gás isolante

## Como executar

Descompacte `05-disjuntores.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
