"""Hook PreToolUse dell'agente diario-notion: protegge Notion da modifiche fuori posto.

Regole:
- notion-update-page è permesso solo sulla pagina del diario e mai con
  "replace_content" (riscriverebbe tutta la pagina): solo modifiche mirate.
- Qualsiasi altro strumento Notion che scrive, sposta o cancella è bloccato.
- Gli strumenti di sola lettura (fetch, search, ...) passano.
Exit 2 = chiamata bloccata; il messaggio su stderr torna all'agente.
"""
import json
import sys

DIARIO_ID = "42c35045eb87817bb4d0c6f7b4921149"
LETTURA = ("notion-fetch", "notion-search", "notion-get-", "notion-list-", "notion-query-", "notion-page-view")


def blocca(motivo: str) -> int:
    print(f"Bloccato dal guard del diario: {motivo}", file=sys.stderr)
    return 2


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    tool = event.get("tool_name", "")
    if not tool.startswith("mcp__"):
        return 0
    # Il matcher dell'agente fa arrivare qui solo strumenti Notion (qualunque prefisso):
    # tutto ciò che non è lettura o update-page sul diario viene bloccato.
    azione = tool.rsplit("__", 1)[-1]
    if azione.startswith(LETTURA):
        return 0
    if azione == "notion-update-page":
        args = event.get("tool_input") or {}
        page = str(args.get("page_id", "")).replace("-", "")
        if DIARIO_ID not in page:
            return blocca("puoi modificare solo la pagina 'Progetto RAG — Diario'.")
        if args.get("command") == "replace_content" or args.get("allow_deleting_content"):
            return blocca("niente riscritture complete: usa insert_content o update_content.")
        return 0
    return blocca(f"lo strumento {azione} non è permesso a questo agente.")


if __name__ == "__main__":
    sys.exit(main())
