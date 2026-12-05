"""Hook PostToolUse: esegue pytest quando Claude modifica un file .py in backend/.

Riceve su stdin il JSON dell'evento. Se i test falliscono, scrive l'output su
stderr ed esce con codice 2: Claude Code lo rimanda a Claude, che vede l'errore.
Se il venv non esiste ancora, non fa nulla.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BACKEND = ROOT / "backend"
VENV_PY = BACKEND / ".venv" / "Scripts" / "python.exe"


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    tool_input = event.get("tool_input") or {}
    file_path = tool_input.get("file_path") or (event.get("tool_response") or {}).get("filePath")
    if not file_path or not file_path.endswith(".py"):
        return 0
    try:
        Path(file_path).resolve().relative_to(BACKEND)
    except ValueError:
        return 0
    if not VENV_PY.exists():
        return 0

    result = subprocess.run(
        [str(VENV_PY), "-m", "pytest", "-q", "--no-header", "-p", "no:warnings"],
        cwd=BACKEND, capture_output=True, text=True, timeout=110,
    )
    if result.returncode in (0, 5):  # 5 = nessun test trovato
        return 0
    output = (result.stdout + result.stderr).strip()
    print(f"pytest fallito dopo la modifica di {file_path}:\n{output[-3000:]}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
