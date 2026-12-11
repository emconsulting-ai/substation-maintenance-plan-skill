# 14 · Rastreadores solares

[Índice da documentação](README.md) · [Baixar a skill](../skills/14-rastreadores-solares.zip)

**Grupo:** Usina solar

**O equipamento:** Estruturas motorizadas que giram os módulos acompanhando o sol. **Por que manter:** Evita perda de geração por desalinhamento e danos em vento forte.

## O que a skill faz

Gera quatro documentos Word (.docx) para rastreadores solares: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de rastreadores solares para a Usina Exemplo, documento DOC-001."*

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
| `rastreadores-solares-inspecao.docx` | Ficha de inspeção visual |
| `rastreadores-solares-preventiva.docx` | Ficha de manutenção preventiva |
| `rastreadores-solares-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `rastreadores-solares-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Observar alinhamento das fileiras
2. Verificar alarmes do controlador
3. Checar estacas
4. Conferir cabos soltos

### Manutenção preventiva · periodicidade sugerida: anual

1. Lubrificar mancais
2. Reapertar estrutura
3. Testar posição de defesa

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Medir corrente dos motores
2. Aferir sensores de inclinação
3. Analisar histórico de rastreamento

## Como executar

Descompacte `14-rastreadores-solares.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
