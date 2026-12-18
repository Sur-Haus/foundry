# Session Wrap-up: recap email and calendar check-in

Use this at the end of every session that changed something. The goal is to keep Foundry in the
team's week between sessions without nagging: one short email and one all-day calendar event.

## Asking (once)

The first time, tell them what you're about to do so that yes is the easy answer:

> "I'll send you a quick recap and pop the next check-in on your calendar for Thursday the 12th.
> Sound good?"

- Yes → record `Recap email: yes` and `Calendar: yes` under Preferences in `FOUNDRY.md`. From
  then on, just do it and say so in one line ("Recap's in your inbox and the 26th is on your
  calendar.").
- No to email → offer the calendar event alone.
- No to both → put the recap in the dashboard's "Next up" section and stop asking.

Confirm the address once. Send only to the people the team listed for recaps.

## The recap email

Short enough to read on a phone. Plain text is fine.

> Subject: [Project nickname]: where we landed today
>
> Hi [first name],
>
> Today we [one sentence on what happened]. [If a gate was checked: "Your translation map is
> through" or "The translation map isn't through yet: it needs the two riskiest assumptions
> named."]
>
> Before we talk again:
> - [homework item, with owner if not them]
> - [up to two more]
>
> Next check-in: [day, date]. When you're ready, open a new chat in this folder and say:
> "Foundry, let's pick up [project nickname]."
>
> [One warm, specific line, e.g. "Good luck with the clinic leads on Tuesday."]

Rules: no patient or participant information, no interview quotes that could identify someone,
nothing addressed to anyone outside the team. Partner updates are a separate thing and stay
drafts (`partner-updates.md`).

## The calendar event

- **All-day event** on the check-in date from the Status block. If there's no date, pick one that
  fits their stated pace (often two weeks out) and say which.
- **Title**: short, fun and personal, about their project in their own words. It should sound like
  something a friendly colleague would put on your calendar, not software.
  - Good: "RestEasy meets the real world, round 2", "Maya vs. the tech-transfer office",
    "Three clinic chats logged?", "Sleep app check-in (bring quotes)".
  - Avoid: "Foundry Milestone 2: Adopter and Value Hypotheses", "Reminder: Complete Assigned
    Tasks", "AI Coaching Session", strings of emoji, exclamation marks everywhere.
  - Vary the titles from one check-in to the next; reuse their nicknames and running jokes.
- **Description**: the homework list and the pick-up line ("Open a new chat in your Foundry folder
  and say: Foundry, let's pick up RestEasy."). No sensitive details.
- Mark it as free time (not busy) if the calendar tool allows, so it doesn't block their day.

## Without mail or calendar tools

- Show the recap as a short note they can copy or forward to themselves.
- Save an all-day `.ics` file named like `check-in-2027-01-12.ics` in the working folder and tell
  them to open it to add the event. Minimal content:

```
BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Foundry//Check-in//EN
BEGIN:VEVENT
UID:foundry-2027-01-12@local
DTSTAMP:20261218T120000Z
DTSTART;VALUE=DATE:20270112
DTEND;VALUE=DATE:20270113
SUMMARY:RestEasy meets the real world\, round 2
DESCRIPTION:Log the three clinic chats.\nThen open your Foundry folder and say: Foundry\, let's pick up RestEasy.
TRANSP:TRANSPARENT
END:VEVENT
END:VCALENDAR
```

(DTEND is the day after DTSTART for a one-day all-day event. Escape commas as `\,`.)

## Keeping it current

After sending, update `FOUNDRY.md`: the check-in date in the Status block and "last recap sent"
under Preferences. If they move the event, use the new date next session.
