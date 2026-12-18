# Software Readiness

Study software is often built to run one study well: one team, one cohort, a coordinator on
hand, a grant paying the hosting bill. Before anyone outside the study relies on it, a few plain
questions need answers. Use this in Milestone 1 (to put readiness on the map as named
assumptions) and in Milestone 6 (before blessing any step that has the software run somewhere
new).

This is a conversation checklist, not an audit. Ask the questions that matter for the step at
hand, in plain words, and turn the uncertain ones into assumptions or open loops. Don't ask a
team to fix everything before a small test; ask whether the test can run safely as things are.

## The questions

1. **Who maintains it?** If the person who wrote it left tomorrow, could someone else fix a bug?
   Is the code in a repository the team controls? Is there documentation beyond the original
   author's memory?
2. **Where does it run, and who pays?** Hosting, app-store accounts, domains, third-party services
   and their monthly cost. Whose card or grant is it on, and when does that end?
3. **What does it depend on?** Study-only pieces such as a coordinator dashboard, manual data
   pulls, research-only accounts, a REDCap project, or a staff member who resets passwords.
4. **How is data handled?** What it collects, where it's stored, who can see it, how it's backed
   up, and whether it can be deleted on request. Does it collect anything it doesn't need?
5. **How secure is it?** Sign-in, encryption, updates to dependencies, and whether it has ever
   been through a security review. Adopters such as health systems and agencies will ask.
6. **Who supports users and staff?** When something goes wrong at a site at 9 p.m., who hears
   about it? What's the expected response time?
7. **Can it be set up for a new site?** Without code changes, or does every site need a
   developer? Branding, languages, configuration, onboarding staff.
8. **Accessibility.** Does it work with screen readers, larger text, and for users with limited
   literacy or connectivity? Public-sector adopters will need this.
9. **Safety monitoring.** If the software can surface risk (a crisis disclosure, a worrying
   reading), who sees it once the study team isn't watching?
10. **Who owns it, and may it be shared?** The university's tech-transfer office decides licences
    and release. Check before promising anything to an adopter.

## Turning answers into assumptions

- "Our developer is a grad student who graduates in June."
  → *"Someone other than the original developer can maintain the app by July."*
- "Hosting is on the grant."
  → *"A site or funder will cover about $400 a month of hosting after the grant ends in 2027."*

## When readiness is the real blocker

Sometimes the honest finding is that the software can't safely run elsewhere yet. That's a
result, not a failure. The smallest next step may be a hardening sprint, a handover to a
maintaining organization, or a rebuild of the core on sturdier ground, planned around what
adopters said they need. Say so plainly, and put it on the dashboard's path log.
