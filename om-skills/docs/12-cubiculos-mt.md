# 12 · Cubículos de média tensão

[Índice da documentação](README.md) · [Baixar a skill](../skills/12-cubiculos-mt.zip)

**Grupo:** Subestação e usina

**O equipamento:** Painéis blindados com os dispositivos de manobra e proteção de média tensão. **Por que manter:** Reduz risco de arco elétrico e de falha por umidade ou mau contato.

## O que a skill faz

Gera quatro documentos Word (.docx) para cubículos de média tensão: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de cubículos de média tensão para a Usina Exemplo, documento DOC-001."*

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
| `cubiculos-mt-inspecao.docx` | Ficha de inspeção visual |
| `cubiculos-mt-preventiva.docx` | Ficha de manutenção preventiva |
| `cubiculos-mt-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `cubiculos-mt-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Conferir sinalizações
2. Verificar resistências de aquecimento
3. Observar ruídos de descarga
4. Checar portas e travas

### Manutenção preventiva · periodicidade sugerida: anual

1. Limpar compartimentos
2. Reapertar barramentos
3. Testar intertravamentos

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Termografar por janelas de inspeção
2. Medir descargas parciais
3. Medir resistência de isolamento

## Como executar

Descompacte `12-cubiculos-mt.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
