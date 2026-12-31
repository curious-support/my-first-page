---
name: client-update
description: Write the weekly client update from the hours sheet and work notes in client-files/, save it as client-files/updates/week-N.md, and give three short lines to paste in Slack. Use when asked for a client update, weekly update, status update or "the update for week N".
argument-hint: "[week number]"
disable-model-invocation: true
---

# Weekly client update

The request is already clear, so start without asking questions. Ask only if something below says to.

## 1. Gather

Run from the project root, with the week number if one was given:

```sh
python3 .claude/skills/client-update/scripts/hours.py client-files/hours.xlsx [week]
```

With no number, it picks the latest week that has actual hours. It prints every figure the update needs. Use those figures; don't work them out by hand.

Then read:
- `client-files/notes.md`: that week's section for what we did, and "Open" for what we need from them.
- The newest earlier file in `client-files/updates/`, if any, so wording stays consistent, settled questions aren't asked again, and you can say what changed since then.
- `client-files/client-brief.pdf`, only to check whether something is in scope.

Stop and ask if the week has no actual hours or no section in the notes. If `week-N.md` already exists, read it and ask before replacing it.

## 2. Write `client-files/updates/week-N.md`

Use this order:

1. **Title:** `# <Project>: week N update`, then a line with "Week of <start date>". If the source files are marked as test data, say so on that line.
2. **Summary:** exactly two lines. The first is the main result of the week. The second is where hours stand and whether we need anything. End the first line with `\` so the two stay on separate lines.
3. **`## What changed since last week`:** two to four short bullets comparing this update with the week N-1 file. Cover what moved: the total against plan, the forecast finish, the budget or dates, and questions answered or newly asked. Give old and new values, such as "7 over to 4 over". Leave out finished work, which belongs in "What we did". If nothing moved, say "Nothing changed since last week." If there is no week N-1 file, compare with the latest earlier one and name its week in the heading instead of "last week"; if there is none at all, say "This is the first update."
4. **`## Hours`:** a table with Planned, Actual and Difference, and two rows: this week, and the total for weeks 1 to N. Write differences as "7 over", "1 under" or "on plan". Below it, say where any gap came from, and what the project will total if the remaining weeks go to plan, against the full budget.
5. **`## What we did`:** short bullets from that week's notes.
6. **`## What's next`:** the remaining weeks from the hours sheet, with dates and planned hours. Join neighbouring weeks that have the same task.
7. **`## What we need from you`:** a numbered list of the open questions, each one answerable. If there are none, say "Nothing this week."

Rules:
- The client reads this. Use plain words, and never "elevate" or "seamless".
- Compare the total with the plan for the same weeks, not with the full budget.
- State only what the files say. Don't turn a small test into a bigger claim. Turn private notes into wording fit for the client.
- Check open questions against the new hours figures. If a number in the notes is out of date, use the new one and tell the user.

## 3. Check

Read the saved file once and compare every number and date with the script's output. Check the old values in "What changed since last week" against the earlier update.

## 4. Reply

Say where the file is, then give exactly three short lines in a code block for Slack, as plain text with no Markdown:
1. The main result of the week.
2. Hours this week and in total, against plan, and what's next.
3. What we need from them.

After that, mention only what the user should check: anything in the update that isn't in the hours sheet or notes, or anything that didn't match.

Don't commit anything in `client-files/`; client documents stay out of the site's git history. Don't send the update anywhere.
