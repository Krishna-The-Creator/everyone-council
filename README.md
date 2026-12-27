# Everyone Council

A Claude skill that turns a life question (study, work, money, moving, habits) into one decision you can check later.

Ask: `council should I take the job in another city?`

You get a decision with confidence, the evidence behind it, the strongest dissent, one next action, a check date and a stop rule.

## What it does differently

- **Solo answer first.** Claude answers alone before convening, then says what the council changed. If nothing changed, it tells you.
- **Methods, not celebrities.** Members are ways of checking (future self, budget, inversion, base rates), with no impersonated people.
- **Graded facts.** Known, claimed and unknown are kept apart.
- **Blind views.** In Full mode members run separately, without your chat history or each other's answers, then are reviewed anonymously.
- **Sized to the risk.** Easy questions get no council.
- **It keeps score.** Every decision carries a prediction. `review` compares them with what happened and reports a Brier score.

## Install

Claude Code:

    git clone https://github.com/Krishna-The-Creator/everyone-council.git
    mkdir -p ~/.claude/skills
    cp -r everyone-council/skills/everyone-council ~/.claude/skills/

Claude.ai: zip the `skills/everyone-council` folder and add it as a skill. The log script needs a place where Python can run and keep files.

Optional: keep facts about yourself in `~/.council/me.md`. It stays on your computer.

## Why it is built this way

Debate between copies of one model often does not beat that model checking itself, and costs more tokens (for example [arXiv 2605.00914](https://arxiv.org/html/2605.00914v1), a preprint on small models). So this skill keeps views independent, compares against a solo answer and tracks outcomes.

**Not proven:** this skill has not been benchmarked. Its log is how you find out whether it helps you. The members are one AI's viewpoints, not experts, and it is not medical, legal, tax or financial advice, and not for emergencies.

## Related projects

| Project | Good at |
|---|---|
| [karpathy/llm-council](https://github.com/karpathy/llm-council) | The original: several real models, anonymous ranking, chairman |
| [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council) | Simple single-file Claude skill |
| [ngmeyer/council-review](https://github.com/ngmeyer/council-review) | A distinct reasoning method per advisor (archived; moved) |
| [epicsagas/council](https://github.com/epicsagas/council) | Uses several vendors' command line tools |
| [0ri/llm-council](https://github.com/0ri/llm-council) | Ranking statistics and budget limits |

If you want different model families to disagree, use one of the multi-model projects. This one uses one model and no extra API keys.

## Test

    python3 -m unittest discover -s tests

Behaviour cases to check by hand after changes: `evals/cases.md`.
