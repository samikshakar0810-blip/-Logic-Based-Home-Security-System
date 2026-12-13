"""Propositional-logic knowledge base and forward-chaining inference engine."""
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Rule:
    """A propositional implication: all premises -> conclusion."""
    premises: frozenset[str]
    conclusion: str
    explanation: str

    def __post_init__(self):
        if not self.premises:
            raise ValueError("A rule must have at least one premise")
        if not self.conclusion:
            raise ValueError("A rule must have a conclusion")


class KnowledgeBase:
    def __init__(self, symbols: Iterable[str], rules: Iterable[Rule]):
        self.symbols = set(symbols)
        self.rules = list(rules)
        if len(self.symbols) < 10:
            raise ValueError("The knowledge base must contain at least 10 symbols")
        for rule in self.rules:
            unknown = (set(rule.premises) | {rule.conclusion}) - self.symbols
            if unknown:
                raise ValueError(f"Rule contains undeclared symbols: {sorted(unknown)}")
        if len(self.rules) < 8:
            raise ValueError("The knowledge base must contain at least 8 rules")


class ForwardChainingEngine:
    """Repeatedly fires every rule whose premises are all known facts."""
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base

    def infer(self, initial_facts: Iterable[str]):
        facts = set(initial_facts)
        unknown = facts - self.kb.symbols
        if unknown:
            raise ValueError(f"Unknown initial facts: {sorted(unknown)}")

        sequence = list(sorted(facts))
        fired_rules = []
        changed = True
        while changed:
            changed = False
            for index, rule in enumerate(self.kb.rules, start=1):
                if rule.premises.issubset(facts) and rule.conclusion not in facts:
                    facts.add(rule.conclusion)
                    sequence.append(rule.conclusion)
                    fired_rules.append((index, rule.explanation, rule.conclusion))
                    changed = True
        return facts, sequence, fired_rules


def build_default_knowledge_base():
    symbols = {
        "motion_detected", "door_open", "window_open", "smoke_detected",
        "night_time", "owner_home", "owner_away", "authorized_entry",
        "suspicious_activity", "intrusion_detected", "fire_detected",
        "security_alert", "alarm_triggered", "notify_owner",
        "false_positive", "day_time", "system_armed",
    }
    rules = [
        Rule(frozenset({"motion_detected", "night_time", "owner_away"}), "suspicious_activity",
             "Motion at night while the owner is away is suspicious."),
        Rule(frozenset({"door_open", "owner_away", "system_armed"}), "intrusion_detected",
             "An open door while the armed system is unattended indicates intrusion."),
        Rule(frozenset({"window_open", "owner_away", "system_armed"}), "intrusion_detected",
             "An open window while the armed system is unattended indicates intrusion."),
        Rule(frozenset({"suspicious_activity", "system_armed"}), "intrusion_detected",
             "Suspicious activity while armed is treated as an intrusion."),
        Rule(frozenset({"smoke_detected"}), "fire_detected",
             "Smoke detection indicates a possible fire."),
        Rule(frozenset({"intrusion_detected"}), "security_alert",
             "An intrusion produces a security alert."),
        Rule(frozenset({"fire_detected"}), "security_alert",
             "A fire produces an emergency security alert."),
        Rule(frozenset({"security_alert"}), "notify_owner",
             "Any security alert sends a notification to the owner."),
        Rule(frozenset({"intrusion_detected", "system_armed"}), "alarm_triggered",
             "A confirmed intrusion while armed triggers the alarm."),
        Rule(frozenset({"fire_detected"}), "alarm_triggered",
             "A fire condition triggers the local alarm."),
        Rule(frozenset({"motion_detected", "owner_home", "authorized_entry"}), "false_positive",
             "Motion at home during authorized activity is classified as a false positive."),
    ]
    return KnowledgeBase(symbols, rules)
