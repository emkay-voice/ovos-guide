# 7. Remembering and waiting

Tea takes time. So far the skill only talks about it. In this chapter it learns to wait, and to remember.

<!-- code: guide:examples/tea/ovos_skill_tea/__init__.py#TeaSkill.brew -->
```python
def brew(self, kind):
    minutes = self.settings.get("minutes", 4)
    self.settings["ready_at"] = time.time() + minutes * 60
    self.settings.store()
    self.schedule_event(self.handle_done, minutes * 60,
                        data={"kind": kind}, name="tea")
    self.speak_dialog("brewing", {"kind": kind, "minutes": minutes})
```

There are three things in here.

## Settings

`self.settings` is a dictionary that survives a restart. It is a JSON file of the skill's own, and
you use it for two different things:

- **what the user has chosen**: `self.settings.get("minutes", 4)`. Always give a default, because
  the first time there is nothing in it.
- **what the skill wants to remember**: `self.settings["ready_at"] = …`, followed by
  `self.settings.store()`.

For anything bigger than a few values, the skill has a folder too, `self.file_system`.

Users don't edit JSON files. Describe the settings in a `settingsmeta.json`, and a control panel can
make a page of them.

## Clocks

`schedule_event` asks OVOS' **scheduler** to call a method later:

```python
self.schedule_event(self.handle_done, minutes * 60, data={"kind": kind}, name="tea")
```

Why not just sleep for four minutes? Because then the skill would be standing there with your
sentence in its hands for four minutes. And if the power went, the tea would be forgotten. The
scheduler writes the appointment on disk, and the call comes as a message on the bus like everything else.

The `name` matters more than it looks. Make a new pot while the first is brewing, and with the
same name the new appointment takes the old one's place. It is also how you cancel:
`self.cancel_scheduled_event("tea")`.

> **The ground moved here.** Underneath, there is an older scheduler and a new one that follows
> OVOS-SCHEDULER-1. `schedule_event` uses whichever your OVOS has. That is the good thing about calling the
> skill's own methods and not sending the messages yourself: somebody else follows along for you.

When the time is up:

<!-- code: guide:examples/tea/ovos_skill_tea/__init__.py#TeaSkill.handle_done -->
```python
def handle_done(self, message):
    """The scheduler calls: the tea is ready."""
    cups = self.settings.get("cups", 0) + 1
    self.settings["cups"] = cups
    self.settings.store()
    self.speak_dialog("done", {"kind": message.data["kind"]})
```

This is an odd moment. Nobody has said anything, and the assistant speaks up on its own. Be careful with that
power. A voice in the room can't be scrolled past. Speak unasked when somebody asked for it earlier, and
otherwise not.

## Is it ready?

Now the intent from chapter 5 can give a proper answer:

<!-- code: guide:examples/tea/ovos_skill_tea/__init__.py#TeaSkill.handle_ready -->
```python
@intent_handler("ready.intent")
def handle_ready(self, message):
    """"Is the tea ready?" """
    left = self.settings.get("ready_at", 0) - time.time()
    if left > 0:
        self.speak_dialog("wait", {"minutes": max(1, round(left / 60))})
    else:
        self.speak_dialog("no_tea")
```

It never asks the scheduler. The skill wrote down when the tea would be ready, and it can
do the sum itself. Keep your own facts, and use the clock only to be woken.

## Look it up

[Skill settings](https://openvoiceos.github.io/beta-technical-manual/skill-settings/) · [settings pages](https://openvoiceos.github.io/beta-technical-manual/skill-settings-meta/) · [files](https://openvoiceos.github.io/beta-technical-manual/skill-filesystem/) ·
[the scheduler](https://openvoiceos.github.io/beta-technical-manual/scheduler-service/) · [reminders that survive a restart](https://openvoiceos.github.io/beta-technical-manual/recipe-reminder-persistence/)
