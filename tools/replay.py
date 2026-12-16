"""Author-side reference for structured moves. Never invoked by the chat skill."""
from dataclasses import dataclass, field
from copy import deepcopy
from itertools import product

TAGS = tuple(f"{rack}-{number}" for rack, number in product("LR", range(101, 107)))
PRIORITY = frozenset(("L-101", "L-102", "R-101", "R-102"))
COST = {"map": 180000, "train": 120000, "both": 300000, "desk": 300000}
HOURS = {"test": 8, "replay": 5, "register": 4, "both": 8, "discovery": 4}


def resolve(case, move, *, batch=(), north=None):
    """Return only the immediate consequence. Approval and evaluation are separate."""
    decision = case['decision']
    key = case['id'].split('-')[0]
    if batch and (key != 'dispatch' or move != 'book'):
        raise ValueError('unexpected batch')
    if north is not None and (key != 'reuse' or move == 'default'):
        raise ValueError('unexpected allocation')
    if move == 'default':
        return dict(effect=decision['default'])
    if move not in decision['options']:
        raise ValueError('outside mandate or unknown action')
    result = dict(effect=decision['effects'][decision['options'].index(move)])
    facts = case['model']['facts']
    if key == 'dispatch':
        if move == 'book' and not (0 < len(batch) <= facts['capacity'] and
                                   len(batch) == len(set(batch)) and set(batch) <= set(TAGS)):
            raise ValueError('batch')
        result.update(effect="Batch witnessed" if batch else "Bench returned", checked=list(batch), eligible=facts['green'] + len(batch))
    elif key == 'reuse':
        if type(north) is not int or min(north, facts['visits'] - north) < facts['floor']:
            raise ValueError('coverage')
        direction = 'equal' if north == 5 else 'north' if north > 5 else 'south'
        if direction != move:
            raise ValueError('allocation mismatch')
        result.update(north=north, south=facts['visits'] - north)
    elif key == 'mandate':
        spent = COST[move]
        if spent > facts['budget']:
            raise ValueError('overspend')
        result.update(spent=spent, lapsed=facts['budget'] - spent)
    elif key == 'migration':
        if HOURS[move] > facts['hours']:
            raise ValueError('shift overrun')
        result.update(hours=HOURS[move], tested=move == 'test')
    return result


@dataclass
class Session:
    case: dict
    events: list = field(default_factory=list, init=False)
    phase: str = field(default='discovery', init=False)
    locked: bool = field(default=False, init=False)

    def __post_init__(self):
        self.case = deepcopy(self.case)
        self.release(self.case['brief']['initial'])

    def release(self, source):
        if self.phase != 'discovery' or source not in self.case['records']:
            raise ValueError('unavailable')
        record = self.case['records'][source]
        self.events.append(dict(kind='record', source=source,
                                **{k: record[k] for k in ('date','issuer','status','text')}))

    def testimony(self, person, source):
        if self.phase != 'discovery' or source not in self.case['people'][person]['knows']:
            raise ValueError('knowledge boundary')
        # A citation to a modeled source is not a document release.
        self.events.append(dict(kind='testimony', speaker=person,
                                text=self.case['records'][source]['text']))

    def commit(self, move, **params):
        if self.locked or self.phase != 'discovery':
            raise ValueError('commitment locked')
        result = resolve(self.case, move, **params)
        self.events.append(dict(kind='decision', choice=move, **result))
        self.locked = True

    def submit(self, text):
        if self.phase != 'discovery' or not text.strip():
            raise ValueError('submission')
        if not self.locked:
            self.commit('default')
        self.events.append(dict(kind='submission', text=text))
        self.phase = 'defense1'

    def reply(self, text):
        if self.phase not in ('defense1', 'defense2') or not text.strip():
            raise ValueError('reply')
        self.events.append(dict(kind=self.phase, text=text))
        self.phase = 'defense2' if self.phase == 'defense1' else 'review'

    def checkpoint(self):
        return deepcopy(dict(id=self.case['id'], version=self.case['version'],
                             phase=self.phase, events=self.events))

    def total(self, rows):
        """rows are (mark, zero-based player event index). No semantic grading."""
        if self.phase != 'review' or len(rows) != 4:
            raise ValueError('incomplete')
        for mark, index in rows:
            if type(mark) is not int or mark not in range(3):
                raise ValueError('mark')
            if type(index) is not int or not 0 <= index < len(self.events) or self.events[index]['kind'] not in (
                    'submission', 'defense1', 'defense2'):
                raise ValueError('missing player support')
        total = sum(mark for mark, _ in rows)
        if total != 8 - sum(2-mark for mark, _ in rows):
            raise ArithmeticError
        return total
