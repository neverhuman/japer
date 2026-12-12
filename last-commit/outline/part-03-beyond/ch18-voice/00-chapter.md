---
chapter: 18
title: "Voice: Speech, Attention, and Real-Time Agents"
part: "part-03-beyond"
words_ceiling: 6100
pages: 18
budget_opening: 250
budget_sections: 4470
budget_lab: 250
budget_boxes: 780
budget_closing: 350
status: split
source: "12-part-3-beyond-the-lifecycle.md"
---

# Chapter 18. Voice: Speech, Attention, and Real-Time Agents

Split verbatim from `12-part-3-beyond-the-lifecycle.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: Intent in, results out · rung: protects the denominator · depends on: 7, 11, 12 · evidence: R-VX-01 to R-VX-12, S-18, S-19, S-20, S-25 · author inputs: A-02, A-03, A-16 · draft: S

## Promise

You will be able to design a voice interface to an agent system with a latency budget, a power budget and a record of what was heard, said and done.

## The month test

Readers dictate prompts. This chapter treats voice as an engineering system: a real-time loop of recognition, reasoning and speech that must be interruptible and must act only through the gate.

## Story beat

The ladder's denominator is an hour of human attention. Voice is how the book protects it.

## Thesis box

T-08 (bible, section 5).

## Agent goals

1. The reader knows why voice is not a zero on the ladder, and what it does instead.
2. The real-time loop is taught stage by stage with a latency budget.
3. Power is taught as a product requirement, and the reader can measure it honestly.
4. Interruption and read-back are designed, not hoped for.
5. A spoken request reaches the same contract, gate and release as a typed one.
6. The causal record of a conversation is concrete.

## Agent instructions

- Thesis T-08 appears in a Thesis box at the head of "Speech Recognition on a Power Budget".
- The next-version work is a set of proposals dated December 9, 2026. Each states that nothing in it has been run (R-VX-12, S-31). Teach their shared idea as a mechanism: at the measured operating point the time to compute and the time to fetch the weights from memory are about equal, so shrinking only one does not help. Describe the proposed responses (weights small enough to stay in cache, fewer frames sent up the stack, cheap audio features that control what is computed, phonetic outputs beside text) as proposals in the Engine Room. Print no projected gain as a result.
- Superlatives about the recognizer are not printed.
- "Half the power" appears only in the Thesis box. What the project reports: in live mode on one pinned desktop core, about 2.2 times the paired throughput of a named streaming baseline at 57% of its energy per audio-second, measured from CPU energy registers, not at the wall. The accuracy difference against that baseline is reported by the project as inconclusive. The final pass uses more energy per audio-second than the baseline (R-VX-01, R-VX-02). Print these together.
- Speech-gated sleep, as the project reports it: about 60% less energy in silence, about 32% less in sparse speech, about 6% more in dense speech (R-VX-04). Print all three.
- The synthesizer's first-audio figures are compute-side on one core, and there has been no human listening panel (R-VX-06).
- The runtime's end-to-end figure is a software milestone with simulated echo (R-VX-08). An acoustic waterfall is experiment E-6.
- Systems are named as their repositories name them (D-04, A-16). The latency target is "the conversational budget" until the author sets a number (D-14).
- The six lanes of the record are quoted from the source: heard, known, thought, did, said, meta (R-VX-07).

## Opening

S-25. On a hard interrupt, a runtime writes down what it said and what it was about to say.

## Signature exhibit

The real-time loop with a latency budget per stage, marked measured, reported or target; beside it, one turn of the six-lane record.

## Exhibits

The real-time loop with a latency budget · the two walls: compute and weight fetch · energy by duty cycle · one turn of the six-lane record · a power measurement boundary.

## The Lab

The operator speaks the three sentences. The system reads back its understanding of "once". The operator interrupts: only one region's queue. The record shows what was heard, what was said and what was left unspoken. The action dispatched is read-only. The record is joined to the digest of the running release. **Artifact:** one turn of the record and a latency waterfall. All numbers illustrative.

## Budget

Ceiling 6100 words: opening 250 · sections 4470 · the Lab 250 · other boxes 780 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-the-bandwidth-of-intent.md](s01-the-bandwidth-of-intent.md) | 18.1 The Bandwidth of Intent | 350 |
| [s02-the-real-time-loop.md](s02-the-real-time-loop.md) | 18.2 The Real-Time Loop | 400 |
| [s03-cascade-or-speech-to-speech.md](s03-cascade-or-speech-to-speech.md) | 18.3 Cascade or Speech-to-Speech? | 250 |
| [s04-the-latency-budget.md](s04-the-latency-budget.md) | 18.4 The Latency Budget | 350 |
| [s05-speech-recognition-on-a-power-budget.md](s05-speech-recognition-on-a-power-budget.md) | 18.5 Speech Recognition on a Power Budget | 470 |
| [s06-accuracy-where-it-counts.md](s06-accuracy-where-it-counts.md) | 18.6 Accuracy Where It Counts | 250 |
| [s07-the-interruption.md](s07-the-interruption.md) | 18.7 The Interruption | 350 |
| [s08-from-talking-to-doing.md](s08-from-talking-to-doing.md) | 18.8 From Talking to Doing | 350 |
| [s09-the-causal-record.md](s09-the-causal-record.md) | 18.9 The Causal Record | 350 |
| [s10-repair-trust-and-proactivity.md](s10-repair-trust-and-proactivity.md) | 18.10 Repair, Trust and Proactivity | 350 |
| [s11-conversation-evals.md](s11-conversation-evals.md) | 18.11 Conversation Evals | 250 |
| [s12-limits.md](s12-limits.md) | 18.12 Limits | 350 |
| [s13-the-lifecycle-and-the-undercurrents-in-voice.md](s13-the-lifecycle-and-the-undercurrents-in-voice.md) | 18.13 The Lifecycle and the Undercurrents in Voice | 400 |

## Devices

Engine Room: the speech spine, wins and gaps from G-VX, blockers B-11 and B-12 · Questions to Ask of any voice latency or power claim · Failure File: dense speech costs more (S-19), with "inconclusive" (S-18) · Run the Numbers: energy per day for an always-listening device at three duty cycles · My Advice on cascade against speech-to-speech, dated · Asset Note: the record of what was heard and done is provenance for intent.

## Try it

Time one spoken request to an assistant with a stopwatch, from the end of your speech to the start of its reply. Then ask what part of that the vendor's latency figure covers.

## Human review

A speech engineer checks every figure and its boundary. The author sets the latency target and the names.

## Where the human stays

Speaking the intent, confirming the read-back, interrupting.

## Open problems

GAP-18. Whole-device power, acoustic turn-taking, interruption and action correctness are not measured end to end.

## Half-life

*Durable:* budgets for latency and power; read-back; the same gate; a causal record. *Perishable:* every figure and architecture choice.

## Handoff

Intent can now enter by voice. Part IV asks how to secure, own and staff what has been built.

## V4 decision

Interrupt a command before it acquires authority.

Cross-check these additional sources against the claims in this chapter before approval. L-05, L-07.

V5 review source for the running exercise — R-JK-31. Preserve the limits of the observation.
