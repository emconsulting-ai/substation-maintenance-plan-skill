# 03 · Linhas de transmissão

[Índice da documentação](README.md) · [Baixar a skill](../skills/03-linhas-transmissao.zip)

**Grupo:** Subestação

**O equipamento:** Cabos, estruturas e isoladores que levam a energia até o ponto de conexão. **Por que manter:** Reduz desligamentos por vegetação, isoladores danificados e emendas aquecidas.

## O que a skill faz

Gera quatro documentos Word (.docx) para linhas de transmissão: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de linhas de transmissão para a Usina Exemplo, documento DOC-001."*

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
| `linhas-transmissao-inspecao.docx` | Ficha de inspeção visual |
| `linhas-transmissao-preventiva.docx` | Ficha de manutenção preventiva |
| `linhas-transmissao-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `linhas-transmissao-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Inspecionar faixa de servidão
2. Observar cabos e emendas
3. Verificar isoladores quebrados
4. Conferir sinalização das estruturas

### Manutenção preventiva · periodicidade sugerida: anual

1. Substituir ferragens danificadas
2. Roçar a faixa
3. Tratar corrosão nas estruturas

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Termografar emendas
2. Medir resistência de pé de torre
3. Inspecionar cabos com drone

## Como executar

Descompacte `03-linhas-transmissao.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
