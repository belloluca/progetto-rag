"""Hook PreToolUse per gli agenti che NON devono toccare il codice dell'utente.

Uso: python solo_percorsi.py <prefisso1> [<prefisso2> ...]
I prefissi sono percorsi relativi alla radice del progetto (es. .claude/agent-memory/tutor).
Write/Edit fuori da quei percorsi vengono bloccati (exit 2, motivo su stderr).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    consentiti = [(ROOT / p).resolve() for p in sys.argv[1:]]
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    if event.get("tool_name") not in ("Write", "Edit", "NotebookEdit"):
        return 0
    tool_input = event.get("tool_input") or {}
    file_path = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not file_path:
        return 0
    target = Path(file_path).resolve()
    for base in consentiti:
        if target == base or base in target.parents:
            return 0
    elenco = ", ".join(sys.argv[1:]) or "(nessuno)"
    print(
        f"Bloccato: questo agente può scrivere solo in {elenco}. "
        "Il codice del progetto lo scrive l'utente: proponi la modifica a parole.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
