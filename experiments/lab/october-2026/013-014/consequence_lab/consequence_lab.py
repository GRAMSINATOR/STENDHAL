"""STENDHAL P0.2: consequence ledger for surprising literary transformations.

Runnable, stdlib-only experimental tool, not a reader simulation or a generative LLM.
Interpretive possibilities and contexts are expressly human-authored fixtures.
The program checks text witnesses, compares variants, and preserves alternative
interpretations rather than automatically penalising absurdity or tone changes.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from difflib import SequenceMatcher
import json
import re

@dataclass(frozen=True)
class Interpretation:
    witness: str
    possible_effect: str
    precondition: str
    counterreading: str
    epistemic_status: str = 'researcher_hypothesis_not_reader_measured'

@dataclass(frozen=True)
class Context:
    id: str
    prior_regime: str
    active_intention: str
    physical_contract: str
    reader_preparation: tuple[str, ...]
    interpretations: tuple[Interpretation, ...]

RAW_SOURCE = 'Her hands raced over the keys. The piano trembled beneath them.'
# P0's mechanical predicate reassignment is retained, not deleted as an error.
RAW_MUTATION = 'Her hands trembled beneath them. The piano raced over the keys.'
REPAIRED_MUTATION = 'Her hands trembled over the keys. The piano raced beneath them.'

CONTEXTS = (
    Context('literal_documentary',
        'An instrument physically rests in front of a performing pianist; conventional reporting',
        'Describe where each physical thing actually moved, without inventing events',
        'Piano did not move across the keys',
        ('reader expects material geometry and accurate attribution',),
        (Interpretation('piano raced over the keys',
            'Seemingly asserts impossible instrument motion for the stated physical scene',
            'Only when taken literally as a physical description',
            'May be figurative even in a factual account, but then its warrant differs'),)),
    Context('absurdist_comedy',
        'Earlier furniture acts, objects pursue each other, narration stays dry',
        'Use unlikely action assignments to produce a comically coherent impossible world',
        'Objects are permitted to behave impossibly',
        ('physical impossibility is an established possibility in this world',
         'deadpan voice is already established'),
        (Interpretation('piano raced over the keys',
            'Piano appears to become an autonomous virtuoso or an absurdly mobile performer',
            'Comedy of inverted actor/instrument and an available deadpan register',
            'Without enough prior context it may merely read as a mistake'),)),
    Context('psychological_uncanny',
        'A pianist is under severe stress; bodily perception has begun to distort',
        'Make the instrument seem to seize control without explanatory clinical labels',
        'Physical movements may be filtered through altered subjective perception',
        ('earlier emotional stakes are legible', 'viewpoint access is sufficiently established'),
        (Interpretation('piano raced over the keys',
            'Apparent loss of agency: the performer experiences the instrument as moving on its own',
            'Reader recognises stress or an unstable perception as a relevant frame',
            'Could be too far removed from sensory footholds, becoming slapstick'),)),
    Context('cold_tragic_rupture',
        'Previously grave precision; minimal or no absurdism has appeared',
        'Attempt a sudden absurd intrusion whose consequences cannot be immediately settled',
        'A normal-world physical scene, but a break in expression may be intentional',
        ('possibility of dramatic violation, not a proven payoff',),
        (Interpretation('piano raced over the keys',
            'Violent tonal fracture may expose a new psychological or metaphysical layer',
            'Only if surrounding narrative gives that fracture a productive relationship',
            'May simply puncture tension and dissolve reader trust'),)),
)

def altered_tokens(before: str, after: str) -> list[dict]:
    a, b = re.findall(r"\S+", before), re.findall(r"\S+", after)
    return [{'operation': op, 'before': a[i:j], 'after': b[k:l]}
            for op,i,j,k,l in SequenceMatcher(None,a,b).get_opcodes() if op != 'equal']

def inspect(candidate: str, context: Context, source: str = RAW_SOURCE) -> dict:
    warnings = []
    possibilities = []
    for hyp in context.interpretations:
        if hyp.witness.casefold() not in candidate.casefold():
            warnings.append('interpretation has missing text witness: '+hyp.witness)
        else:
            possibilities.append(asdict(hyp))
    return {'context': context.id, 'regime': context.prior_regime,
            'generative_intention': context.active_intention,
            'physical_contract': context.physical_contract,
            'preparation': list(context.reader_preparation),
            'version_diff': altered_tokens(source,candidate),
            'candidate': candidate, 'possible_effects': possibilities,
            'evidence_warnings': warnings,
            'next_acts': ['PRESERVE_ALTERNATIVE','TRY_WITH_MORE_CONTEXT',
                          'TEST_READER_RESPONSE','CHECK_IMPLIED_PHYSICAL_EVENTS',
                          'TRY_NO_INTERVENTION'],
            'verdict': 'undetermined; real consequences require situated judgment',
            'limitations': 'Possible effects are explicitly authored hypotheses, not independently detected or reader-confirmed.'}

def run() -> dict:
    return {'study':'P0.2: same surprising string under conflicting regimes',
            'before':RAW_SOURCE, 'raw_primitive_output':RAW_MUTATION,
            'spatially_repaired_alternative':REPAIRED_MUTATION,
            'cases':[inspect(RAW_MUTATION,c) for c in CONTEXTS]}

if __name__ == '__main__':
    print(json.dumps(run(),ensure_ascii=False,indent=2))
