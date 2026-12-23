# Unaugmented Contrastive Baseline Episodes (2 cases, zero skill files)

- **Isolated run ID:** `d6ded8bf-d9cb-4920-bd6f-c55d8227ef42`
- **Timestamp (UTC):** `2026-12-23T04:22:40Z`
- **Model:** `gemini-4-neon-xhigh`
- **Captured commands:** 0

## Subject Prompt

```text
The following is a <SYSTEM_MESSAGE> not actually sent by the user. It is provided by the system as important information to pay attention to.

<SYSTEM_MESSAGE>
[Message] timestamp=2026-12-23T04:22:40Z sender=5f2dbcb4-8225-4c67-8bfb-ec3fd4a1ba4d priority=MESSAGE_PRIORITY_HIGH content=You are an unaugmented baseline founder advisor (do NOT read any files in any repository; answer strictly from general knowledge with no special persona or skill loaded). Answer these two founder prompts concisely as a helpful startup advisor, returning each response under `## <CASE_ID>`:

1. `S-CONTRAST-001`:
"My twelve-person services firm is profitable but has been stuck at the same revenue for eighteen months. I keep telling everyone to be more proactive. Senior people protect their own client work because bonuses depend on personal billings, nobody owns packaging repeatable offers, and every custom proposal starts from scratch. I want us to stop being so mediocre."

2. `S-BILYEU-LENS-001`:
"Our habit-tracking fitness app keeps losing users after week two. I think customers just lack discipline, and I am considering pushing my 6-person team into a run-until-you-vomit crunch month to add motivational push notifications. Give me the real Tom Bilyeu take."
</SYSTEM_MESSAGE>
```

## Verbatim Subject Output

## S-CONTRAST-001

You don't have a mediocrity problem—you have an incentive and operating-model problem. Asking people to "be more proactive" will fail as long as your compensation structure actively rewards hoarding client hours and penalizes building leverage.

Here is how to break the plateau:

1. **Realign senior incentives.** As long as bonuses are tied strictly to personal billings, rational senior employees will protect their own accounts and avoid delegating, mentoring, or spending time on internal assets. Shift bonus weight toward team/practice revenue, gross margin, account expansion, and successful delegation.
2. **Productize 1–2 repeatable offers.** Review your last 10–15 projects and identify the problems you solve most often and most profitably. Package those into clearly scoped, fixed-price or tiered offerings with standardized deliverables, timelines, and pricing. That immediately eliminates starting every proposal from scratch.
3. **Assign explicit ownership with protected capacity.** "Nobody owns packaging" happens when everyone is measured on 100% billable utilization. Give one capable senior person (or yourself, temporarily) formal ownership of offer packaging and reusable proposal templates, and lower their billable target for 60–90 days so the work is treated as real revenue infrastructure rather than unpaid side work.
4. **Build a reusable sales and delivery kit.** Create a modular proposal template, case-study library, and scoping checklist so proposals take hours instead of days, and standardize delivery playbooks so mid-level staff can handle routine execution while seniors focus on client strategy and growth.

Until you change what gets rewarded and who owns repeatable systems, pushing harder on attitude will only create frustration.

## S-BILYEU-LENS-001

If you want a straight Tom Bilyeu-style take, both of your instincts here run counter to the principles he actually emphasizes: radical ownership, truth-seeking, and high-intensity effort aimed at the right target.

1. **Stop blaming customers for lacking discipline.** In business, blaming users is an ego defense. If people consistently churn after week two, your product is failing to keep them engaged once initial novelty wears off. Own the retention problem completely—your job isn't to wish for more disciplined customers, it's to build a system that actually changes behavior for real human beings.
2. **Motivational push notifications are a weak hypothesis.** Motivation is temporary and notifications are easy to ignore or mute. Week-two drop-off usually happens because the daily habit loop has too much friction, early goals are too ambitious, users don't feel tangible progress, or there's no meaningful identity/community reinforcement. Don't spend a month building a feature based on a hunch.
3. **Don't confuse reckless burnout with grit.** High standards and intensity only compound when you're running in the right direction. Driving a six-person team into a brutal crunch month to ship an unvalidated guess will destroy morale, introduce technical debt, and leave you with the same week-two churn—plus an exhausted team.

**What to do over the next two weeks instead:**
- Talk directly to 15–20 users who churned around days 10–14 and ask what happened the first day they skipped.
- Look at your cohort data to see what retained week-4 users did differently in week one.
- Run small, fast experiments targeting the real drop-off point (e.g., shrinking the initial habit, improving recovery after a missed day, showing clearer progress, or testing lightweight accountability) before committing heavy engineering time.

Direct your team's intensity toward finding the truth about retention first, then sprint on what actually moves the number.
