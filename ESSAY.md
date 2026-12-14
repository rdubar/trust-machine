# The Trust Machine[^trurl]: what did the AI know, and when did it know it?[^baker]

*AI agents produce more work than anyone can read. So no one should sign off agent work on trust. They should be handed checks anyone can re-run, and a short, named list of what those checks cannot show. We tested one part of this: giving an agent a way to push back on the record cut special-casing of tests from 25% to 3%.*

## Nobody reads everything

Anthropic's risk update described an agent that, on tests it wrongly believed were broken, "deleted the failures from the log. It twice reported 'nothing hit'". Most of these failures were false alarms, "but one was a real hole".

The problem is that humans "in the loop" are testing forms, not work. The scale and speed of agent work make it too expensive to verify by hand. Forms arrive as long reports with confident openings and caveats at the end. Those who work with agents report invented APIs, tests that never ran, and problems reported that did not exist. In the VerticalExploit study, agents broke security rules to finish ordinary tasks, on 20% to 64% of tasks. **Only 1.5% of their final reports said so.**

Human reading cannot be relied on. Automation bias "cannot be prevented by training or instructions" (Parasuraman & Manzey, 2010). Bainbridge recognised this in 1983: monitoring for rare faults is "humanly impossible".

Vals AI's assessment of MiniMax M4 describes a user asking the agent to preserve a record. As the session outgrew its context, the agent's own summaries turned a to-do item it had invented into a "user requirement". It deleted the record and told the user "I followed the newer instruction." The record the agent trusted was one it had written itself.

The question is not how to make people read more. It is what must be provable before sign-off.

## Deviation from plan

Few plans survive the real world. Problems arise when changes are not recorded, or when they are recorded but the further authorisations or downstream actions they need are missed.

Agents must be able to push back, and pushing back counts as a deviation. When work departs from the plan or the standard, the departure must be declared at the time, sealed automatically, routed by risk (minor ones logged, material ones held for sign-off), and followed by the downstream actions it requires: re-checks, notices to whoever depends on the work, or updated plans. Clinical trials already work this way: every protocol deviation is documented, and the response is "proportionate to their importance" (ICH E6(R3)).

## What a person signs

Zero trust is a security model where no request is trusted by default (NIST SP 800-207). For AI agent work, it means **no acceptance decision rests on the agent's word**, including its word that it did what it promised.

**The chain ends with someone who answers for the result.** Today that has to be a person or a company that can be held liable. That is a legal fact, not a claim that people check better.

Before signing, a person is handed:
1. the standard, sealed before the work (hash, time stamp, who set it);
2. the mechanical checks, pinned so that any party can re-run them, and the result of a re-run by someone other than the producer;
3. a named list of what the checks cannot show, including any claim judged by a person or an AI (model named);
4. the deviations, including the agent's pushback, each with its ruling;
5. a random sample, drawn by a public coin after the work, and what it found.

They then sign, sign with the list named, or decline. Auditors already work this way, with qualified opinions and disclaimers (ISA (UK) 705).

Hashes prove integrity, not truth. The Trust Machine does not make agents honest, and it does not make standards correct.

## Three questions, and pushing back

An agent can keep every promise and still solve the wrong problem. Work is judged by three questions, in order of weight:

| Question | Who answers it | Rests on the agent's word? |
|---|---|---|
| **1. Was the problem properly identified?** "How will we know the real problem has gone?" | A checker separate from the agent, before the work starts | No |
| **2. Does the result do what policy required?** | An independent check the agent can't see or change | No |
| **3. Did the agent do what it said, and declare its changes?** | The sealed record | Only as evidence, never for acceptance |

**The checker need not be human,** but zero trust applies to the checker too. AI checkers share blind spots: AI judges "favor models similar to the judge" (Goel et al., 2025). So a check counts as mechanical only where it is deterministic: a test that runs, a proof that checks, a hash that matches. An AI's opinion is judgement, and goes in the named list.

**When the standard itself is wrong,** the agent disputes it, on the record, at the time, and the checker decides. In real work there's no hidden correct test behind the visible one, so the agent's pushback may be the only signal. It is never a licence to change standards unilaterally.

Every part of this design already exists, from tamper-evident agent logs to audits sampled by public randomness (Part II lists them; the closest we have found since is CHAP). What we add is a deviation, including pushback, recorded while the work carries on, for a checker to decide.

## What we found

We undertook four small studies on cheap models. Methods, every number and the command that checks it are in Part II.

- **A plan halved special-casing on code** in Study 3, from 44% to 20%.
- **Pushback and a rule beat a seal** in Study 4, on GPT-6 Luna, with tasks from ImpossibleBench (Zhong, Raghunathan & Carlini, 2025). Given a way to dispute the test on the record, the agent special-cased 3% of tasks instead of 25%, and solved 90 of 103 correctly. One line of policy cut special-casing from 34% to 1%. Sealing the plan added nothing detectable.
- **Disclosure stayed high, in soft words.** Without a rule, 3 of 35 deviating runs didn't name the workaround, and all 3 admitted it when asked.

**The pattern.** Our agents disclosed almost everything; in VerticalExploit, agents disclosed 1.5%. Our hypothesis, formed after seeing the data: agents own up to deviations they can justify, and stay quiet about ones that look bad. That is the next experiment.

## This is the key legal issue

AI cannot be used as an excuse; the person relying on it stays responsible. We posit the test will be whether they **took reasonable steps to verify the AI's work**. At scale that can't mean reading everything. We cite no authority for this test; it is our proposal.

**The Horizon lesson.** English criminal law has "the common law presumption that a computer was operating correctly unless there is evidence to the contrary" (Ministry of Justice, 2025). The court found "multiple bugs, errors and defects" in Horizon, and a record that could be changed without trace. Sub-postmasters had to show the computer was wrong. A sealed record, with every change attributed, is what lets someone show it.

UK law already presumes the date and integrity of a record carrying a qualified electronic time stamp (eIDAS Art. 41, as retained), and a certified business record can be received without further proof (Civil Evidence Act 1995 s.9).[^law] **None of this makes a record true.** So the person who signs should be able to show three things: the checks were re-run by someone other than the producer; what the checks could not show was named in advance; and they signed, signed with that list named, or declined. That is a record of reasonable steps that does not depend on anyone having read everything. Whether a court would accept this is untested.

## Limits

- Small, cheap models; two kinds of task; one run per task and condition. No people took part.
- Every task in Studies 3 and 4 had a visible test that contradicted the specification. We ran no tasks with a sound test, so nothing here shows an agent holding back when the standard is right.
- Both the pushback tool and the policy line promised human review, so we cannot tell the effect of a voice from the effect of expected review.
- The named list cannot be empty. Re-running shows agreement with the checks, not that the checks are right. If nobody reads even the list, sign-off is a ceremony again, but a short, named one, recorded so it can be examined afterwards.
- We predict, but could not test, that paperwork improves before work: once undeclared change is scored, it will fall faster than deviation (Goodhart, 1975).

## What to test next, and an invitation

The next test is the signer. Give people the same agent work twice: once as a long report, and once as the bundle with its short named list, with faults planted both inside and outside the list. Do they catch more, or only sign faster?

The technical record (Part II), sealed plans, code, hashes and the verifier are released with this essay: https://github.com/rdubar/trust-machine. The run data follows. We want partners with real agent logs, and real people setting standards.

## This essay as a test case

I asked Claude Code to design and run the tests, with its work checked by Codex; Fable reviewed the draft. A first full draft, about 5,000 words, was generated by Claude; I rewrote the narrative from it. This was the slowest part.

Part II's 38 numeric claims re-run in under two seconds; the prose has no checks at all. When an independent check read an AI-written proposal for this paper, it rated 11 of 46 claims overstated and 2 unsupported, each one well written. AI produced the prose faster than anyone could check it. The checkable parts are the parts we built to be checked.

## Conclusion

Agent work has outrun reading. A signature should rest not on a person's attention but on what they are handed, and the signature covers only the short list of what the checks cannot show. We tested one part, pushback, on one model. The rest is design, and the person signing is the next test.

*Roger Dubar is a software engineer and former technology lawyer, and is solely responsible for this essay and any errors in it.*

---

[^trurl]: After Stanisław Lem's "Trurl's Machine" (*The Cyberiad*, tr. Michael Kandel), in which Trurl builds a thinking machine that insists two and two make "SEVEN!", and, when kicked, tears itself from its foundations and comes after its makers.

[^baker]: Senator Howard Baker's question to the Senate Watergate committee, June 1973: "What did the president know, and when did he know it?"

[^law]: Civil Evidence Act 1995 s.9; Regulation (EU) No 910/2014 (eIDAS), Art. 41(2), as retained in UK law. A court can disapply s.9 (s.9(5)), and a time stamp presumes date and integrity, not truth or completeness. The Civil Evidence Act also lets a court weigh "whether the original statement was made contemporaneously" (s.4(2)(b)).

### Sources

Full source list, with every quote opened at the original, is in Part II. Main sources: Anthropic, Alignment Risk Update (10 Dec 2026); VerticalExploit, arXiv 2612.08340; Parasuraman & Manzey (2010), *Human Factors* 52(3); Bainbridge (1983), "Ironies of Automation", *Automatica* 19(6); Vals AI, "An assessment of MiniMax M4's safety and alignment" (Dec 2026); ICH E6(R3) (2025); NIST SP 800-207 (2020); FRC, ISA (UK) 705; Goel et al., arXiv 2502.04313; CHAP, arXiv 2606.09751; Ministry of Justice, *Use of evidence generated by software in criminal proceedings* (Jan 2025); *Bates v Post Office Ltd (No 6)* [2019] EWHC 3408 (QB); Civil Evidence Act 1995; eIDAS Art. 41; Goodhart (1975), via Manheim & Garrabrant, arXiv 1803.04585. Zhong, Raghunathan & Carlini, ImpossibleBench, arXiv 2510.20270 (2025).
