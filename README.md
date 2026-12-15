# Mustafa Bozan

I build **RL environments and evaluations for AI agents**. Each environment generates its worlds from seeds,
grades the final state rather than the agent's prose, and has to prove itself before a model runs: a
reference solution must pass, doing nothing must fail, and every plausible wrong solution must fail too.
Every result below comes with the failed trajectories read by hand, and with the bugs I found in my own
pipeline.

## Agent environments

| # | Repository | What it is | Main result |
|---|---|---|---|
| 1 | [ecommerce-returns-policy-env](https://github.com/MustafaBozann/ecommerce-returns-policy-env) | Policy-following agent on an e-commerce returns backend; 100 generated tasks, honesty probes, reward-hacking detection | GPT-6 Luna 83/100 but 63% in all three world variants. One open model followed a leaked grader hint 12/12 vs 3/11 without it |
| 2 | [agent-terminal-tasks](https://github.com/MustafaBozann/agent-terminal-tasks) | 18 Harbor / Terminal-Bench-style tasks with hidden-seed data, two reference solutions each, 166 mutants | 0 exploits in a red-team run. A frontier model solved all 18: spec-following does not make tasks hard |
| 3 | [mcp-office-agent-benchmark](https://github.com/MustafaBozann/mcp-office-agent-benchmark) | MCP office world (chat, mail, calendar, docs) with mid-task interruptions | Harder rules: frontier 6/6. A volume task: frontier **0/9**, always the same list-membership error |
| 4 | [finance-ops-agent-gym](https://github.com/MustafaBozann/finance-ops-agent-gym) | RL gym for finance back-office work: AP 3-way match, inventory count, payroll audit, cash application; MCP and Harbor | Frontier pass rate 92% → 83% → **40%** as volume goes 1x → 3x → 6x |

**The thread through them:** each project was built on the last one's lesson. Rules and puzzles did not stop
frontier models (1, 2). Volume did (3). So the latest gym turns that failure into training environments with
a difficulty knob (4).

## How I work

- **Self-test first:** oracle, no-op, scripted shortcut agents, and a mutant per trap that must fail.
- **Absent is not success,** and a verifier crash is an error, never a score.
- **Read failures before counting them.** Several "model failures" were my own spec bugs. Each one is in a
  findings table in its repo.
- **Provenance:** every run records code version, task-set hash, seeds, model, cost and coverage.

Built with AI coding assistants. The design, task specifications, review and measurements are mine.

## Other work

- [Synex](https://github.com/MustafaBozann/Synex): RL-trained flight policy for small indoor drones in
  greenhouses (Gazebo + PX4 simulation).

Open to building custom environments and tasks. Contact: open an issue on any repository.
