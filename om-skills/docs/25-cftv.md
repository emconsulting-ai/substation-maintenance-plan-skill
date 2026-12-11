# 25 · CFTV

[Índice da documentação](README.md) · [Baixar a skill](../skills/25-cftv.zip)

**Grupo:** Segurança e infraestrutura

**O equipamento:** Câmeras, gravação e rede de vigilância. **Por que manter:** Mantém o monitoramento e o registro de imagens disponíveis.

## O que a skill faz

Gera quatro documentos Word (.docx) para CFTV: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de CFTV para a Usina Exemplo, documento DOC-001."*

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
| `cftv-inspecao.docx` | Ficha de inspeção visual |
| `cftv-preventiva.docx` | Ficha de manutenção preventiva |
| `cftv-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `cftv-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Conferir imagem das câmeras
2. Verificar gravação
3. Observar suportes
4. Checar acessos

### Manutenção preventiva · periodicidade sugerida: anual

1. Limpar lentes
2. Reapertar conexões
3. Revisar fontes

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Medir qualidade de enlace
2. Testar autonomia do nobreak
3. Auditar retenção de imagens

## Como executar

Descompacte `25-cftv.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
