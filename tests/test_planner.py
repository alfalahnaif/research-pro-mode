import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.pro_pipeline import plan_subqueries, dedup_sources, extract_facts


def test_plan_subqueries():
    subs = plan_subqueries("Compare CRDT vs OT?")
    assert len(subs) >= 3
    assert "background" in subs[1]


def test_dedup_sources():
    srcs = [{"url": "a"}, {"url": "a"}, {"url": "b"}]
    out = dedup_sources(srcs)
    assert len(out) == 2


def test_extract_facts():
    txt = "Quantum computers use qubits. They can be entangled. Short."
    facts = extract_facts(txt)
    assert len(facts) >= 2
