"""Gera fichas, plano por equipamento e plano mestre em .docx a partir de JSON.
Uso: python scripts/gerar.py --tipo todos --instalacao "Usina Exemplo" --numero DOC-001
Requer: pip install python-docx
"""
import argparse, json, pathlib
from docx import Document

BASE = pathlib.Path(__file__).resolve().parent.parent
COLS = ["Item", "Atividade", "Conforme", "Não conforme", "Observações", "Periodicidade"]


def cabecalho(doc, titulo, eq, a):
    doc.add_heading(titulo, 1)
    doc.add_paragraph(f"Nº: {a.numero} | Revisão: 00 | Data: ____/____/______")
    doc.add_paragraph(f"Instalação: {a.instalacao} | Equipamento: {eq['nome']} | TAG: ________")
    doc.add_paragraph("Segurança: cumpra NR-10, NR-35 e a análise de risco da instalação.")
    doc.add_paragraph(eq["aviso"])


def tabela(doc, itens, periodicidade):
    t = doc.add_table(rows=1, cols=len(COLS))
    t.style = "Light Grid Accent 1"
    for c, nome in zip(t.rows[0].cells, COLS):
        c.text = nome
    for i, texto in enumerate(itens, 1):
        linha = t.add_row().cells
        linha[0].text, linha[1].text, linha[5].text = str(i), texto, periodicidade
    return len(t.rows) - 1


def salvar(doc, destino, nome):
    destino.mkdir(parents=True, exist_ok=True)
    doc.save(destino / nome)
    print("gerado:", destino / nome)


def ficha(eq, chave, a):
    f = eq["fichas"][chave]
    doc = Document()
    cabecalho(doc, f"{f['titulo']} - {eq['nome']}", eq, a)
    n = tabela(doc, f["itens"], f["periodicidade"])
    assert n == len(f["itens"]), "contagem de itens divergente"
    doc.add_paragraph("Instrumentos utilizados: ______________________")
    doc.add_paragraph("Observações gerais: __________________________")
    doc.add_paragraph("Técnico: ______________   Supervisor: ______________")
    salvar(doc, pathlib.Path(a.saida), f"{eq['slug']}-{chave}.docx")


def secoes(doc, eq):
    for f in eq["fichas"].values():
        doc.add_heading(f"{f['titulo']} ({f['periodicidade']})", 2)
        tabela(doc, f["itens"], f["periodicidade"])


def plano(eq, a):
    doc = Document()
    cabecalho(doc, f"Plano de inspeção e manutenção - {eq['nome']}", eq, a)
    for campo in ("Características técnicas", "Componentes", "Equipe e horas", "EPIs e EPCs"):
        doc.add_paragraph(f"{campo}: PREENCHER")
    secoes(doc, eq)
    salvar(doc, pathlib.Path(a.saida), f"{eq['slug']}-plano.docx")


def mestre(equipamentos, a):
    doc = Document()
    doc.add_heading(f"Plano mestre de manutenção - {a.instalacao}", 0)
    doc.add_paragraph(f"Nº: {a.numero} | Equipamentos incluídos: {len(equipamentos)}")
    for eq in equipamentos:
        doc.add_heading(eq["nome"], 1)
        doc.add_paragraph(eq["aviso"])
        secoes(doc, eq)
    salvar(doc, pathlib.Path(a.saida), "plano-mestre.docx")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--tipo", default="todos", choices=["inspecao", "preventiva", "preditiva", "plano", "mestre", "todos"])
    p.add_argument("--instalacao", default="Usina Exemplo")
    p.add_argument("--numero", default="PREENCHER")
    p.add_argument("--ativos", nargs="*", help="slugs para o plano mestre (padrão: todos)")
    p.add_argument("--saida", default="saida")
    a = p.parse_args()
    arquivos = sorted((BASE / "catalogo").glob("*.json")) or [BASE / "equipamento.json"]
    eqs = [json.loads(f.read_text(encoding="utf-8")) for f in arquivos]
    if a.tipo == "mestre":
        sel = [e for e in eqs if not a.ativos or e["slug"] in a.ativos]
        if not sel:
            raise SystemExit("nenhum equipamento corresponde a --ativos")
        return mestre(sel, a)
    if len(eqs) > 1:
        eqs = [e for e in eqs if a.ativos and e["slug"] in a.ativos]
        if not eqs:
            raise SystemExit("informe --ativos <slug> ou use --tipo mestre")
    for eq in eqs:
        for chave in eq["fichas"]:
            if a.tipo in (chave, "todos"):
                ficha(eq, chave, a)
        if a.tipo in ("plano", "todos"):
            plano(eq, a)


if __name__ == "__main__":
    main()
