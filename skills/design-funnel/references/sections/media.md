# Media and interactive parts

Slots: `video.{headline,subhead,runtime,embed,cta}`, `calendar.{headline,subhead,embed}`, `episodes.{headline,items[{title,takeaway,runtime,embed}]}`, `quiz.{questions[{question,options[]}],back}`, `result.{headline,body,cta}`.

## video
```html
<section class="px-6 py-24">
  <div class="max-w-6xl mx-auto flex flex-col md:flex-row gap-12 md:gap-16 md:items-center">
    <div class="md:w-5/12">
      <h1 data-reveal class="text-4xl md:text-5xl font-semibold tracking-tight leading-[1.05] mb-6">{{video.headline}}</h1>
      <p data-reveal style="--i:1" class="text-base md:text-lg text-[var(--muted)] mb-10">{{video.subhead}}</p>
      <a data-cta="primary" href="[CTA_LINK]" class="inline-block w-full md:w-auto text-center bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold">{{video.cta}}</a>
    </div>
    <div data-reveal style="--i:2" class="w-full md:w-7/12 aspect-video bg-[var(--surface)] rounded-[var(--radius)] flex items-center justify-center text-[var(--muted)]">{{video.embed}} {{video.runtime}}</div>
  </div>
</section>
```
Bridge and replay pages use this. `video.embed` is `[VIDEO_URL]` until given. No autoplay. The picture, headline and button all show on the first screen, in any layout.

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
