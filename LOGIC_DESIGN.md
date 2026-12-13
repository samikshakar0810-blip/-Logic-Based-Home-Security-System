# Logic Design and Documentation

## Propositional symbols

| Symbol | Meaning |
|---|---|
| `motion_detected` | Motion sensor is active |
| `door_open` | Door contact sensor reports open |
| `window_open` | Window contact sensor reports open |
| `smoke_detected` | Smoke sensor is active |
| `night_time` | It is nighttime |
| `day_time` | It is daytime |
| `owner_home` | Owner is home |
| `owner_away` | Owner is away |
| `authorized_entry` | Movement is authorized |
| `system_armed` | Security system is armed |
| `suspicious_activity` | Activity meets suspicious criteria |
| `intrusion_detected` | Intrusion condition inferred |
| `fire_detected` | Possible fire inferred from smoke |
| `security_alert` | A security/emergency alert is required |
| `alarm_triggered` | Local alarm should sound |
| `notify_owner` | Owner should receive a notification |
| `false_positive` | Motion is explained by authorized activity |

## Implication rules

1. `motion_detected AND night_time AND owner_away -> suspicious_activity`
2. `door_open AND owner_away AND system_armed -> intrusion_detected`
3. `window_open AND owner_away AND system_armed -> intrusion_detected`
4. `suspicious_activity AND system_armed -> intrusion_detected`
5. `smoke_detected -> fire_detected`
6. `intrusion_detected -> security_alert`
7. `fire_detected -> security_alert`
8. `security_alert -> notify_owner`
9. `intrusion_detected AND system_armed -> alarm_triggered`
10. `fire_detected -> alarm_triggered`
11. `motion_detected AND owner_home AND authorized_entry -> false_positive`

## Scenario outcomes

| Scenario | Expected result |
|---|---|
| All clear | No inferred alert, alarm, or notification |
| Intrusion attempt | Intrusion, security alert, notification, and alarm |
| Fire detection | Fire, security alert, notification, and alarm |
| False positive | False-positive fact; no alarm or notification |

## Forward-chaining algorithm

1. Initialize the known-fact set with the scenario's sensor/context facts.
2. Scan the rules in order.
3. If every premise of a rule is known and its conclusion is not known, add that conclusion.
4. Record the new fact and the rule explanation.
5. Repeat the scan while at least one new fact was added.
6. Stop at the fixed point and make the final decision from the inferred facts.

## Design note

The false-positive rule classifies authorized motion; it does not erase a separate smoke or intrusion event. This is deliberate: an authorized movement should not suppress an independent safety hazard.
