# 11 · Rede e cabos de média tensão

[Índice da documentação](README.md) · [Baixar a skill](../skills/11-rede-cabos-mt.zip)

**Grupo:** Usina solar

**O equipamento:** Cabos e terminações que coletam a energia das unidades de conversão. **Por que manter:** Antecipa falhas de isolação e infiltração em caixas e valas.

## O que a skill faz

Gera quatro documentos Word (.docx) para rede e cabos de média tensão: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de rede e cabos de média tensão para a Usina Exemplo, documento DOC-001."*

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
| `rede-cabos-mt-inspecao.docx` | Ficha de inspeção visual |
| `rede-cabos-mt-preventiva.docx` | Ficha de manutenção preventiva |
| `rede-cabos-mt-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `rede-cabos-mt-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Inspecionar caixas de passagem
2. Verificar terminações
3. Observar identificação dos circuitos
4. Checar drenagem de valas

### Manutenção preventiva · periodicidade sugerida: anual

1. Limpar terminações
2. Vedar eletrodutos
3. Recompor tampas

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Termografar terminações
2. Medir resistência de isolamento
3. Executar ensaio de baixa frequência

## Como executar

Descompacte `11-rede-cabos-mt.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
