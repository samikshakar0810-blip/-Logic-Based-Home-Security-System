"""Run the Logic-Based Home Security System demo."""
from home_security.engine import ForwardChainingEngine, build_default_knowledge_base
from home_security.scenarios import SCENARIOS


def run_scenario(name, engine):
    scenario = SCENARIOS[name]
    facts, sequence, fired = engine.infer(scenario["facts"])
    print("\\n" + "=" * 68)
    print(f"SCENARIO: {name.replace('_', ' ').title()}")
    print(scenario["description"])
    print("Initial facts:", ", ".join(sorted(scenario["facts"])))
    print("\\nInference sequence:")
    for step, fact in enumerate(sequence, start=1):
        print(f"  {step}. {fact}")
    print("\\nRules fired:")
    if not fired:
        print("  No rules fired.")
    for rule_no, explanation, conclusion in fired:
        print(f"  Rule {rule_no}: {explanation} -> {conclusion}")
    print("\\nFINAL DECISION:")
    if "fire_detected" in facts:
        print("  FIRE EMERGENCY: Alarm triggered and owner notified.")
    elif "intrusion_detected" in facts:
        print("  INTRUSION: Alarm triggered and owner notified.")
    elif "false_positive" in facts:
        print("  FALSE POSITIVE: No alarm; activity is authorized.")
    else:
        print("  ALL CLEAR: No alarm or notification required.")


def main():
    engine = ForwardChainingEngine(build_default_knowledge_base())
    for name in SCENARIOS:
        run_scenario(name, engine)


if __name__ == "__main__":
    main()
