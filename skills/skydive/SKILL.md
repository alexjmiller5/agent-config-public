---
name: skydive
description: Use when a task needs clicks or typing in native Mac apps on the agent's own screen and you want to hand it to ChatGPT's Skydive launcher instead of driving the UI yourself - "have Skydive do it", "send this to Skydive", "screen-task", or any quick on-screen chore (open an app, change a setting, fill a native dialog). One task at a time per machine; the command waits in line, returns Skydive's answer, and closes Skydive. Not for browser pages (chrome-control) or anything a shell command can do.
---

# Skydive: hand a screen task to ChatGPT's launcher

`scripts/screen-task` types one task into the Skydive launcher, waits for
Skydive to finish, prints its answer as JSON and quits Skydive.

```bash
S=~/.claude/skills/skydive/scripts/screen-task
$S "In System Settings, turn on Dark Mode."
# {"status": "done", "text": "Dark Mode is on."}
```

| Status | Exit | Meaning | Do |
|---|---|---|---|
| `done` | 0 | Skydive finished; `text` is its result | verify the result yourself when it matters |
| `needs-input` | 10 | Skydive stopped with a question in `text` | answer it: rerun the same task with `--answer "..."` |
| `failed` | 1 | Skydive says it cannot be done; `text` is why | change the task or do it another way |
| `timeout` | 124 | no answer inside `--timeout`; `text` is the last thing seen | check the screen state before retrying: the work may be half done |
| `error` | 2 | the task never started (screen busy, launcher would not open) | read `text`; nothing was changed on screen |

## Writing the task

- One concrete outcome per call, named apps and exact values. Skydive sees
  the screen but knows nothing about your session.
- Every call already tells Skydive that it has approval for all clicks,
  typing and dialogs, that nobody is watching, and how to report back. Do
  not add your own approval text.
- Three things are off limits unless the task you were given names them:
  spending money, sending messages or email, deleting data. Lift one with
  `--allow spend`, `--allow messages` or `--allow delete` (repeatable), and
  only when your own instructions call for that action.
- Questions come back as `needs-input`. Each run is a new Skydive session,
  so answer by rerunning the whole task with `--answer "the answer"` (once
  per question asked so far). The screen keeps whatever Skydive already did.
- `--timeout <s>` (default 180) is how long Skydive may work. `--wait <s>`
  (default 600) is how long to wait in line when another agent has the
  screen.

## What it does to the machine

- **One task at a time.** A file lock in `$XDG_STATE_HOME/skydive/lock`
  (default `~/.local/state`) is held for the whole run and freed if the
  process dies. Later callers wait, then give up with `error` after `--wait`.
- **It restarts Skydive for every task** and quits it afterwards. Only a
  newly started Skydive gives its launcher the keyboard, and quitting is
  what closes it. Do not run this on a Mac where a person is using Skydive.
- It brings Skydive to the front, puts the task on the clipboard for a
  moment (restored after), and presses Return. Keys are sent only while
  Skydive is frontmost, so a missed key is dropped instead of landing in
  another app.
- Skydive streams the live screen to OpenAI while it works. Everything
  visible is included, other agents' windows too.
- Expect about 35 to 40 seconds for a small task, most of it the restart;
  the first task after a quiet spell can take a minute longer.

## Requirements

- ChatGPT desktop app signed in, Skydive set up once (open
  `codex://skydive`, finish its setup, grant it Accessibility and Screen
  Recording).
- The process that runs the script (see `mac-control`, "responsible
  process") needs Accessibility and Screen Recording.
- An unlocked console session. `--self-test` checks the prompt and reply
  parsing without touching the screen; `--debug` prints each read of
  Skydive's reply to stderr.

## How it reads the answer

Skydive shows its reply as a caption in a transparent overlay window with
no accessibility text. The script captures that one window and reads it
with the system text recognizer, looking for the `DONE:` / `NEED:` /
`FAIL:` line the prompt asks for, and waits until two reads agree because
the caption types itself out. Other windows are never captured.
