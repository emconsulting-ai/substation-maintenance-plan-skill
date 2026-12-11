# 23 · Medição e faturamento

[Índice da documentação](README.md) · [Baixar a skill](../skills/23-medicao-faturamento.zip)

**Grupo:** Proteção e controle

**O equipamento:** Medidores e instrumentos que contabilizam a energia entregue. **Por que manter:** Evita divergências de faturamento.

## O que a skill faz

Gera quatro documentos Word (.docx) para medição e faturamento: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de medição e faturamento para a Usina Exemplo, documento DOC-001."*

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
| `medicao-faturamento-inspecao.docx` | Ficha de inspeção visual |
| `medicao-faturamento-preventiva.docx` | Ficha de manutenção preventiva |
| `medicao-faturamento-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `medicao-faturamento-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Conferir lacres
2. Ler mostradores
3. Verificar comunicação
4. Observar aterramento

### Manutenção preventiva · periodicidade sugerida: anual

1. Reapertar bornes
2. Limpar painel
3. Salvar memória de massa

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Aferir medidores
2. Comparar medição principal e retaguarda
3. Verificar relação dos instrumentos

## Como executar

Descompacte `23-medicao-faturamento.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
