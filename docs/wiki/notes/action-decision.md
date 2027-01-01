# The decision is its own step

An [extractor](extractor-contract.md) says what exists. The person says what they want. A third part, which talks to nobody,
makes a plan from both.

cobalt does this in one function, `match-action.js`. It chooses:

- **what to make**: video, video without sound, only sound, photo, GIF, or a choice for the person;
- **what work it needs**: nothing, a new container, joining, removing a stream, or a new codec;
- **who does it**. A desktop program does not need this part.

For Mesu the plan can be a tagged union:

| Plan | When |
| --- | --- |
| save one file | a format with picture and sound, a photo, or only sound |
| join two files | video and sound are separate |
| collect fragments | HLS or DASH |
| ask the person | the post has several files |
| refuse, with a reason | DRM, live, or a codec that nobody can change |

It is a pure function, so a table of cases tests all of it. New work of a site stays out of the download code. Prefer the plan
with the least work: [a new codec](containers-and-merging.md) costs the most and loses quality.
