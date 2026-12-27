# Media and interactive parts

Slots: `video.{headline,subhead,runtime,embed,cta,reassurance}`, `calendar.{headline,subhead,embed}`, `episodes.{headline,items[{title,takeaway,runtime,embed,cta}]}`, `quiz.{promise,questions[{question,options[]}],progress,back,emailHeadline}`, `result.items[{headline,body}]`, `result.cta`.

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
Bridge and replay pages use this. `video.embed` is `[VIDEO_URL]` until given. `video.reassurance` is one optional small line under the button. No autoplay. The picture, headline and button all show on the first screen, in any layout.

## calendar
```html
<section class="px-6 py-24">
  <div class="max-w-6xl mx-auto flex flex-col md:flex-row gap-12 md:gap-24">
    <div class="md:w-1/3"><h1 data-reveal class="text-4xl font-semibold tracking-tight leading-[1.05] mb-6">{{calendar.headline}}</h1><p class="text-[var(--muted)]">{{calendar.subhead}}</p></div>
    <div class="md:w-2/3 min-h-[560px] bg-[var(--surface)] rounded-[var(--radius)] flex items-center justify-center text-[var(--muted)]">{{calendar.embed}}</div>
  </div>
</section>
```

## episodes
Use the video part for the open episode. The H1 is `episodes.items[n].title`, the subhead is its `takeaway`. Its `cta` is the button in the video part and in the final CTA. It opens the next episode. In the last one it opens the sales page or calendar. `episodes.headline` is the H2 of the list. Under it, a plain list of the episodes. Mark the open one with `aria-current="true"`.

## quiz
One question per screen. The question is the `<h1>`. On the first one, `quiz.promise` is a line above it that says what the visitor gets. Answers are full-width `<button>`s at least 56px tall. A click moves on, with the page-change fade. Show progress as "2 of 5" in text (`quiz.progress`, the script fills in the numbers), and a `quiz.back` link (`py-3`). Ask for the email after the last question and before the result, with `quiz.emailHeadline` as the `<h1>` (one `<h1>` element, the script changes its text at each step): it says what the visitor will get. 3 to 7 questions. The result card (the custom part) sits beside the question, under it on a phone, and fills in with each answer.

**result:** write 2 to 4 results in `result.items`. The answers pick one, and only that one shows. Each has a headline that names their answer (the `<h1>`), one line of advice, and the same button, `result.cta`. Never invent a score or a benchmark.
