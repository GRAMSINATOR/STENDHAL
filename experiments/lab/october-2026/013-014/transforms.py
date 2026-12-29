"""Minimal *actual* string transformations; no claim of general linguistic intelligence.

Operations are intentionally primitive. Inputs are explicit anchored text spans or
predicate frames; application can generate awkward or false statements. This
exploratory generator makes possibilities, not automatically publishable prose.
"""
from __future__ import annotations
from dataclasses import dataclass

class TransformError(ValueError):
    pass


def replace_once(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise TransformError(f"exact replacement expects one witness, found {text.count(old)}: {old!r}")
    return text.replace(old, new, 1)


def remove_once(text: str, old: str) -> str:
    return replace_once(text, old, "")


def insert_after(text: str, anchor: str, addition: str) -> str:
    return replace_once(text, anchor, anchor + addition)


@dataclass(frozen=True)
class Actor:
    subject: str
    predicate: str


def invert_predicate_ownership(a: Actor, b: Actor) -> tuple[str, str]:
    """Execute the basic swap, without claiming it preserves real-world facts."""
    before = f"{a.subject} {a.predicate}. {b.subject} {b.predicate}."
    after = f"{a.subject} {b.predicate}. {b.subject} {a.predicate}."
    return before, after


def cold_piano_transfer(text: str) -> str:
    """A narrow, externally visible transformation of an authored source span.

    Does not claim to work on arbitrary piano prose or reproduce unconscious
    creative intentions. It's a first runnable demonstration of local transfer.
    """
    return replace_once(text,
        "Her heart beat faster as her hands raced across the cold keys.",
        "Her hands raced cold across the keys. The piano beating faster and faster beneath them.")


def demo_transforms() -> list[dict[str, str]]:
    frames = [
        ("piano", Actor("Her hands", "raced over the keys"), Actor("The piano", "trembled beneath them")),
        ("leaves", Actor("The wind", "was blowing"), Actor("The leaves", "were rustling")),
        ("engine", Actor("The engine", "coughed"), Actor("The old man", "wheezed")),
    ]
    rows = []
    for name, a, b in frames:
        before, after = invert_predicate_ownership(a, b)
        rows.append({"case": name, "before": before, "after": after,
                     "method": "literal predicate reassignment; no grammar, meaning or aesthetic guarantee"})
    source = ("The piano had come from an unheated loading bay. Clara could barely see the judges. "
              "Her heart beat faster as her hands raced across the cold keys. "
              "A pause was coming in the score, and she was afraid to stop.")
    rows.append({"case": "cold_piano_local_patch", "before": source,
                 "after": cold_piano_transfer(source),
                 "method": "one exact source-span patch; observable intervention, contextual effect unmeasured"})
    return rows

@dataclass(frozen=True)
class StructuredActor:
    subject: str
    core: str
    complement: str = ""
    auxiliary: str = ""

    def render(self, core: str | None = None) -> str:
        return " ".join(x for x in (self.subject, self.auxiliary, core or self.core, self.complement) if x).strip()


def swap_predicative_cores(a: StructuredActor, b: StructuredActor) -> tuple[str, str]:
    """Preserve each actor's grammatical auxiliary and spatial anchoring.

    This repair is hand-structured, NOT a general parser or proof of semantic fit.
    """
    before = f"{a.render()}. {b.render()}."
    after = f"{a.render(b.core)}. {b.render(a.core)}."
    return before, after


def demo_repaired() -> list[dict[str, str]]:
    frames = [
        ("piano", StructuredActor("Her hands", "raced", "over the keys"), StructuredActor("The piano", "trembled", "beneath them")),
        ("leaves", StructuredActor("The wind", "blowing", auxiliary="was"), StructuredActor("The leaves", "rustling", auxiliary="were")),
        ("engine", StructuredActor("The engine", "coughed"), StructuredActor("The old man", "wheezed")),
    ]
    return [{"case": name, "before": swap_predicative_cores(a,b)[0], "after": swap_predicative_cores(a,b)[1],
             "method": "swap core predicate only; retain actor-specific agreement/spatial complement"} for name,a,b in frames]
