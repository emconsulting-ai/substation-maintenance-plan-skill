# 28 · Edificações civis

[Índice da documentação](README.md) · [Baixar a skill](../skills/28-edificacoes-civis.zip)

**Grupo:** Segurança e infraestrutura

**O equipamento:** Prédios e instalações civis do empreendimento. **Por que manter:** Evita infiltrações e danos que afetem equipamentos.

## O que a skill faz

Gera quatro documentos Word (.docx) para edificações civis: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de edificações civis para a Usina Exemplo, documento DOC-001."*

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
| `edificacoes-civis-inspecao.docx` | Ficha de inspeção visual |
| `edificacoes-civis-preventiva.docx` | Ficha de manutenção preventiva |
| `edificacoes-civis-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `edificacoes-civis-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Procurar trincas
2. Observar infiltrações
3. Verificar esquadrias
4. Checar cobertura

### Manutenção preventiva · periodicidade sugerida: anual

1. Limpar calhas
2. Reparar pintura
3. Revisar instalações hidráulicas

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Termografar infiltrações
2. Medir iluminância
3. Avaliar estrutura com laudo

## Como executar

Descompacte `28-edificacoes-civis.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
