# Media and interactive parts

Slots: `video.{headline,runtime,embed,cta}`, `calendar.{headline,subhead,embed}`, `episodes.{headline,items[{title,takeaway,runtime,embed}]}`, `quiz.{questions[{question,options[]}],back}`, `result.{headline,body,cta}`.

## video
```html
<section class="px-6 py-24">
  <div class="max-w-6xl mx-auto">
    <h1 data-reveal class="max-w-3xl text-4xl md:text-6xl font-semibold tracking-tight leading-[1.05] mb-10">{{video.headline}}</h1>
    <div data-reveal class="aspect-video bg-[var(--surface)] rounded-[var(--radius)] flex items-center justify-center text-[var(--muted)]">{{video.embed}} {{video.runtime}}</div>
    <a data-cta="primary" href="[CTA_LINK]" class="inline-block w-full md:w-auto text-center mt-10 bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold">{{video.cta}}</a>
  </div>
</section>
```
Bridge and replay pages use this. `video.embed` is `[VIDEO_URL]` until given. No autoplay with sound.

## calendar
```html
<section class="px-6 py-24">
  <div class="max-w-6xl mx-auto flex flex-col md:flex-row gap-12 md:gap-24">
    <div class="md:w-1/3"><h1 class="text-4xl font-semibold leading-[1.05] mb-4">{{calendar.headline}}</h1><p class="text-[var(--muted)]">{{calendar.subhead}}</p></div>
    <div class="md:w-2/3 min-h-[560px] bg-[var(--surface)] rounded-[var(--radius)] flex items-center justify-center text-[var(--muted)]">{{calendar.embed}}</div>
  </div>
</section>
```

## episodes
Use the video part for the open episode, with `episodes.items[n]`. Under it, a plain list of the episodes. Mark the open one with `aria-current="true"`.

## quiz
One question per screen. The question is the `<h1>`. Answers are full-width `<button>`s at least 56px tall. A click moves on, with the page-change fade. Show progress as "2 of 5" in text, and a `quiz.back` link. Ask for the email after the last question and before the result, and say what the visitor will get. 3 to 7 questions.

**result:** one sentence that names their answer, one line of advice, one button. Never invent a score or a benchmark.
