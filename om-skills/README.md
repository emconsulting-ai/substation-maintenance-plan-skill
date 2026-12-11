# Substation & Solar O&M Maintenance Skills

> 31 Agent Skills que geram fichas de campo, planos por equipamento e plano mestre de manutenção (.docx) para subestações e usinas fotovoltaicas.

**Energia · O&M · Manutenção** · Open source por [Movimento.ai](https://www.movimento.ai)

*English:* 31 agent skills that generate field checklists and maintenance plans for substations and solar plants.

**Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.

## Documentação

Cada skill tem uma página própria: [ver a documentação](docs/README.md).

## Como funciona

O documento é montado por script a partir de um catálogo em JSON. O agente não redige atividades. Para usar com o seu acervo, edite os arquivos em `catalogo/`.

## Como usar

Cada `.zip` em `skills/` é uma skill independente. O `SKILL.md` da raiz usa o catálogo inteiro.

```bash
pip install python-docx
python scripts/gerar.py --tipo todos --ativos inversores --instalacao "Usina Exemplo" --numero DOC-001
```

## Skills

| Skill | Equipamento |
|---|---|
| [01](skills/01-transformador-elevador.zip) | [Transformador elevador a óleo](docs/01-transformador-elevador.md) |
| [02](skills/02-transformador-aterramento.zip) | [Transformador de aterramento](docs/02-transformador-aterramento.md) |
| [03](skills/03-linhas-transmissao.zip) | [Linhas de transmissão](docs/03-linhas-transmissao.md) |
| [04](skills/04-barramentos-cabos-at.zip) | [Barramentos e cabos de alta tensão](docs/04-barramentos-cabos-at.md) |
| [05](skills/05-disjuntores.zip) | [Disjuntores de alta tensão](docs/05-disjuntores.md) |
| [06](skills/06-chaves-seccionadoras.zip) | [Chaves seccionadoras](docs/06-chaves-seccionadoras.md) |
| [07](skills/07-transformador-corrente.zip) | [Transformador de corrente](docs/07-transformador-corrente.md) |
| [08](skills/08-transformador-potencial.zip) | [Transformador de potencial](docs/08-transformador-potencial.md) |
| [09](skills/09-para-raios.zip) | [Para-raios](docs/09-para-raios.md) |
| [10](skills/10-spda-aterramento.zip) | [SPDA e aterramento](docs/10-spda-aterramento.md) |
| [11](skills/11-rede-cabos-mt.zip) | [Rede e cabos de média tensão](docs/11-rede-cabos-mt.md) |
| [12](skills/12-cubiculos-mt.zip) | [Cubículos de média tensão](docs/12-cubiculos-mt.md) |
| [13](skills/13-modulos-fotovoltaicos.zip) | [Módulos fotovoltaicos](docs/13-modulos-fotovoltaicos.md) |
| [14](skills/14-rastreadores-solares.zip) | [Rastreadores solares](docs/14-rastreadores-solares.md) |
| [15](skills/15-inversores.zip) | [Inversores](docs/15-inversores.md) |
| [16](skills/16-skids-pcs.zip) | [Skids e sistemas de conversão de potência](docs/16-skids-pcs.md) |
| [17](skills/17-estacao-meteorologica.zip) | [Estação meteorológica](docs/17-estacao-meteorologica.md) |
| [18](skills/18-transformador-servico-auxiliar.zip) | [Transformador de serviço auxiliar](docs/18-transformador-servico-auxiliar.md) |
| [19](skills/19-quadros-bt.zip) | [Quadros elétricos de baixa tensão](docs/19-quadros-bt.md) |
| [20](skills/20-sistema-auxiliar-cc.zip) | [Sistema auxiliar em corrente contínua](docs/20-sistema-auxiliar-cc.md) |
| [21](skills/21-sala-controle-paineis.zip) | [Sala de controle e painéis](docs/21-sala-controle-paineis.md) |
| [22](skills/22-protecao-supervisao.zip) | [Proteção e supervisão](docs/22-protecao-supervisao.md) |
| [23](skills/23-medicao-faturamento.zip) | [Medição e faturamento](docs/23-medicao-faturamento.md) |
| [24](skills/24-gerador-diesel.zip) | [Gerador diesel de emergência](docs/24-gerador-diesel.md) |
| [25](skills/25-cftv.zip) | [CFTV](docs/25-cftv.md) |
| [26](skills/26-combate-incendio.zip) | [Sistema de combate a incêndio](docs/26-combate-incendio.md) |
| [27](skills/27-patio-subestacao.zip) | [Estruturas do pátio da subestação](docs/27-patio-subestacao.md) |
| [28](skills/28-edificacoes-civis.zip) | [Edificações civis](docs/28-edificacoes-civis.md) |
| [29](skills/29-oleo-isolante.zip) | [Óleo isolante](docs/29-oleo-isolante.md) |
| [30](skills/30-areas-externas.zip) | [Áreas externas](docs/30-areas-externas.md) |
| [31](skills/31-plano-mestre.zip) | [Plano mestre da instalação](docs/31-plano-mestre.md) |

## Privacidade

Todo o conteúdo é genérico e fictício. Nenhum documento, nome ou dado de cliente está incluído.

## Sobre a Movimento.ai

Consultoria de estratégia e implementação de IA. [Agende uma conversa](https://calendly.com/eniomoraes/30min).

## Licença

[MIT](LICENSE) © 2026 Movimento.ai
