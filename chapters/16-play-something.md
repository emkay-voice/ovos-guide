# 16. Play something

"Play something nice." Four words, and hardly any information. Is it music or an audiobook? From
where? On which speaker? And what is nice?

## Who does what

OVOS splits the job in three, and calls the whole thing **OCP**, for *common playback*:

1. **A pipeline plugin** notices that this is about playing something. It is early in the list from chapter 3, so
   "play Yesterday" doesn't end up in a calendar.
2. **Providers** are asked what they have. Each one knows a place, such as a radio directory, a music server or
   a folder on the disk. They answer with suggestions and how well each fits.
3. **A player** plays the best one.

The splitting is what makes the rest easy. "Pause", "next" and "louder" are the same whatever is playing,
so nobody writes them twice.

<!-- spec: ocp-1.md#2 -->
In the specification there is just *one* player per conversation. It may hide several programs, but
"stop the music" has only one thing it can mean.

## A provider

To give OVOS a new place to find music, there is one method to write:

<!-- about: ovos-plugin-manager/ovos_plugin_manager/templates/media_provider.py#MediaProvider -->
```python
class MyShelf(MediaProvider):
    name = "my-shelf"

    def search(self, signals, lang="en-us", **kwargs):
        ...            # return a list of releases, or [] if there is nothing here
```

`signals` is what could be worked out from the sentence: a title, an artist, a kind. Return what you
have and be honest about how well it fits. As with common query, the one who exaggerates spoils it for
the rest.

It used to be done with skills, and you will still find those. Providers are the way it is
going, since knowing where music is has nothing to do with talking.

## "Play radio"

Here is a small question that took me longer than it should have. What does "play radio" mean, when you don't say
which one?

A search gives you a thousand stations and picks one. That is never right. What you mean is *my* radio, the
one that is always on in your kitchen. No cleverness finds that out. You have to have been asked once.

So Emkay has a provider that does nothing else. It holds your stations, and answers when you
didn't say which. Sometimes the best algorithm is a list with three lines in it.

## Moving ground

The player itself is being replaced. Ordinary installations use the older audio service. The new one,
`ovos-media`, is something you switch on yourself for now. Providers are meant for the new way of doing things, so check
[the manual](https://openvoiceos.github.io/beta-technical-manual/ovos-media/) before you build on either.

## Look it up

[The media stage](https://openvoiceos.github.io/beta-technical-manual/ocp-pipeline/) · [ovos-media](https://openvoiceos.github.io/beta-technical-manual/ovos-media/) · [media plugins](https://openvoiceos.github.io/beta-technical-manual/media-plugins/) ·
[my radio](https://github.com/emkay-voice/ovos-media-provider-my-radio) · [OVOS-OCP-1](https://github.com/OpenVoiceOS/architecture/blob/dev/ocp-1.md)
