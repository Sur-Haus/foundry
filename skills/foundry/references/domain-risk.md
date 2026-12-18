# Domain Risk Scan for Research Software

## Contents

- When to run this scan
- The categories
  - Health and clinical use
  - Research versus practice
  - Data and privacy
  - Public sector and procurement
  - Minors and education
  - University and funder terms
  - Safety and duty of care
  - Other hits
- How to raise a hit

Research teams usually know their study's ethics rules well and the rules of deployment much less
well. Your job is to **name the risk first, early, in plain language**: not to wait for the team
to catch it, and not to bury it in caveats. This is a coaching checklist, not legal advice. A hit
produces (a) a named assumption on the map, (b) a plain explanation of what likely applies, and
(c) a pointer to the right office (IRB, tech transfer, privacy officer, counsel, the adopter's
security team) before real patients, data or money are involved.

Treat this file as a screening aid, not a current legal authority. Verify jurisdiction-specific
and current requirements against authoritative sources before presenting them as definitive. If
the jurisdiction is unknown, state your assumption and ask when it materially affects the next
conversation or step.

## When to run this scan

- **First session**, as soon as you hear what the software does and where it might go.
- **Milestone 1**, when writing the translation map (hits become named assumptions).
- **Milestone 2**, when the adopter and users get specific; a new setting can bring new rules.
- **Milestones 3 and 6**, before blessing any conversation plan or next step. Obligations apply
  at pilot scale, not only at full rollout.

## The categories

### Health and clinical use

Triggers: patients, symptoms, diagnosis, treatment, medication, therapy content, clinicians acting
on its output, integration with health records.

- **Device regulation (US FDA).** Software that diagnoses, treats or drives clinical decisions can
  be a regulated medical device. Some general-wellness and low-risk tools fall under enforcement
  discretion, and some clinical decision support is excluded, but the lines are specific. A study
  done under an IRB does not settle this for wider use.
- **HIPAA.** Once a covered entity (a health system, a health plan) uses the software with patient
  information, the vendor or maintainer is usually a business associate, which means a business
  associate agreement and security expectations. State health-privacy laws can apply even when
  HIPAA doesn't.
- **Billing and reimbursement.** If the plan relies on billing codes (for example remote
  monitoring or digital therapeutic codes), that's a separate set of rules and a strong assumption
  to test.
- Raise-now prompt: *"Once this is used with patients outside the study, a couple of new rules
  likely apply: whether it counts as a medical device, and how patient data has to be handled.
  Let's put both on the map now so no pilot runs into them by surprise."*

### Research versus practice

Triggers: a pilot at a new site, "let's just try it in one clinic", collecting outcome data
during rollout.

- A pilot that collects data to answer a research question is usually research and needs IRB
  review. Routine quality improvement may not. Hybrid effectiveness-implementation trials are
  research. Teams should ask their IRB rather than decide alone.
- The Milestone 3–4 conversations themselves are usually discovery, not research, as long as
  they're about people's work and constraints and don't collect patient or participant
  information. If the team plans to publish from them, ask the IRB first.

### Data and privacy

Triggers: any personal data, especially health, location, voice or free-text journals.

- Data-use agreements with sites; de-identification rules; where data is hosted and who can see
  it.
- General privacy law: GDPR for any EU users, state laws such as CCPA/CPRA, and newer consumer
  health-data laws in some states.
- The cheapest fix is often to collect less. Ask what the step can run without.

### Public sector and procurement

Triggers: the VA or another federal agency, state or county agencies, public health departments,
public schools, a "public service" path.

- **Security authorization.** Federal systems typically need an authority to operate (ATO); cloud
  services for federal agencies often need FedRAMP. State agencies have their own security
  reviews. These take months and are a classic hidden blocker.
- **Accessibility.** Federal agencies must meet Section 508. State and local governments have web
  and mobile accessibility obligations under the ADA (a 2024 rule points to WCAG 2.1 AA; check
  current compliance dates).
- **Procurement.** Agencies can't simply start using software; there are purchasing rules,
  contract vehicles and sometimes competitive bidding. A free tool still often needs a security
  and legal review.
- Raise-now prompt: *"Agencies usually need a security review and an accessibility check before
  they can use new software, even free software, and those can take months. Let's name that as an
  assumption and find out early what this agency would need."*

### Minors and education

Triggers: users under 18, schools, school-based programs, parent-facing apps that collect
children's information.

- **COPPA** for children under 13 (verifiable parental consent). **FERPA** for student education
  records when working with schools. School districts often have their own data-privacy
  agreements.
- Discovery conversations should be with adults (teachers, counsellors, parents, administrators),
  not minors.

### University and funder terms

Triggers: any software built with grant money or by university staff, which is nearly all of it.

- **Ownership.** The university usually owns the code; the tech-transfer office decides about
  licences, open-source release or a spinout. Flag early; it can shape every path.
- **Grant terms.** Some funders have rules on licensing, data sharing or commercial use.
- **Conflicts of interest and outside activity.** If team members would be paid by an adopter or
  a company, their institution's conflict-of-interest and outside-activity rules apply.

### Safety and duty of care

Triggers: mental health, suicide or self-harm content, substance use, crisis situations,
medication, falls, anything where a missed signal could hurt someone.

- In the study, someone was probably watching (a coordinator, a clinician on call). Who watches
  once it's deployed? A crisis-response plan is part of readiness, not an extra.
- A "scrappy pilot" that could miss a safety signal isn't scrappy. The smallest step bends around
  safety, not through it.

### Other hits (scan quickly)

- **Payments**: if users or sites pay through the software, payment-processing and refund rules.
- **AI features**: if the software uses a language model or other AI to produce advice, adopters
  increasingly ask how it was evaluated and monitored; some states regulate AI in health and
  hiring decisions.
- **Hiring, housing, credit or benefits decisions**: anti-discrimination rules and extra scrutiny
  for algorithms.

## How to raise a hit

1. **Say it plainly, once, early.** One or two sentences, no legalese, no alarm: what applies, and
   why it matters now.
2. **Turn it into a named assumption**, e.g. *"We can run a one-clinic pilot as quality
   improvement without IRB review"* or *"The VA can authorize this app within six months."* Rank
   its risk like any other; in these settings it's often among the riskiest.
3. **Check every later step against it**, especially at Milestones 3 and 6.
4. **Keep it on the open-loops register** until genuinely addressed. "We'll deal with it later"
   is a deferral the team makes explicitly, and it stays visible.
5. **Point to the right office at the right moment**: the IRB, tech transfer, the privacy officer,
   counsel, or the adopter's security team, before real patients, data or money are touched.
