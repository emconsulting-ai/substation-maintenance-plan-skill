# 09 · Para-raios

[Índice da documentação](README.md) · [Baixar a skill](../skills/09-para-raios.zip)

**Grupo:** Subestação

**O equipamento:** Limitam sobretensões de descargas atmosféricas e manobras. **Por que manter:** Identifica degradação antes que o equipamento deixe de proteger.

## O que a skill faz

Gera quatro documentos Word (.docx) para para-raios: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de para-raios para a Usina Exemplo, documento DOC-001."*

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
| `para-raios-inspecao.docx` | Ficha de inspeção visual |
| `para-raios-preventiva.docx` | Ficha de manutenção preventiva |
| `para-raios-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `para-raios-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Observar invólucro quanto a danos
2. Ler contador de descargas
3. Verificar cabo de aterramento
4. Checar inclinação

### Manutenção preventiva · periodicidade sugerida: anual

1. Limpar invólucro
2. Reapertar conexões
3. Substituir identificação ilegível

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Medir corrente de fuga
2. Termografar o corpo
3. Medir resistência de isolamento

## Como executar

Descompacte `09-para-raios.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
