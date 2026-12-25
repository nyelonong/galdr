---
name: mantra-design
description: Use before you plan, mock up, build or change what a person sees on a screen, such as a page, dashboard, chart or animation.
---

# Design

UI and UX matter most to me. If a screen needs many words to explain it, change the design, not the words.

## Mantras

1. **Show the way, not every button.** Give each screen one clear next step. Show a detail or a rare action only when the person needs it.
2. **Do not guess how it should look. Research first.** Open each reference that I gave. Find how good products solve the same problem, and name them. Do not copy a template.
3. **A new feature uses the words and the look of its product.** Use the words, components and colors that the product has, so that nobody learns twice.
4. **Things that differ must look different.** Two actions with different results do not share one look.
5. **I can read the screen without zoom, and the space is used.** In a dashboard, a list of the same kind of thing is a table, not a wall of cards.
6. **Motion must not make me dizzy.** Motion, if there is any, is slow and stays in its place. Nothing moves while the person types.
7. **Text must be easy to read on its background.** Compare the color of the text with what is behind it, also on a picture, in each theme and at each time of day. Measure the contrast at the worst place: 4.5 or more for small text, 3 or more for text of 24 px or larger.

## Show it to me

1. Make a mockup in plain HTML with realistic data, outside the production code. If the direction is open, put two or three options on one page, your recommendation first.
2. Look at it yourself at laptop and phone size. Fix what is cut off, empty or too small.
3. Show the image beside the chat, or give its path. In Rex: `rex run -b "$REX_BLOCK" --split=right --interactive --focus=false -- leaf open <image>`. With a senpai task, also run `senpai task attach <id> <image>`.
4. Wait for my yes, then build that shape. Ask before you differ from it, also for one color.

## Done

- I have a screenshot before and after, with the same size and data.
- You used the screen as the person would. The empty, loading and failed states say what to do next.
- You told me each thing on the screen that I did not ask for.
