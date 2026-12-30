"""Confere calendario.json (formato 1). Uso: python3 scripts/validar_calendario.py"""
import datetime, json, pathlib, sys

d = json.loads((pathlib.Path(__file__).resolve().parent.parent / "calendario.json").read_text(encoding="utf-8"))
erros = []
if d.get("formato") != 1: erros.append("formato deve ser 1")
if not d.get("eventos"): erros.append("sem eventos")
for e in d.get("eventos", []):
    try:
        ini = datetime.date.fromisoformat(e["inicio"]); fim = datetime.date.fromisoformat(e.get("fim", e["inicio"]))
        if fim < ini: erros.append(f"{e['nome']}: fim antes do início")
    except (KeyError, ValueError): erros.append(f"evento inválido: {e}")
    if e.get("tipo") not in ("SEMESTRE", "PRAZO", "PROVAS", "FERIADO", "RECESSO"): erros.append(f"{e.get('nome')}: tipo inválido")
    if not e.get("fonte"): erros.append(f"{e.get('nome')}: falta a fonte (documento oficial da UFES)")
for s in d.get("semestres", []):
    try:
        if datetime.date.fromisoformat(s["fim"]) < datetime.date.fromisoformat(s["inicio"]): erros.append(f"semestre {s['nome']}: fim antes do início")
    except (KeyError, ValueError): erros.append(f"semestre inválido: {s}")
print("\n".join(erros) or "Calendário ok.")
sys.exit(1 if erros else 0)
