# 17 · Estação meteorológica

[Índice da documentação](README.md) · [Baixar a skill](../skills/17-estacao-meteorologica.zip)

**Grupo:** Usina solar

**O equipamento:** Mede irradiância, temperatura e outras variáveis do local. **Por que manter:** Sem dados confiáveis não há como avaliar o desempenho da usina.

## O que a skill faz

Gera quatro documentos Word (.docx) para estação meteorológica: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de estação meteorológica para a Usina Exemplo, documento DOC-001."*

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
| `estacao-meteorologica-inspecao.docx` | Ficha de inspeção visual |
| `estacao-meteorologica-preventiva.docx` | Ficha de manutenção preventiva |
| `estacao-meteorologica-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `estacao-meteorologica-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Verificar limpeza dos sensores
2. Conferir nivelamento
3. Observar cabos
4. Checar comunicação

### Manutenção preventiva · periodicidade sugerida: anual

1. Limpar piranômetros
2. Substituir dessecante
3. Revisar alimentação

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Comparar leituras entre sensores
2. Calibrar conforme certificado
3. Auditar falhas de dados

## Como executar

Descompacte `17-estacao-meteorologica.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
