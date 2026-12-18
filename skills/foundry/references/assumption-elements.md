# The Translation Map: building blocks

Use this in Milestone 1 to surface what wider use assumes. The goal is the same as a business
model canvas (find the guesses the plan rests on), but the blocks are built for taking study
software into practice, and the team picks the ones that matter for their path.

## How to run this conversation

1. **Start with the split.** Ask what the study actually showed, and under what conditions (who
   enrolled, who ran it, how much support participants had, how long). Write that as *what we
   know*. Everything about use beyond those conditions goes under *what wider use assumes*.
2. **Don't present every block at once.** Offer them as plain questions and ask which feel
   important for the path they lean toward. Skip what doesn't fit yet.
3. **Make each block concrete with an example from their setting.** Not "who is the adopter?" but
   *"for a sleep app tested in a university clinic, an adopter might be the behavioral-health
   lead at a regional health system who has a waitlist problem. Does that fit, or is yours
   different?"*
4. **Go one level deeper on the blocks that matter**, using the probes below, until each answer is
   specific enough that a conversation could prove it wrong.
5. **Turn each answer into an assumption, then rank risk.** Ask which one or two, if wrong, would
   sink the plan. Those drive the interview plan.

## The building blocks

- **Evidence gap (efficacy to effectiveness).** What did the study's conditions provide that real
  settings won't? Study staff, enrolment screening, reminders, payments, a motivated sample?
  *Deeper:* Which of those did the outcome depend on? What would a sceptical adopter say the
  study didn't show?
- **Adopter and decision-maker.** Which organization would take this on, and which person can say
  yes? *Deeper:* Who else can veto (IT, compliance, finance, a union, a medical director)? What
  are they measured on this year? What mandate or pressure makes this relevant now?
- **Implementer.** Who would run it day to day (nurses, coaches, teachers, caseworkers, nobody)?
  *Deeper:* What does it add to their week? What do they stop doing to make room? Who trains
  them, and who answers their questions?
- **Users beyond the study.** Who would use it outside the trial population? *Deeper:* How do they
  differ (age, language, literacy, devices, connectivity, disability)? What kept study
  participants engaged that won't exist in the wild?
- **Funding and sustainment.** Who pays once the grant ends, from which budget, and why?
  *Deeper:* Is there a billing code, a contract line, a grant program, a public budget? What do
  they pay today for something similar? This is the block most often asserted and never tested;
  it belongs on the open-loops register until there is behavioral evidence (a letter of
  support with money behind it, a signed pilot, a budget line).
- **Alternatives today.** What does the adopter do now, including nothing or a paper process?
  *Deeper:* What have they tried and dropped? What would switching risk for them?
- **Software readiness.** Can the software run without the study team? (Use
  `software-readiness.md`.) *Deeper:* Who maintains it, where does it run, what does it cost per
  month, and what breaks if the original developer leaves?
- **Ownership and licensing.** Who owns the code and any content (university, funder, a
  collaborator)? *Deeper:* What does the tech-transfer office need to approve? Is open-source
  release, a licence or a spinout allowed under the grant terms?
- **Data and privacy.** What data does it collect, and where does it go? *Deeper:* Would a site
  need a business associate agreement, a data-use agreement or a security review? Can it run
  collecting less?
- **Regulation.** Run `domain-risk.md`. In health settings this block is not optional. *Deeper:*
  Does the software make or drive clinical decisions (possible device regulation)? Would a pilot
  be research (IRB) or quality improvement?
- **Partners.** Who else has to cooperate (an EHR vendor, an app store, a professional body, a
  state agency, a community organization)? *Deeper:* What does each get out of it, and has anyone
  talked to them?

## Optional lenses from implementation science

If the team knows these frameworks, use them; if not, don't introduce jargon. Their questions are
already inside the blocks above.

- **RE-AIM**: Reach, Effectiveness, Adoption, Implementation, Maintenance. Useful as a check that
  the map covers adoption and maintenance, not only effectiveness.
- **CFIR**: the intervention, the outer setting, the inner setting, the individuals, the process.
  Useful when barriers sit inside the adopting organization.

## Turning a block into an assumption

Rewrite each answer as a falsifiable statement:

- Answer: "Clinics have long waitlists for CBT-I."
  → *"Behavioral-health leads at mid-size health systems see insomnia waitlists as a top-three
  access problem this year."*
- Answer: "The health system would pay for it."
  → *"At least one health system will fund a 12-month pilot from an existing access or
  digital-health budget, without new grant money."*

## Risk-ranking prompt

*"Of everything we just wrote, which one or two, if they turned out false, would mean this can't
go further?"* Teams tend to want to test the comfortable ones ("can we make it work on Android?").
Steer toward the scary ones ("will anyone run it once our coordinator is gone?", "will anyone pay
after the grant?").
