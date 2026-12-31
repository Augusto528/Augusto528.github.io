"""Confere os arquivos de cursos/ (formato 1). Uso: python3 scripts/validar_cursos.py"""
import json, pathlib, sys

raiz = pathlib.Path(__file__).resolve().parent.parent / "cursos"
erros = []
indice = json.loads((raiz / "index.json").read_text(encoding="utf-8"))
for c in indice["cursos"]:
    for p in c["ppcs"]:
        arq = raiz / p["arquivo"]
        if not arq.exists():
            erros.append(f"{p['arquivo']}: está no index.json mas não existe"); continue
        d = json.loads(arq.read_text(encoding="utf-8"))
        nome = p["arquivo"]
        for campo in ("id", "curso", "ppc", "horas", "disciplinas"):
            if campo not in d: erros.append(f"{nome}: falta o campo {campo}")
        if d.get("id") != nome.removesuffix(".json"): erros.append(f"{nome}: id deve ser {nome.removesuffix('.json')}")
        disc = d.get("disciplinas", [])
        nomes = [x["nome"] for x in disc]
        for n in {n for n in nomes if nomes.count(n) > 1}: erros.append(f"{nome}: disciplina repetida: {n}")
        cods = [x.get("codigo") for x in disc if x.get("codigo")]
        for k in {k for k in cods if cods.count(k) > 1}: erros.append(f"{nome}: código repetido: {k}")
        for x in disc:
            if not isinstance(x.get("ch"), int) or x["ch"] <= 0: erros.append(f"{nome}: {x['nome']}: ch inválida")
            for r in x.get("pre", []) + x.get("co", []):
                if r not in nomes: erros.append(f"{nome}: {x['nome']}: requisito '{r}' não é o nome de nenhuma disciplina")
            for s in x.get("linhas", []):
                if s not in d.get("linhas", {}): erros.append(f"{nome}: {x['nome']}: linha '{s}' não está em linhas")
        for x in disc:
            if x.get("origem") not in (None, "adicionada", "editada"): erros.append(f"{nome}: {x['nome']}: origem inválida")
            if x.get("origem") == "editada" and not isinstance(x.get("original"), dict): erros.append(f"{nome}: {x['nome']}: editada sem original")
        for t in d.get("complementares", []):
            if t.get("eixo") not in ("ENSINO", "PESQUISA", "EXTENSAO", "OUTROS"): erros.append(f"{nome}: eixo inválido em {t.get('codigo')}")
print("\n".join(erros) or "Cursos ok.")
sys.exit(1 if erros else 0)
