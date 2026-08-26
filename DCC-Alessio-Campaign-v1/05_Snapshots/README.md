# Snapshots

Gli snapshot archiviano lo stato mutabile dopo una Play Session.

Creazione:
```bash
python 04_Chaos_Engine/snapshot.py 001 --floor 1
```

Rollback:
```bash
python 04_Chaos_Engine/rollback.py 001
```

Il rollback crea prima una copia `_pre_rollback/`.
