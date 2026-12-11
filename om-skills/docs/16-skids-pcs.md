# 16 · Skids e sistemas de conversão de potência

[Índice da documentação](README.md) · [Baixar a skill](../skills/16-skids-pcs.zip)

**Grupo:** Usina solar

**O equipamento:** Conjuntos montados em base única com conversão, transformação e proteção. **Por que manter:** Cuida do conjunto como um todo, incluindo estrutura e climatização.

## O que a skill faz

Gera quatro documentos Word (.docx) para skids e sistemas de conversão de potência: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de skids e sistemas de conversão de potência para a Usina Exemplo, documento DOC-001."*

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
| `skids-pcs-inspecao.docx` | Ficha de inspeção visual |
| `skids-pcs-preventiva.docx` | Ficha de manutenção preventiva |
| `skids-pcs-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `skids-pcs-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Observar base e estrutura
2. Verificar vazamentos
3. Conferir climatização
4. Checar sinalização

### Manutenção preventiva · periodicidade sugerida: anual

1. Limpar compartimentos
2. Reapertar conexões
3. Revisar vedações

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Termografar quadros
2. Analisar óleo do transformador
3. Medir isolamento

## Como executar

Descompacte `16-skids-pcs.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
