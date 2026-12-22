"""Synthetic tree-inventory ledger replay. No ROS, flight data or hardware."""
import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

@dataclass(frozen=True)
class Event:
    tree: str
    revision: int
    acquired: int
    published: int
    diameter: Optional[int]  # None = explicit withdrawal

def E(rev, acquired, published, diameter, tree="A"):
    return Event(tree, rev, acquired, published, diameter)

# The target value is a synthetic same-section diameter, not shown to replay.
# Expected snapshots are declared independently of either implementation.
CASES = [
    ("ordered_update", [E(1,1,2,320),E(2,3,4,302)], {"A":302}, {"A":300}),
    ("late_stale_release", [E(2,3,5,None),E(1,1,7,304)], {}, {"A":300}),
    ("late_stale_withdrawal", [E(2,3,4,298),E(1,1,6,None)], {"A":298}, {"A":300}),
    ("late_result_after_cutoff", [E(1,2,11,303)], {}, {"A":300}),
    ("newer_wrong_diameter", [E(1,1,2,300),E(2,3,4,340)], {"A":340}, {"A":300}),
    ("duplicate_delivery", [E(1,1,2,304),E(1,1,3,304)], {"A":304}, {"A":300}),
    ("stale_replace", [E(2,2,4,305),E(1,1,7,341)], {"A":305}, {"A":300}),
    ("withdraw_ordered", [E(1,1,2,303),E(2,3,5,None)], {}, {"A":300}),
    ("two_tree_reorder", [E(2,2,5,299),E(1,1,6,324),E(1,2,6,420,"B")],
     {"A":299,"B":420}, {"A":300,"B":420}),
    ("cutoff_inclusive", [E(1,2,10,310),E(2,5,11,None)], {"A":310}, {"A":300}),
    ("empty_stream", [], {}, {"A":300}),
    ("stale_release_same_time", [E(2,2,5,None),E(1,1,5,299)], {}, {"A":300}),
]
CUTOFF = 10
TOLERANCE = 10

def snapshot(events, cutoff, revision_aware=False):
    """Input order is delivery order for ties; acquired time has no cutoff role."""
    state = {}
    seen = {}
    for event in sorted(events, key=lambda e:e.published): # stable tie order
        if event.published > cutoff:
            continue
        if event.acquired > event.published:
            raise ValueError("Acquisition cannot occur after publication")
        if revision_aware:
            key = (event.tree, event.revision)
            payload = (event.acquired, event.diameter)
            if key in seen and seen[key] != payload:
                raise ValueError("Conflicting payload for same revision")
            seen[key] = payload
        prior = state.get(event.tree)
        if revision_aware and prior:
            if event.revision < prior.revision:
                continue
            if event.revision == prior.revision:
                continue
        state[event.tree] = event
    return {tree:e.diameter for tree,e in state.items() if e.diameter is not None}

def accuracy(snapshot, reference):
    return sum(abs(d-reference[t])<=TOLERANCE for t,d in snapshot.items() if t in reference)

def encode(s):
    return ";".join(f"{k}:{v}" for k,v in sorted(s.items())) or "-"

def run(out=Path("results")):
    out.mkdir(exist_ok=True)
    results=[]
    with (out/"events.csv").open("w",newline="") as f:
        w=csv.writer(f);w.writerow(["case","delivery_index","tree","revision","acquired_s","published_s","diameter_mm","state"])
        for name, events, _, _ in CASES:
            for i,e in enumerate(events):
                w.writerow([name,i,e.tree,e.revision,e.acquired,e.published,e.diameter,"withdrawn" if e.diameter is None else "released"])
    for name, events, expected, reference in CASES:
        b=snapshot(events,CUTOFF)
        r=snapshot(events,CUTOFF,True)
        results.append(dict(case=name, cutoff_s=CUTOFF, reference_mm=encode(reference),
          expected_snapshot=encode(expected), baseline_snapshot=encode(b), revised_snapshot=encode(r),
          baseline_matches=int(b==expected), revised_matches=int(r==expected),
          expected_correct=accuracy(expected,reference), baseline_correct=accuracy(b,reference),
          revised_correct=accuracy(r,reference)))
    with (out/"all_samples.csv").open("w",newline="") as f:
        w=csv.DictWriter(f, fieldnames=results[0]);w.writeheader();w.writerows(results)
    summary={key:sum(row[key] for row in results) for key in ["baseline_matches","revised_matches","expected_correct","baseline_correct","revised_correct"]}
    print(f"{len(results)} scenarios | {summary}")
    return results, summary

if __name__=="__main__":
    run()
