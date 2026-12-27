"""Page 4: two paper tests of the design. No real child or real case is involved.

Test A: if some parts of the system fail, can help still arrive?
Test B: which safety rule can an offender walk around?
"""
from itertools import combinations, product

PARTS = ["Commission", "School", "App", "Helpline", "Court", "Panel", "Advocate",
         "Witness", "Judge 1", "Judge 2", "Team 1", "Team 2", "Team 3", "Team 4"]


def help_arrives(broken):
    """Hardest case: the alert is in, but the child could not say where they are."""
    ok = lambda *names: [n for n in names if n not in broken]
    judge = bool(ok("Panel", "Court", "Witness") and ok("Judge 1", "Judge 2"))
    keys = len(ok("Advocate", "Court", "Helpline", "Commission", "Witness")) + judge
    heard = bool(ok("Advocate", "Helpline", "Commission")) or judge
    return heard and keys >= 3 and bool(ok("Team 1", "Team 2", "Team 3", "Team 4"))


def failures():
    out = {}
    for size in (1, 2, 3, 4):
        groups = list(combinations(PARTS, size))
        out[size] = {"groups": len(groups), "help_stops": sum(not help_arrives(set(g)) for g in groups)}
    return {"by_size": out, "tested_1_to_3": sum(out[k]["groups"] for k in (1, 2, 3)),
            "stops_1_to_3": sum(out[k]["help_stops"] for k in (1, 2, 3))}


PERSON = ["stranger", "known adult", "friend", "relative", "person posing as a helper"]
LURE = ["none", "gift", "cartoon character", "love or praise", "game"]
PRESSURE = ["none", "keep it secret", "threat to the child", "threat to a brother, sister or pet", "it is your fault"]
REQUEST = ["friendly talk only", "photo", "meet alone", "touch", "address or password", "move to another app"]
PLACE = ["in person", "inside the app", "on another app"]


def rules():
    """How many of the invented approaches does each rule miss?"""
    tries = list(product(PERSON, LURE, PRESSURE, REQUEST, PLACE))
    avoid = lambda t: t[0] == "stranger"
    judge = lambda t: t[3] != "friendly talk only"
    judge_and_silence = lambda t: judge(t) or t[2] != "none"
    missed = lambda rule: sum(not rule(t) for t in tries)
    return {"approaches": len(tries), "avoid_strangers_missed": missed(avoid),
            "judge_the_request_missed": missed(judge), "judge_request_and_silence_missed": missed(judge_and_silence)}
