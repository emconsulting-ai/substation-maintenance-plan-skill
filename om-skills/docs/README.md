# Documentação das skills de O&M

[Voltar para om-skills](../README.md)

São 30 skills por equipamento e 1 de plano mestre. Cada página explica o equipamento, as entradas, os documentos gerados, as atividades incluídas e como adaptar.

## Fluxo comum

1. Você informa a instalação e o número do documento.
2. O script lê o catálogo em JSON.
3. Os arquivos .docx são gerados.
4. A engenharia revisa antes do uso em campo.

## Como instalar

- **No Claude ou em outro agente com Agent Skills:** envie o `.zip` da skill na área de skills. A execução precisa de Python com `python-docx`.
- **Sem agente:** descompacte o `.zip` e rode o script, como descrito em cada página.

## Subestação

| Skill | O equipamento |
|---|---|
| [01 · Transformador elevador a óleo](01-transformador-elevador.md) | Eleva a tensão da geração para o nível de conexão com a rede. |
| [02 · Transformador de aterramento](02-transformador-aterramento.md) | Cria uma referência de terra em redes que não têm neutro acessível. |
| [03 · Linhas de transmissão](03-linhas-transmissao.md) | Cabos, estruturas e isoladores que levam a energia até o ponto de conexão. |
| [04 · Barramentos e cabos de alta tensão](04-barramentos-cabos-at.md) | Condutores que interligam os equipamentos de alta tensão no pátio. |
| [05 · Disjuntores de alta tensão](05-disjuntores.md) | Interrompem correntes de carga e de falta sob comando ou atuação da proteção. |
| [06 · Chaves seccionadoras](06-chaves-seccionadoras.md) | Isolam visivelmente trechos do circuito para manobra e manutenção. |
| [07 · Transformador de corrente](07-transformador-corrente.md) | Reduz correntes elevadas para valores usados por medição e proteção. |
| [08 · Transformador de potencial](08-transformador-potencial.md) | Reduz tensões elevadas para valores usados por medição e proteção. |
| [09 · Para-raios](09-para-raios.md) | Limitam sobretensões de descargas atmosféricas e manobras. |
| [29 · Óleo isolante](29-oleo-isolante.md) | Fluido que isola e refrigera transformadores. |

## Subestação e usina

| Skill | O equipamento |
|---|---|
| [10 · SPDA e aterramento](10-spda-aterramento.md) | Captores, descidas e malha que conduzem descargas e correntes de falta para a terra. |
| [12 · Cubículos de média tensão](12-cubiculos-mt.md) | Painéis blindados com os dispositivos de manobra e proteção de média tensão. |

## Usina solar

| Skill | O equipamento |
|---|---|
| [11 · Rede e cabos de média tensão](11-rede-cabos-mt.md) | Cabos e terminações que coletam a energia das unidades de conversão. |
| [13 · Módulos fotovoltaicos](13-modulos-fotovoltaicos.md) | Convertem a luz solar em energia elétrica em corrente contínua. |
| [14 · Rastreadores solares](14-rastreadores-solares.md) | Estruturas motorizadas que giram os módulos acompanhando o sol. |
| [15 · Inversores](15-inversores.md) | Convertem a corrente contínua dos módulos em corrente alternada. |
| [16 · Skids e sistemas de conversão de potência](16-skids-pcs.md) | Conjuntos montados em base única com conversão, transformação e proteção. |
| [17 · Estação meteorológica](17-estacao-meteorologica.md) | Mede irradiância, temperatura e outras variáveis do local. |

## Sistemas auxiliares

| Skill | O equipamento |
|---|---|
| [18 · Transformador de serviço auxiliar](18-transformador-servico-auxiliar.md) | Alimenta as cargas internas da instalação. |
| [19 · Quadros elétricos de baixa tensão](19-quadros-bt.md) | Distribuem e protegem os circuitos de baixa tensão. |
| [20 · Sistema auxiliar em corrente contínua](20-sistema-auxiliar-cc.md) | Baterias e retificadores que alimentam proteção e comando. |
| [21 · Sala de controle e painéis](21-sala-controle-paineis.md) | Ambiente que abriga painéis, nobreaks e supervisão. |
| [24 · Gerador diesel de emergência](24-gerador-diesel.md) | Fonte de reserva para cargas essenciais na falta de rede. |

## Proteção e controle

| Skill | O equipamento |
|---|---|
| [22 · Proteção e supervisão](22-protecao-supervisao.md) | Relés e sistema supervisório que detectam falhas e permitem operar a instalação. |
| [23 · Medição e faturamento](23-medicao-faturamento.md) | Medidores e instrumentos que contabilizam a energia entregue. |

## Segurança e infraestrutura

| Skill | O equipamento |
|---|---|
| [25 · CFTV](25-cftv.md) | Câmeras, gravação e rede de vigilância. |
| [26 · Sistema de combate a incêndio](26-combate-incendio.md) | Extintores, detecção, alarme e iluminação de emergência. |
| [27 · Estruturas do pátio da subestação](27-patio-subestacao.md) | Estruturas, brita, drenagem, cercas e canaletas do pátio. |
| [28 · Edificações civis](28-edificacoes-civis.md) | Prédios e instalações civis do empreendimento. |
| [30 · Áreas externas](30-areas-externas.md) | Vegetação, vias de acesso e drenagem ao redor da instalação. |

## Consolidação

| Skill | O que faz |
|---|---|
| [31 · Plano mestre](31-plano-mestre.md) | Reúne em um documento os equipamentos da instalação |

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
