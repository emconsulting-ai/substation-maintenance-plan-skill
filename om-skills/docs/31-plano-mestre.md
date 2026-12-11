# 31 · Plano mestre de manutenção

[Índice da documentação](README.md) · [Baixar a skill](../skills/31-plano-mestre.zip)

## O que a skill faz

Monta um único documento Word com o plano de manutenção da instalação, reunindo só os equipamentos que ela tem. Para cada equipamento entram as listas de inspeção visual, preventiva e preditiva.

## Quando usar

Peça ao agente, por exemplo: *"Monte o plano mestre da Usina Exemplo com inversores, disjuntores e módulos fotovoltaicos."*

## Entradas

| Entrada | Parâmetro | Se não informar |
|---|---|---|
| Tipo | `--tipo mestre` | obrigatório informar |
| Equipamentos | `--ativos` (lista de identificadores) | todos os 30 |
| Nome da instalação | `--instalacao` | Usina Exemplo |
| Número do documento | `--numero` | PREENCHER |
| Pasta de saída | `--saida` | saida |

## Saída

`plano-mestre.docx`

## Como executar

```bash
pip install python-docx
python scripts/gerar.py --tipo mestre --instalacao "Usina Exemplo" --numero PM-001 --ativos inversores disjuntores modulos-fotovoltaicos
```

Confira a contagem de equipamentos no início do documento: um identificador digitado errado é ignorado sem aviso.

## Identificadores aceitos

| Identificador | Equipamento |
|---|---|
| `transformador-elevador` | [Transformador elevador a óleo](01-transformador-elevador.md) |
| `transformador-aterramento` | [Transformador de aterramento](02-transformador-aterramento.md) |
| `linhas-transmissao` | [Linhas de transmissão](03-linhas-transmissao.md) |
| `barramentos-cabos-at` | [Barramentos e cabos de alta tensão](04-barramentos-cabos-at.md) |
| `disjuntores` | [Disjuntores de alta tensão](05-disjuntores.md) |
| `chaves-seccionadoras` | [Chaves seccionadoras](06-chaves-seccionadoras.md) |
| `transformador-corrente` | [Transformador de corrente](07-transformador-corrente.md) |
| `transformador-potencial` | [Transformador de potencial](08-transformador-potencial.md) |
| `para-raios` | [Para-raios](09-para-raios.md) |
| `spda-aterramento` | [SPDA e aterramento](10-spda-aterramento.md) |
| `rede-cabos-mt` | [Rede e cabos de média tensão](11-rede-cabos-mt.md) |
| `cubiculos-mt` | [Cubículos de média tensão](12-cubiculos-mt.md) |
| `modulos-fotovoltaicos` | [Módulos fotovoltaicos](13-modulos-fotovoltaicos.md) |
| `rastreadores-solares` | [Rastreadores solares](14-rastreadores-solares.md) |
| `inversores` | [Inversores](15-inversores.md) |
| `skids-pcs` | [Skids e sistemas de conversão de potência](16-skids-pcs.md) |
| `estacao-meteorologica` | [Estação meteorológica](17-estacao-meteorologica.md) |
| `transformador-servico-auxiliar` | [Transformador de serviço auxiliar](18-transformador-servico-auxiliar.md) |
| `quadros-bt` | [Quadros elétricos de baixa tensão](19-quadros-bt.md) |
| `sistema-auxiliar-cc` | [Sistema auxiliar em corrente contínua](20-sistema-auxiliar-cc.md) |
| `sala-controle-paineis` | [Sala de controle e painéis](21-sala-controle-paineis.md) |
| `protecao-supervisao` | [Proteção e supervisão](22-protecao-supervisao.md) |
| `medicao-faturamento` | [Medição e faturamento](23-medicao-faturamento.md) |
| `gerador-diesel` | [Gerador diesel de emergência](24-gerador-diesel.md) |
| `cftv` | [CFTV](25-cftv.md) |
| `combate-incendio` | [Sistema de combate a incêndio](26-combate-incendio.md) |
| `patio-subestacao` | [Estruturas do pátio da subestação](27-patio-subestacao.md) |
| `edificacoes-civis` | [Edificações civis](28-edificacoes-civis.md) |
| `oleo-isolante` | [Óleo isolante](29-oleo-isolante.md) |
| `areas-externas` | [Áreas externas](30-areas-externas.md) |

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
