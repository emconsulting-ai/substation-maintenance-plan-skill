# 22 · Proteção e supervisão

[Índice da documentação](README.md) · [Baixar a skill](../skills/22-protecao-supervisao.zip)

**Grupo:** Proteção e controle

**O equipamento:** Relés e sistema supervisório que detectam falhas e permitem operar a instalação. **Por que manter:** Confirma que ajustes, sinalizações e comandos continuam corretos.

## O que a skill faz

Gera quatro documentos Word (.docx) para proteção e supervisão: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de proteção e supervisão para a Usina Exemplo, documento DOC-001."*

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
| `protecao-supervisao-inspecao.docx` | Ficha de inspeção visual |
| `protecao-supervisao-preventiva.docx` | Ficha de manutenção preventiva |
| `protecao-supervisao-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `protecao-supervisao-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Ler eventos dos relés
2. Verificar sincronismo de horário
3. Conferir comunicação
4. Observar alarmes

### Manutenção preventiva · periodicidade sugerida: anual

1. Salvar cópia dos ajustes
2. Limpar equipamentos
3. Testar sinalizações

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Injetar corrente e tensão nos relés
2. Testar atuação de disjuntores
3. Conferir pontos do supervisório

## Como executar

Descompacte `22-protecao-supervisao.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
