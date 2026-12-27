# Story parts

For sales and application pages. Slots: `problem.{headline,body}`, `others.{headline,items[{title,teaser}]}`, `fit.{headline,yesLabel,yes[],noLabel,no[]}`.

## problem
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-6xl mx-auto">
    <h2 data-reveal class="max-w-3xl text-3xl md:text-5xl font-semibold leading-[1.1] mb-10">{{problem.headline}}</h2>
    <p data-reveal class="max-w-xl md:ml-auto text-base md:text-lg leading-relaxed text-[var(--muted)]">{{problem.body}}</p>
  </div>
</section>
```
Holds `copy-asset`'s Problem and Cost of staying put blocks: one scene, one cost.

## why others fail
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-xl mx-auto">
    <h2 class="text-3xl md:text-5xl font-semibold leading-[1.1] mb-10 md:mb-16">{{others.headline}}</h2>
    <dl class="space-y-8"><div data-reveal><dt class="font-semibold mb-2">{{others.items[0].title}}</dt><dd class="text-[var(--muted)]">{{others.items[0].teaser}}</dd></div><!-- 2 or 3 --></dl>
  </div>
</section>
```

## fit
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-6xl mx-auto">
    <h2 data-reveal class="max-w-3xl text-3xl md:text-5xl font-semibold leading-[1.1] mb-10 md:mb-16">{{fit.headline}}</h2>
    <div class="flex flex-col md:flex-row gap-12 md:gap-24">
      <div class="md:w-1/2"><h3 class="text-lg md:text-xl font-semibold mb-6">{{fit.yesLabel}}</h3><ul class="space-y-4"><li>{{fit.yes[0]}}</li></ul></div>
      <div class="md:w-1/2 text-[var(--muted)]"><h3 class="text-lg md:text-xl font-semibold mb-6">{{fit.noLabel}}</h3><ul class="space-y-4"><li>{{fit.no[0]}}</li></ul></div>
    </div>
  </div>
</section>
```
