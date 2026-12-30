# InfraPilot

Plan right-sized infrastructure, capacity, observability, backups and operational recovery across deployment environments. English and Persian agent skill.

## Quick start

Place the repository in a directory named `infrapilot` under the skills directory supported by your agent. For a project using the `.agents/skills` layout, run from its root.

```sh
git clone https://github.com/soheiltaherpoor/infrapilot.git .agents/skills/infrapilot
```

Select the skill in your host or use its explicit invocation syntax.

```text
$infrapilot Compare Docker Compose and a small Kubernetes deployment for a six-person team.
```

Ask in English or Persian. For a Persian response with English deliverables, specify those choices in the request. Keep repository documentation in English. The skill works without a hosted service or other skills. Agent features and tool permissions depend on your host.

## Expected deliverables

| Step | Focus | Output |
| --- | --- | --- |
| 1 | Current state | Topology diagram and evidence ledger |
| 2 | Sizing | CPU, memory, disk, IOPS and bandwidth ranges |
| 3 | Design | Target layout with trade-offs and operating effort |
| 4 | Reliability | Observability and recovery plan tied to RPO and RTO |
| 5 | Migration | Sequenced migration plan with validation checkpoints |

### Example decision

Three nodes of four usable cores provide eight cores after one failure. At a 75% utilization target, the failure-state ceiling is six cores.

**Acceptance check** — If measured peak demand is seven cores, flag the one-core gap before assuming the design tolerates a node loss.

Never label two replicas as highly available without independent failure domains.

## Offline utility

Estimate capacity for one homogeneous resource pool under a node loss. Use a common unit. Repeat for memory, CPU and storage separately.

Run from this repository with Python 3.10 or newer. Only the standard library is required. The helper reads one local file and prints JSON. It never invokes an agent, deploys changes or sends data over the network.

```sh
python3 -I scripts/check.py --self-test
python3 -I scripts/check.py --example
python3 -I scripts/check.py --input /path/to/input.json
```

Sample input

```json
{
  "nodes": 3,
  "lost": 1,
  "usable_per_node": 4,
  "target_utilization": 0.75,
  "peak": 7
}
```

Expected result

```json
{
  "capacity": 6.0,
  "shortfall": 1.0
}
```

Use synthetic or redacted records. Keep input under 2 MB. Record collections support up to 2,000 entries. A successful exit means the utility computed a result. Inspect the result for gaps before making a decision.

## Verification and integration

1. Run the self-test and reproduce the example result.
2. Repeat the sample request in Persian. Check that the explanation follows the user's language, identifiers stay stable and unverified items are visible.
3. Remove a required evidence source. The agent should describe the limitation and continue independent work without inventing an outcome.

[Skill instructions](SKILL.md) · [Local utility](scripts/check.py)

Optional handoffs to [`$architect`](https://github.com/soheiltaherpoor/architect) · [`$costguard`](https://github.com/soheiltaherpoor/costguard) · [`$shipit`](https://github.com/soheiltaherpoor/shipit). Integrations depend on the capabilities available in your host.

## Changelog

**1.0.0** — Initial release with bilingual agent instructions, domain workflow, worked example and offline checks.
