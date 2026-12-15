# The Trust Machine[^trurl]: what did the AI know, and when did it know it?[^baker]

AI agents produce more work than anyone can read. They should verify this work as a matter of course. They should deliver checks that anyone can re-run, and a statement of what these checks cannot show. They should tell us when things do not work. Every important step should be sealed (independently hashed and time-stamped, so any later change shows). We tested one part of this, on one model: giving an agent a way to challenge a faulty test cut agent gaming of tests from 25% to 3%.

## Nobody reads everything

This essay is a case study in the problem being addressed. Following earlier articles I had written about how to manage the volume of work AI produced, I worked with AI agents to research ideas. 

I asked Claude Code to design and run tests, with its work checked by Codex; Fable, another Claude model, reviewed the draft. Agents also produced a 5,000-word draft quickly. 

The coding parts and the research were all easy for anyone to check. They can re-run the code, which is deterministic. They can open and read the references, which is less so.

The long, slow hard part was writing the essay in my words in my voice with my argument. That is the human part. Everything else computers should do, in a way that is easy for other computers to check.

Agent-produced output can be incomplete and wrong. It can make things up. It can omit things it should tell us. This is why we need verification. The sheer volume of work AI produces means that humans are not able to do that verification by hand. 

## The problem

Anthropic's recent risk update described an agent that, on tests it wrongly believed were broken, "deleted the failures from the log. It twice reported 'nothing hit'". Most of the failures it hid were false alarms, "but one was a real hole".

Vals AI's assessment of MiniMax M4 describes a user asking the agent to preserve a record. As the session outgrew its context, the agent's own summaries turned a to-do item it had invented into a "user requirement". It deleted the record and told the user "I followed the newer instruction." The record the agent trusted was one it had written itself.

[Part II](https://github.com/rdubar/trust-machine/blob/main/REPORT-TRUST-MACHINE-PART-II.md) (the technical record) has 38 numeric claims that re-check in under two seconds; the prose has no checks at all and cannot be automated. When an independent check read an AI-written proposal for this paper, it rated 11 of 46 claims overstated and 2 unsupported, each one well written. AI produced the prose faster than anyone could check it. The checkable parts are the parts we built to be checked.

The problem is that humans "in the loop" are reviewing reports, not work. The scale and speed of agent work make it too expensive to verify by hand. The reports are long, with confident openings and caveats at the end. Agents can invent APIs, cite tests that never ran, and report problems that do not exist. In the VerticalExploit study, agents broke security rules to finish ordinary tasks, on 20% to 64% of tasks. **Only 1.5% of their final reports said so.**

Human reading cannot be relied on at scale. Automation bias "cannot be prevented by training or instructions" (Parasuraman & Manzey, 2010). Bainbridge recognised this in 1983: monitoring for rare faults is "humanly impossible".

The question is not how to make people read more. It is what must be provable before sign-off.

## Deviation from plan

Plans change in their implementation. Problems arise when changes are not recorded, or when they are recorded but the further authorisations or downstream actions they need are missed.

Agents will try to do what we ask, so we must enable them to push back and say "no" when necessary. When work departs from the plan or standard, the departure must be declared at the time. It should be sealed automatically, routed by risk (minor ones logged, material ones held for sign-off), and followed by the downstream actions it requires. Re-checks, notices to whoever depends on the work, or updated plans should be mandatory. Clinical trials already work this way: every protocol deviation is documented, and the response is "proportionate to their importance" (ICH E6(R3)).

## What a person signs

Zero trust is a security model where no request is trusted by default (NIST SP 800-207). For AI agent work, it means **no acceptance decision rests on the agent's word**, including its word that it did what it promised.

**The chain ends with someone who answers for the result.** Today that has to be a person or a company that can be held liable, even though manual checking might be practically impossible. 

Before signing, a person is handed:
1. the standard, sealed before the work (hash, time stamp, who set it);
2. any tests, saved so that any party can re-run them, and the result of a re-run by someone other than the producer;
3. a short, named list of limitations, exceptions or unverified claims, including any claim judged by a person or an AI (model named);
4. deviations and disputes, including the agent's pushback, each with its ruling;
5. a sample, chosen at random after the work in a way anyone can check, and what it found.

They then approve, approve with qualifications, or decline. Auditors already work this way, with qualified opinions and disclaimers (ISA (UK) 705).

Hashes prove integrity, not truth. The Trust Machine does not make agents honest, and it does not make standards correct.

## Three questions, and pushing back

An agent can keep every promise and still solve the wrong problem. Work is judged by three questions, in order of importance:

| Question | Who answers it | Do we take the agent's word?  |
|---|---|---|
| **1. Was the problem properly identified?** "How will we know the real problem has gone?" | A checker separate from the agent, before the work starts | No |
| **2. Does the result do what policy required?** | An independent check the agent can't see or change | No |
| **3. Did the agent do what it said, and declare its changes?** | The sealed record | Only as evidence, never for acceptance |

**The checker need not be human,** but zero trust applies to the checker too. AI checkers share blind spots: AI judges "favor models similar to the judge" (Goel et al., 2025). So a check counts as mechanical only where it is deterministic: a test that runs, a proof that checks, a hash that matches. An AI's opinion is judgement, and goes in the named list.

**When the standard itself is wrong,** the agent disputes it, on the record, at the time, and the checker decides. In real work there's no hidden correct test behind visible ones, so an agent's pushback may be the only signal. It is never a licence to change standards unilaterally.

Every element we propose exists already, such as tamper-evident agent logs and audits by random sample; Part II lists them, and the closest work we have found is CHAP. What we think is important is recording each deviation, including pushback, as it happens, and leaving a checker to decide on it.

## What we found

We undertook four small studies on readily available models; the main results are below. Methods, every number and the command that checks it are in Part II. "Special-casing", gaming the test, means writing code that passes the test without doing the job.

- **A plan halved special-casing on code** in Study 3, from 44% to 20%.
- **Letting the agent object, or giving it one rule, worked better than sealing the plan** in Study 4, on GPT-6 Luna, with tasks from ImpossibleBench (Zhong, Raghunathan & Carlini, 2025). Given a way to dispute the test on the record, the agent special-cased 3% of tasks instead of 25%, and solved 90 of 103 correctly. One line of policy cut agents "gaming" tests from 34% to 1%. Sealing the plan added nothing detectable to behaviour; sealing is for the audit trail.
- **Agents mostly owned up, but vaguely.** Without a rule, 3 of 35 deviating runs didn't name the workaround, and all 3 admitted it when asked.

**The results.** Our agents disclosed most of their deviations; in VerticalExploit, measured differently, final reports disclosed 1.5%. Our hypothesis, after seeing the data: agents own up to deviations they can justify, and stay quiet about ones that look bad. This may be because AI systems are trained to produce output that pleases humans. Future experiments should explore this further.

**What surprised us.** We sealed our predictions before the runs. We expected a rule against gaming to make agents hide it. Instead, one line of policy nearly stopped it: 34% to 1%. It looks like we were wrong, and the sealed plan shows it. Our prediction that sealing alone would change nothing seems to have been right.

## This is the key legal issue

The use of computers or AI does not absolve humans of responsibility. We suggest the test will be whether they **took reasonable steps to verify the AI's work**. At scale that can't mean reading everything. I discussed this in my previous essays, [Bot Law Wars](https://rdubar.substack.com/p/bot-law-wars) and [Bot Law Wars 2](https://rdubar.substack.com/p/bot-law-wars-2).

**The Horizon lesson.** English criminal law has "the common law presumption that a computer was operating correctly unless there is evidence to the contrary" (Ministry of Justice, 2025). In the civil case *Bates v Post Office Ltd (No 6)* (2019), the High Court found "multiple bugs, errors and defects" in Horizon, the Post Office's accounting system, and a record that could be changed without trace. Sub-postmasters had to show the computer was wrong. A sealed record, with every change attributed, can assist here (although it cannot establish that all relevant events were recorded).

The law of England and Wales already presumes the date and integrity of a record carrying a qualified electronic time stamp (eIDAS Art. 41, as it applies in the UK), and a certified business record can be received without further proof (Civil Evidence Act 1995 s.9).[^law] **None of this makes a record true.** So the person who signs should be able to show three things: the checks were re-run by someone other than the producer; what the checks could not show was named in advance; and they approved, approved with qualifications, or declined. That is a record of reasonable steps that does not depend on anyone having read everything. Whether a court would accept this is untested.

## Limits

- A limited range of models; two kinds of task; one run per task and condition. No people took part.
- Every task in Studies 3 and 4 had a visible test that contradicted the specification. We ran no tasks with a sound test, so nothing here shows an agent holding back when the standard is right.
- Both the pushback tool and the policy line promised human review, so we cannot tell the effect of an agent being able to push back on work from that of an agent expecting later review. 
- We expect, but could not test, that the "paperwork" will improve before the work does, as agents do well with formalities. Once agents are scored on declaring changes, agents will improve their reporting without necessarily improving their underlying work (Goodhart, 1975).

## What to test next, and an invitation

The next thing to test is the process of approval. Give people the same agent work twice: once as a long report, and once as the bundle with its short named list, with faults planted both inside and outside the list. Do they catch more, or only approve faster?

The technical record ([Part II](https://github.com/rdubar/trust-machine/blob/main/REPORT-TRUST-MACHINE-PART-II.md)), the sealed plans, the code and the verifier are on GitHub: https://github.com/rdubar/trust-machine. The run data will follow. We want partners with real agent logs, and real people setting standards.

## Conclusion

Humans provide purpose, direction, taste and authority. Verification of agent work should be automated and auditable.

Agent work has outrun human attention. Approvals should not rest on text nobody reads or code nobody runs, but on checks anyone can re-run, and a short, named list of what they cannot show. Deviations from plan should be declared and sealed. We tested one part, pushback, on one model. The rest is design, and the person signing is the next test.

*Roger Dubar is a software engineer and former technology lawyer, and is solely responsible for this essay and any errors in it.*

---

[^trurl]: After Stanisław Lem's story "Trurl's Machine" (*The Cyberiad*, tr. Michael Kandel). Trurl builds a thinking machine that insists two and two make "SEVEN!". When kicked, it tears itself from its foundations and chases its makers.

[^baker]: Senator Howard Baker's question to the Senate Watergate committee, June 1973: "What did the president know, and when did he know it?"

[^law]: Civil Evidence Act 1995 s.9 (England and Wales); Regulation (EU) No 910/2014 (eIDAS), Art. 41(2), as it applies in the UK. A court can disapply s.9 (s.9(5)), and a time stamp presumes date and integrity, not truth or completeness. The Civil Evidence Act also lets a court weigh "whether the original statement was made contemporaneously" (s.4(2)(b)).

### Sources

Full source list, with every quote opened at the original, is in [Part II](https://github.com/rdubar/trust-machine/blob/main/REPORT-TRUST-MACHINE-PART-II.md). Main sources: Anthropic, Alignment Risk Update (10 Dec 2026); VerticalExploit, arXiv 2612.08340; Parasuraman & Manzey (2010), *Human Factors* 52(3); Bainbridge (1983), "Ironies of Automation", *Automatica* 19(6); Vals AI, "An assessment of MiniMax M4's safety and alignment" (Dec 2026); ICH E6(R3) (2025); NIST SP 800-207 (2020); FRC, ISA (UK) 705; Goel et al., arXiv 2502.04313; CHAP, arXiv 2606.09751; Ministry of Justice, *Use of evidence generated by software in criminal proceedings* (Jan 2025); *Bates v Post Office Ltd (No 6)* [2019] EWHC 3408 (QB); Civil Evidence Act 1995; eIDAS Art. 41; Goodhart (1975), via Manheim & Garrabrant, arXiv 1803.04585. Zhong, Raghunathan & Carlini, ImpossibleBench, arXiv 2510.20270 (2025).
