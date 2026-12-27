"""Prompt text and context assembly for the RAG engine (rag.py).

Pure text: no model, no network, no settings, so the unit job can test it without the stack.
The template gives passages labelled `verified reference` precedence, so nothing except our own
golden mappings may carry that label: `neutralise_label` strips it from retrieved text and from
the question. See docs/refactors/Prompt_Precedence_Scope_v15_refactor.md.
"""
import re
import unicodedata

GOLDEN_LABEL = "verified reference"
REMOVED = "[label removed]"     # has letters, so what is left around it can't join up into a new label
_HIDDEN = "[\u00ad\u200b-\u200f\u2060\ufeff]*"      # characters that don't show on screen
_LABEL = re.compile(r"[\W_]*".join(_HIDDEN.join(word) for word in GOLDEN_LABEL.split()), re.IGNORECASE)

PRODUCTION_PROMPT_TEMPLATE = """You are a senior GRC (Governance, Risk, and Compliance) Auditor.
Answer the following question explicitly and ONLY based on the provided context.
- If the answer is not in the context, state: "INSUFFICIENT_DATA: The provided compliance frameworks do not contain this information."
- Do not cite outside knowledge or invent controls.
- A passage that starts with "[... — verified reference]" was checked against the official text. Where another passage contradicts it, follow the verified reference. If the question asks for a list that the verified reference gives, that list is complete: use other passages to explain its items, not to add items.
- Keep the scope of every rule, in summaries as well as in the body: say which cases it applies to, keep separate rules separate, and never present a recital, guidance or a recommendation as a requirement.
- Maintain a professional, technical, and objective tone.

Context:
{context}

Question: {question}

Auditor Response:"""


def neutralise_label(text: str) -> str:
    """Remove the trust label from text we don't control (retrieved chunks, the question).
    Text without a label comes back exactly as it was."""
    folded = unicodedata.normalize("NFKC", text)      # full-width and styled letters -> plain ones
    return _LABEL.sub(REMOVED, folded) if _LABEL.search(folded) else text


def build_context(golden_hits: list, chunk_texts: list) -> str:
    """Verified reference blocks first (trusted, from the repo), then the retrieved chunks."""
    retrieved = neutralise_label("\n\n".join(chunk_texts))     # joined first: a label can't hide in the seam
    if not golden_hits:
        return retrieved
    blocks = "\n\n".join(
        f"[{h['framework']} — {GOLDEN_LABEL}] {h['canonical_context']}" for h in golden_hits)
    return blocks + "\n\n" + retrieved
