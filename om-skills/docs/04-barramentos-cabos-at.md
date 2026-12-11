# 04 · Barramentos e cabos de alta tensão

[Índice da documentação](README.md) · [Baixar a skill](../skills/04-barramentos-cabos-at.zip)

**Grupo:** Subestação

**O equipamento:** Condutores que interligam os equipamentos de alta tensão no pátio. **Por que manter:** Evita aquecimento em conectores e falhas de isolação.

## O que a skill faz

Gera quatro documentos Word (.docx) para barramentos e cabos de alta tensão: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de barramentos e cabos de alta tensão para a Usina Exemplo, documento DOC-001."*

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
| `barramentos-cabos-at-inspecao.docx` | Ficha de inspeção visual |
| `barramentos-cabos-at-preventiva.docx` | Ficha de manutenção preventiva |
| `barramentos-cabos-at-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `barramentos-cabos-at-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Observar flechas e distâncias
2. Verificar isoladores de suporte
3. Procurar sinais de aquecimento
4. Checar presença de ninhos

### Manutenção preventiva · periodicidade sugerida: anual

1. Reapertar conectores
2. Limpar isoladores
3. Tratar pontos de oxidação

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Termografar conectores
2. Medir resistência de contato
3. Verificar efeito corona

## Como executar

Descompacte `04-barramentos-cabos-at.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
