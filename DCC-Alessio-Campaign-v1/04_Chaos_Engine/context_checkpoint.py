#!/usr/bin/env python3
"""Interactive narrator checkpoint helper."""
questions = [
    "Voci dei personaggi coerenti? [y/n] ",
    "Regole/meccanica coerenti? [y/n] ",
    "Posizione e world state chiari? [y/n] ",
    "Thread importanti sotto controllo? [y/n] ",
    "Inventario/HP/obblighi coerenti? [y/n] ",
]
fails=[]
for q in questions:
    ans=input(q).strip().lower()
    fails.append(ans not in ("y","yes","s","si","sì"))
n=sum(fails)
print("STABLE" if n==0 else "STRAINED" if n<=2 else "SAVE NOW")
