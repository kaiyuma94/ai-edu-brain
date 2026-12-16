---
type: dashboard
summary: "All open to-dos in the vault, sorted into Today, This week and Later (by project). Needs the Tasks plugin."
created: 2026-12-15
updated: 2026-12-15
---
# To-dos

## Today

```tasks
not done
(due before tomorrow) OR (scheduled before tomorrow) OR (tags include #quick)
path does not include raw/
path does not include templates/
path does not include archive/
path does not include Constructive realignment
sort by due
```

## This week

```tasks
not done
due after today
due before in 8 days
NOT (scheduled before tomorrow)
tags do not include #quick
path does not include raw/
path does not include templates/
path does not include archive/
path does not include Constructive realignment
sort by due
```

## Later, by project

```tasks
not done
(no due date) OR (due after in 7 days)
NOT (scheduled before tomorrow)
tags do not include #quick
path does not include raw/
path does not include templates/
path does not include archive/
path does not include Constructive realignment
group by folder
sort by due
```

## Done in the last 7 days

```tasks
done after 7 days ago
path does not include raw/
path does not include templates/
path does not include archive/
path does not include Constructive realignment
sort by done reverse
```



> [!warning] Seeing code blocks instead of lists?
> The **Tasks** plugin is not on yet. Settings → Community plugins → Browse → search "Tasks" → Install → Enable. If Obsidian says community plugins are restricted, click *Turn on community plugins* first.

> [!tip] How to add a to-do
> - **Quick:** write it in [[To-do inbox]], or anywhere with the *Tasks: Create or edit task* command (give it a hotkey).
> - **Where it comes up:** a checkbox in the meeting note or project hub, e.g. `- [ ] Send the draft to the programme director 📅 2026-12-19`.
> - **Today** = a deadline (📅 due) that has arrived, a day you planned it for (⏳ scheduled), or tagged `#quick` (little work, just do it).
> - **Later** = everything else, grouped by folder: each project folder on its own, meeting to-dos under `meetings/` (the meeting name shows next to each).
> - Tick items off right here; the checkbox in the original note is ticked too.
