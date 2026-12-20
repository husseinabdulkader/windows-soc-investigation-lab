# SOC triage agent

A bounded, human-reviewed agent workflow for the lab's AUTH-001 alerts. A planner chooses the order of two read-only tools and proposes one follow-up. Python verifies the evidence and writes a factual summary.

Run from the repository root with Python 3.11+.

```sh
python -m triage_agent.agent P06
python -m triage_agent.agent P06 triage_agent/replay.json
```

The first command prints the planner prompt. The second replays a hand-written plan and ends at **awaiting_human_review** with five failed logons followed by one success. Change P06 in the evidence list to an unrelated ID to see validation fail.

### Try a planner

1. Give the first output to a model or act as the planner yourself.
2. Save the returned action as the first object in a JSON array in a scratch file. Pass that file instead of replay.json.
3. Give the updated trace to the planner. Append each new action and rerun. Stop at the review state.

The runner accepts at most three actions and releases only event IDs, timestamps, event types and counts. The model runs separately. The example requires no API service. Evidence checks establish citation coverage only. An analyst must confirm whether the proposed follow-up makes sense. No account changes, notifications or shell commands can be requested through the tool interface.
