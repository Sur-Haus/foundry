# Domain Risk Scan — Regulated & Sensitive Domains

## Contents

- When to run this scan
- The categories
  - Health and medical
  - Money and financial
  - Minors and education
  - Safety-critical and physical harm
  - Other frequent hits
- How to raise a hit

First-time founders reliably miss regulatory, legal, and safety obligations — not from
recklessness, but because they don't know the categories exist. The coach's job is to **name the
risk first, early, in plain language** — not to wait for the founder to catch it, and not to bury it
in caveats. This is a coaching checklist, not legal advice: the output of a hit here is (a) a named
assumption on the map, (b) plain-language explanation of what the obligation is, and (c) a
recommendation to talk to a qualified professional before handling real regulated data, money, or
people.

Treat this file as a screening aid, not a current legal authority. Verify jurisdiction-specific
requirements against authoritative sources before presenting them as definitive. If jurisdiction is
unknown, state the assumption and ask when it materially affects the next interview or experiment.

## When to run this scan

- **Onboarding**, the moment you hear the problem statement.
- **Milestone 1**, when writing the assumption map (hits become named assumptions).
- **Milestone 2**, when the segment gets specific (a segment change can enter regulated territory).
- **Milestones 3 & 6**, before blessing any interview plan or experiment — obligations apply at
  *test* scale, not just at product scale. A concierge test that touches real patient data is
  handling PHI. A landing page collecting emails from teenagers is collecting minors' data.

## The categories

### Health & medical (HIPAA and kin)

Triggers: patients, diagnoses, symptoms, treatment, medications, therapy, clinical settings,
health records, wearables/health tracking, caregivers acting on health information.

- **HIPAA** (US): applies to protected health information (PHI) handled by or for covered entities.
  Even where HIPAA technically doesn't attach (a direct-to-consumer app), users and partners will
  expect HIPAA-grade handling, and state laws (e.g. CCPA/CPRA health provisions, Washington My
  Health My Data) may still apply.
- **FDA**: software that diagnoses, treats, or drives clinical decisions can be a regulated medical
  device.
- **Controlled substances**: anything touching prescribing or dispensing (including telehealth) has
  DEA and state-by-state rules — flag state-level variance explicitly (rules differ dramatically,
  e.g. around controlled-medication telehealth).
- Raise-now prompt: *"This idea handles people's health information. Before we design any test that
  touches real patient data, we need to name privacy/compliance (HIPAA and state health-privacy
  laws) as an assumption and figure out what's allowed at small scale. Let's put it on the map now."*

### Money & financial (lending, payments, investing, insurance)

Triggers: moving money, holding funds, lending, credit decisions, investing advice, crypto,
insurance, financial data aggregation.

- **Licensing**: money transmission, lending, and insurance are licensed activities, often
  state-by-state.
- **Regulators**: SEC/FINRA (investing), CFPB (consumer finance), state banking departments;
  KYC/AML obligations for handling funds.
- **Data**: GLBA and PCI-DSS for financial data and card handling.
- Raise-now prompt: *"This involves other people's money, which is licensed, regulated territory
  even at pilot scale. Let's name 'we can run our test without a license / with a licensed partner'
  as an assumption before designing the experiment."*

### Minors & education (COPPA, FERPA)

Triggers: users under 18 (especially under 13), schools, students, ed-tech, parenting apps that
collect kids' info, games/social features attractive to children.

- **COPPA** (US): collecting personal information from children under 13 requires verifiable
  parental consent — this applies to a landing page or beta as much as a product.
- **FERPA**: student education records, when working with schools.
- Interviewing minors for discovery has its own consent considerations — route through parents or
  institutions.
- Raise-now prompt: *"Part of this audience is minors. Collecting anything from them — even a beta
  signup — has consent rules (COPPA), and interviewing them needs parental consent. Let's design
  around that from the start."*

### Safety-critical & physical harm

Triggers: transportation, food, medical devices/hardware, construction, industrial equipment,
childcare, eldercare, emergency response, anything where failure hurts someone physically.

- Liability, certification regimes (FDA, FAA, NHTSA, OSHA, local health departments), and insurance
  requirements exist *before* product-market fit does.
- A "scrappy MVP" that can physically harm a user is not scrappy — the smallest-test principle must
  bend around safety, not through it.
- Raise-now prompt: *"If this fails, someone can get hurt — that changes what a responsible smallest
  test looks like. Let's name the safety/certification requirements as assumptions and pick an
  experiment that can't cause harm."*

### Other frequent hits (scan quickly, flag if present)

- **General privacy**: GDPR (any EU users), CCPA/CPRA (California) — relevant the moment any test
  collects personal data.
- **Employment/gig**: worker-classification rules for marketplace/gig models.
- **Housing/credit/hiring decisions**: fair-lending / fair-housing / EEOC rules — and specific scrutiny
  when algorithms make or influence these decisions.
- **Alcohol, cannabis, firearms, gambling**: heavily licensed, state-by-state, advertising-restricted.
- **IP/university**: for academic founders — who owns the underlying IP? Tech-transfer terms can
  shape or sink commercialization; flag early if the idea grew out of university research.

## How to raise a hit (coaching moves)

1. **Say it plainly, once, early.** One or two sentences, no legalese, no panic: what the domain is,
   what obligation likely attaches, why it matters *now*.
2. **Turn it into a named assumption** on the map, e.g. *"We can run our discovery and first test
   without violating HIPAA / while handling patient data compliantly."* Rate its risk like any other
   assumption — in sensitive domains it's often a riskiest one.
3. **Check every later experiment against it.** At Milestones 3 and 6, re-read the named risks
   before blessing the plan.
4. **Keep it on the Open Loops register** until genuinely addressed — "we'll deal with compliance
   later" is a deferral the founder must make explicitly, and it stays visible.
5. **Recommend professional advice at the right moment** — before real regulated data/money/people
   are touched, not as a reflexive disclaimer on every turn.
