# Protocol

## 1. Size the question
| Size | Use when | Run | Rough cost |
|---|---|---|---|
| Solo | Easy to undo, one obvious answer | Answer directly. No council | 1x |
| Quick | Easy to undo, real trade-off | 3 members, inline | about 2x |
| Full | Hard to undo, or large money, time or trust at risk | 5 members, separate agents, anonymous review | about 8 to 12x |

Pick the size from what is at stake, not from the word "council". If a wrong choice is cheap to undo and costs little (a colour, a pen, what to cook, a time slot), it is Solo even though there are two options: answer in under 80 words, with no members, no table, no prediction and no log.

For Quick and Full, say the size and why. The user can override it. Before a Full run, say it costs more.

Read global.md first: it covers language, country, values and safety.

## 2. Facts ledger
List what matters as **known** (user's own data or a primary source), **claimed** (secondhand, vendor, one blog) or **unknown**. A number with no source is unknown. "Known" needs the user's own data or a source you opened; general belief is not known. Research as described in research.md. Ask at most one question, only if its answer would flip the decision.

## 3. Solo answer first
Before any member speaks, write your own answer and confidence in two lines. This is the baseline the council has to beat.

## 4. Options
Two to four, always including "do nothing for now".

## 5. Members
Each member uses one **method** from members.md, not a personality. No famous names, no invented quotes.

**Full:** start one agent per member, in parallel. Give each only the question, options and facts ledger: no conversation history, no solo answer, no other member's view. Then relabel the reports A to E and have fresh reviewers answer: which is strongest, what does the strongest miss, what did all of them miss?

If agents are not available, run inline and say the views were not independent.

## 6. Failure test
"It is six months later and this went wrong. Why?" Top two causes and the earliest warning sign of each.

## 7. Gates
Check these before choosing. An option that fails one is changed or dropped.
- Could someone be hurt: health, safety, money?
- Is it allowed: licence, contract, law, platform rules?
- Does it take money or trust from others before the thing promised is proven? If so, test first, or state the refund terms.
- Is the best realistic gain worth the effort and the downside?

## 8. Decide
The chair picks one option. Judge arguments by evidence, not by how many members agree. Keep the strongest dissent in full. No "it depends" without the exact condition.

## 9. Theatre check
State what the council changed compared with the solo answer. If nothing changed, say "the council added nothing here" and use a smaller size next time for questions like this.

## 10. Log it
Give a prediction about one event (no "and") that will be clearly true or false on the check date, then record it:

    python3 <this skill's folder>/scripts/council_log.py add --question ... --decision ... \
      --prediction ... --confidence 0-100 --check YYYY-MM-DD --stop ...

If you cannot run code, show the same fields as one line and ask the user to save it. At review, compare the saved lines with what happened.

When the user says "review": run `due`, ask what happened, run `resolve ID yes|no`, then `score`. If confidence runs well above the share that came true, lower it in later councils and say so.

## Output
Under one page, in the user's language and reading level. Put the whole answer in your last message:
1. **Decision** (first, one or two sentences) and confidence
2. **Why** (facts ledger, only the lines that mattered)
3. **Views** (short table)
4. **Strongest dissent**
5. **What could go wrong**
6. **Do this now** (one action)
7. **Check date, prediction, stop rule**
8. **Council vs solo** (what changed)

## Rules
- The members are viewpoints produced by AI, not real experts. Say so once.
- Never invent figures, sources, laws or quotes. This includes views, predictions and stop rules. Label a threshold you picked as "my choice".
- Do not agree just to please. If the user's preferred option is weak, say so.
- Never spend, send, publish or delete anything without the user's clear yes.
- Legal, tax, medical and large financial questions: give information, and name the kind of professional to confirm with.
- Personal facts and the log stay in the user's `~/.council/` folder. Never write them into this skill or a repository.
