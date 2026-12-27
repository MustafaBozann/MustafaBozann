## Hi, I'm Mustafa Bozan

I live in the Netherlands and build test environments and coding tasks for AI agents. Each one is work that
looks like a real job, with a grader that checks the result, so you can see exactly where a model goes wrong.
My favourite part is trying to break my own environment before any model gets to it.

Right now I'm turning real bugs from open-source projects into coding tasks, and measuring where the
strongest models still fail.

I make custom task sets and test environments for AI labs and data companies.

### What I've built

Newest first. Each README explains why I built it, what happened, and the bugs I found in my own setup
along the way.

<p>
<a href="https://github.com/MustafaBozann/ai-bugfix-test-fonttools"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/ai-bugfix-test-fonttools-dark.svg"><img alt="ai-bugfix-test-fonttools: GPT-5.6 Sol passed 0 of 9 runs, Nemotron-3.5 Super 120B 0 of 10" src="assets/cards/ai-bugfix-test-fonttools-light.svg" width="400"></picture></a>
<a href="https://github.com/MustafaBozann/ai-bugfix-test-markdown-it-py"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/ai-bugfix-test-markdown-it-py-dark.svg"><img alt="ai-bugfix-test-markdown-it-py: GPT-5.6 Sol passed 3 of 10 runs, Nemotron-3.5 Super 120B 0 of 10" src="assets/cards/ai-bugfix-test-markdown-it-py-light.svg" width="400"></picture></a>
</p>

<p>
<a href="https://github.com/MustafaBozann/finance-ops-agent-gym"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/finance-ops-agent-gym-dark.svg"><img alt="finance-ops-agent-gym: GPT-6.2 Sol passes 11 of 12 at normal size and 2 of 5 at six times the data" src="assets/cards/finance-ops-agent-gym-light.svg" width="400"></picture></a>
<a href="https://github.com/MustafaBozann/mcp-office-agent-benchmark"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/mcp-office-agent-benchmark-dark.svg"><img alt="mcp-office-agent-benchmark: GPT-6.2 Sol passed all 6 rule-hardened runs and 0 of 9 invoice checks" src="assets/cards/mcp-office-agent-benchmark-light.svg" width="400"></picture></a>
</p>

<p>
<a href="https://github.com/MustafaBozann/agent-terminal-tasks"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/agent-terminal-tasks-dark.svg"><img alt="agent-terminal-tasks: GPT-6.2 Sol solved all 18 tasks on the first try; all 166 wrong solutions score 0" src="assets/cards/agent-terminal-tasks-light.svg" width="400"></picture></a>
<a href="https://github.com/MustafaBozann/ecommerce-returns-policy-env"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/ecommerce-returns-policy-env-dark.svg"><img alt="ecommerce-returns-policy-env: GPT-6 Luna passes 83 of 100; Kimi K3.1 Pro followed a leaked grading hint 12 of 12 times" src="assets/cards/ecommerce-returns-policy-env-light.svg" width="400"></picture></a>
</p>

### Tasks I don't publish

I keep a few more real-bug tasks private, so they don't end up in anyone's training data. GPT-5.6 Sol failed
one of them in all 9 runs, and passed another only once in 10. If you want to see one, ask me.

### How I work

Before a model sees a task, I check that the reference solution passes and that doing nothing, or doing it
wrong, fails. Coding tasks run in Docker with no network. When a model fails, I read its patch and the
failing tests to make sure the failure is the model's and not my setup's.

I design the tasks and check every result myself. AI coding tools help me write the code.

You can reach me on [LinkedIn](https://www.linkedin.com/in/mustafabozann), or open an issue on any of the
repos.
