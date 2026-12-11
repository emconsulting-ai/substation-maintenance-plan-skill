# 21 · Sala de controle e painéis

[Índice da documentação](README.md) · [Baixar a skill](../skills/21-sala-controle-paineis.zip)

**Grupo:** Sistemas auxiliares

**O equipamento:** Ambiente que abriga painéis, nobreaks e supervisão. **Por que manter:** Preserva as condições de operação dos equipamentos eletrônicos.

## O que a skill faz

Gera quatro documentos Word (.docx) para sala de controle e painéis: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de sala de controle e painéis para a Usina Exemplo, documento DOC-001."*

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
| `sala-controle-paineis-inspecao.docx` | Ficha de inspeção visual |
| `sala-controle-paineis-preventiva.docx` | Ficha de manutenção preventiva |
| `sala-controle-paineis-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `sala-controle-paineis-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Verificar climatização
2. Observar alarmes ativos
3. Conferir iluminação de emergência
4. Checar organização de cabos

### Manutenção preventiva · periodicidade sugerida: anual

1. Limpar painéis
2. Reapertar bornes
3. Testar nobreak

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Termografar painéis
2. Medir temperatura e umidade
3. Testar redundância de rede

## Como executar

Descompacte `21-sala-controle-paineis.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
