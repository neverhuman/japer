---
chapter: 11
section: "11.2"
slug: key-engineering-considerations-for-verification
words: 300
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 11.2 Key Engineering Considerations for Verification

## Job

Teach these beats, in order, and nothing beyond them: Who or what judges this change, and could the doer have influenced it?; What kind of evidence is each check: a claim, an exit code, a visible test, a hidden test, production behavior?; Would the gate catch a seeded fault?; Which classes of change still need a person to read them?; What is lost when nobody reads the code?.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 300 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 11.2.1 Who or what judges this change, and could the doer have influenced it?

- words: 60
- teach: Who or what judges this change, and could the doer have influenced it?
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 11.2.2 What kind of evidence is each check: a claim, an exit code, a visible test, a hidden test, production behavior?

- words: 60
- teach: What kind of evidence is each check: a claim, an exit code, a visible test, a hidden test, production behavior?
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 11.2.3 Would the gate catch a seeded fault?

- words: 60
- teach: Would the gate catch a seeded fault?
- example: offline suite F1 through F8 (R-AD-05); the Lab's eight faults are a constructed requirement, not a recorded run
- must-not: the section Forbidden claims

### 11.2.4 Which classes of change still need a person to read them?

- words: 60
- teach: Which classes of change still need a person to read them?
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 11.2.5 What is lost when nobody reads the code?

- words: 60
- teach: What is lost when nobody reads the code?
- example: none supplied by the brief
- must-not: the section Forbidden claims

## Allowed claims

teaching, not a measured claim

## Forbidden claims

A measured rate, a benchmark, a scene, or a system status that the Allowed claims do not contain.
An invented person, dialogue, or company.

## Evidence to load

NONE. This section teaches its job. It does not add a measured claim.

## Lab

NONE

The Lab station stays on the chapter file. This section does not repeat it.

## Depends on

The previous section in this chapter, when there is one. A concept owned by an earlier chapter is pointed to, not retaught. See docs/11-continuity.md.

## Handoff

The next section may assume this section's job, and no measured claim beyond the Allowed claims.

## Done when

- [ ] The draft is at or under 300 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

Five questions sit in front of any green change.

Who judges the change, and could the doer have influenced that judge? If the worker wrote the test, edited the oracle, or can read the expected result, the judge is not independent. Chapter 7 names those three failures. This chapter uses them at the gate.

What kind of evidence is each check? A claim, an exit code, a visible test, a hidden test, and behavior in production are different objects. Section 11.3 ranks them. They are not substitutes.

Would the gate catch a seeded fault? The question tests the gate, not the change. Admiralty's seeded-fault suite is offline (R-AD-05). It is not a production result. The Lab later requires a constructed gate to reject eight faults. That requirement is an exercise.

Which classes of change still need a person to read them? Risk tiers answer that, in section 11.9. Judgment-heavy work often has no oracle (GAP-03). Those changes stay with a reader.

What is lost when nobody reads the code? Comprehension. Section 11.11 treats that loss as a cost. GAP-14 names the span of supervision and leaves the span uncounted.
