## Hi, I'm Mustafa

I build environments where AI agents get tested on work that looks like a real job, and I spend most of the
time trying to break my own environments before a model gets to them.

Newest first:

| Project | What it tests | What happened |
|---|---|---|
| [ai-bugfix-test-markdown-it-py](https://github.com/MustafaBozann/ai-bugfix-test-markdown-it-py) | A real bug from the markdown-it-py parser, packaged as a coding task | GPT-5.6 Sol fixed it in 3 of 10 runs, Nemotron-3.5 Super 120B in 0 of 10 |
| [finance-ops-agent-gym](https://github.com/MustafaBozann/finance-ops-agent-gym) | Finance back-office work: invoice matching, stock counts, payroll, applying bank payments | GPT-6.2 Sol passes 11 of 12 at normal size. Give it six times the data and it passes 2 of 5. |
| [mcp-office-agent-benchmark](https://github.com/MustafaBozann/mcp-office-agent-benchmark) | An office with chat, mail, calendar and docs | Sol handled every tricky rule I added, then failed a plain invoice check 9 times out of 9 |
| [agent-terminal-tasks](https://github.com/MustafaBozann/agent-terminal-tasks) | 18 terminal tasks in the Harbor format | Nobody managed to cheat them, but Sol solved all of them, which taught me that harder rules don't make harder tasks |
| [ecommerce-returns-policy-env](https://github.com/MustafaBozann/ecommerce-returns-policy-env) | My first one: a returns desk with a written policy, where the agent can also try to cheat | One open model followed a leaked grading hint 12 times out of 12 |

Each README explains why I built it, what happened, and the bugs I found in my own setup along the way.

I design the tasks and check every result myself. AI coding tools help me write the code.

If you want a custom environment or a set of tasks, open an issue on any of the repos.
