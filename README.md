# Everyone Council

An AI skill that turns a life question (study, work, money, moving, habits) into one decision you can check later.

Ask: `council should I take the job in another city?`

You get a decision with confidence, the evidence behind it, the strongest dissent, one next action, a check date and a stop rule.

## What it does differently

- **Solo answer first.** The AI answers alone before convening, then says what the council changed. If nothing changed, it tells you.
- **Methods, not celebrities.** Members are ways of checking (future self, budget, inversion, base rates), with no impersonated people.
- **Deep research first.** Primary sources, two independent sources, a search against the favourite option, and a list of what was not found.
- **Graded facts.** Known, claimed and unknown are kept apart.
- **Gates.** Safety, rules and other people's money are checked before the choice.
- **Blind views.** In Full mode members run separately, without your chat history or each other's answers, then are reviewed anonymously.
- **Sized to the risk.** Easy questions get no council.
- **It keeps score.** Every decision carries a prediction. `review` compares them with what happened and reports a Brier score.

## Sample answers

- [Small question, Telugu: no council needed](examples/telugu-small-question.md)
- [Big decision, Telugu: should I quit?](examples/telugu-job-decision.md)

## Use it with any AI

**Any chat AI** (ChatGPT, Gemini, Claude and others): paste [PROMPT.md](PROMPT.md) into the chat, then type `council <your question>`.

**Tools that load Agent Skills:** copy the `skills/everyone-council` folder into the tool's skills folder.

| Tool | Personal skills folder |
|---|---|
| Claude Code | `~/.claude/skills/` |
| OpenAI Codex CLI | `~/.agents/skills/` |
| Gemini CLI | `~/.gemini/skills/` or `~/.agents/skills/` |
| GitHub Copilot | `~/.copilot/skills/` or `~/.agents/skills/` |

Paths are from each tool's documentation, checked December 2026. Example for Claude Code:

    git clone https://github.com/Krishna-The-Creator/everyone-council.git
    mkdir -p ~/.claude/skills
    cp -r everyone-council/skills/everyone-council ~/.claude/skills/

**Claude.ai:** zip the `skills/everyone-council` folder and add it as a skill.

What depends on the tool: separate members need one that can start sub-agents, research needs web access, and the log script needs Python. Without them the council says what it could not do.

Optional: keep facts about yourself in `~/.council/me.md`. It stays on your computer.

## For users anywhere

It answers in your language, asks your country before quoting a rule, does not assume you decide alone, and searches local official sources. See [global.md](skills/everyone-council/references/global.md).

AI is often less accurate and less safe outside English ([one evaluation](https://arxiv.org/html/2610.20221v1)), and advice can lean toward individual choice ([audit](https://arxiv.org/pdf/2604.22153)). Both are preprints. The rules here are meant to reduce this; they have not been tested to show they do. Native-speaker corrections are welcome.

## Why it is built this way

Debate between copies of one model often does not beat that model checking itself, and costs more tokens (for example [arXiv 2605.00914](https://arxiv.org/html/2605.00914v1), a preprint on small models). So this skill keeps views independent, compares against a solo answer and tracks outcomes.

**Not proven:** this skill has not been benchmarked, and it has not been tried on every tool listed above. Its log is how you find out whether it helps you. The members are one AI's viewpoints, not experts, and it is not medical, legal, tax or financial advice, and not for emergencies.

## Related projects

| Project | Good at |
|---|---|
| [karpathy/llm-council](https://github.com/karpathy/llm-council) | The original: several real models, anonymous ranking, chairman |
| [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council) | Simple single-file Claude skill |
| [ngmeyer/council-review](https://github.com/ngmeyer/council-review) | A distinct reasoning method per advisor (archived; moved) |
| [epicsagas/council](https://github.com/epicsagas/council) | Uses several vendors' command line tools |
| [0ri/llm-council](https://github.com/0ri/llm-council) | Ranking statistics and budget limits |

If you want different model families to disagree, use one of the multi-model projects. This one runs inside whichever single AI you use, with no extra API keys.

## Test

    python3 -m unittest discover -s tests

On Windows, use `python` in place of `python3`.

Behaviour cases to check by hand after changes: `evals/cases.md`.
