# 30 · Áreas externas

[Índice da documentação](README.md) · [Baixar a skill](../skills/30-areas-externas.zip)

**Grupo:** Segurança e infraestrutura

**O equipamento:** Vegetação, vias de acesso e drenagem ao redor da instalação. **Por que manter:** Evita sombreamento, erosão e dificuldade de acesso.

## O que a skill faz

Gera quatro documentos Word (.docx) para áreas externas: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de áreas externas para a Usina Exemplo, documento DOC-001."*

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
| `areas-externas-inspecao.docx` | Ficha de inspeção visual |
| `areas-externas-preventiva.docx` | Ficha de manutenção preventiva |
| `areas-externas-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `areas-externas-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Observar altura da vegetação
2. Verificar vias de acesso
3. Conferir drenagem
4. Checar erosões

### Manutenção preventiva · periodicidade sugerida: anual

1. Roçar vegetação
2. Desobstruir drenos
3. Recompor cascalho

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Mapear erosão por drone
2. Avaliar sombreamento
3. Inspecionar após chuvas intensas

## Como executar

Descompacte `30-areas-externas.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
