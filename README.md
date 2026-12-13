# Logic-Based Home Security System

A Python project that models a smart-home security policy with propositional symbols, implication rules, and a forward-chaining inference engine.

## Five project requirements covered

1. **Knowledge base:** at least 10 declared propositional symbols for sensors, context, events, and actions.
2. **Logical rules:** at least 8 implication rules, including multi-premise AND conditions.
3. **Forward chaining:** repeatedly applies every rule whose premises are known until no new fact can be added.
4. **Explainable output:** prints initial facts, the ordered inference sequence, fired-rule explanations, and a final decision.
5. **Scenario testing:** includes all-clear, intrusion attempt, fire detection, and false-positive cases, with automated unit tests.

## Additional deliverables

- `main.py` — runnable demonstration.
- `home_security/engine.py` — knowledge base, rule model, and inference engine.
- `home_security/scenarios.py` — four sample sensor scenarios.
- `tests/test_engine.py` — automated tests.
- `docs/LOGIC_DESIGN.md` — rule and symbol documentation.
- `requirements.txt` — dependency declaration (no external dependencies).

## Requirements

- Python 3.9 or newer
- Windows, macOS, or Linux
- No third-party libraries required

## Run the project (Windows PowerShell)

Open PowerShell in the extracted project folder and run:

```powershell
py main.py
```

Run all tests:

```powershell
py -m unittest discover -s tests -v
```

If `py` is unavailable, try `python` instead.

## How it works

A rule has the form `A AND B -> C`. The engine starts with the scenario's sensor facts, checks each rule, and adds a conclusion whenever all premises are present. It repeats this process until a complete pass adds no new facts. The accumulated facts are then used to make a decision.

## Important scope note

This is an educational simulation, not a certified or production-ready life-safety system. Real installations need fail-safe hardware, tamper detection, authenticated communications, backup power, privacy safeguards, and professional fire/security compliance review. A smoke alarm should never depend solely on this software.
