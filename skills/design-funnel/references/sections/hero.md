# Hero and nav

Slots: `hero.headline`, `hero.subhead`, `hero.cta`, `hero.reassurance`, `hero.bullets[]`, `hero.image`, `brand.name`, `nav.cta`. Optional: `hero.eyebrow`, only when it adds a fact ("Starts 4 May").

## hero-A: one line, full screen
```html
<section class="min-h-[100svh] flex flex-col justify-end px-6 pb-16 md:pb-24">
  <div class="w-full max-w-6xl mx-auto">
    <h1 data-reveal class="max-w-4xl text-4xl md:text-8xl font-semibold tracking-tight leading-[1.05] mb-6">{{hero.headline}}</h1>
    <p data-reveal style="--i:1" class="max-w-xl text-base md:text-lg text-[var(--muted)] mb-10">{{hero.subhead}}</p>
    <!-- capture-A, or one link button -->
  </div>
</section>
```

## hero-B: left text and form
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-6xl mx-auto">
    <div class="max-w-2xl">
      <h1 data-reveal class="text-4xl md:text-6xl font-semibold tracking-tight leading-[1.05] mb-6">{{hero.headline}}</h1>
      <p data-reveal style="--i:1" class="text-base md:text-lg text-[var(--muted)] mb-10">{{hero.subhead}}</p>
      <!-- up to 3 bullets, only if the button still shows on the first phone screen. Else put them beside the custom part -->
      <ul data-reveal style="--i:2" class="space-y-4 mb-10"><li>{{hero.bullets[0]}}</li></ul>
      <!-- capture-A -->
    </div>
  </div>
</section>
```

## hero-C: split, text and picture
```html
<section class="px-6 py-24 md:py-32">
  <div class="max-w-6xl mx-auto flex flex-col md:flex-row gap-12 md:gap-24 md:items-center">
    <div class="md:w-1/2">
      <h1 data-reveal class="text-4xl md:text-6xl font-semibold tracking-tight leading-[1.05] mb-6">{{hero.headline}}</h1>
      <p data-reveal style="--i:1" class="text-base md:text-lg text-[var(--muted)] mb-10">{{hero.subhead}}</p>
      <a data-reveal style="--i:2" data-cta="primary" href="[CTA_LINK]" class="inline-block w-full md:w-auto text-center bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold">{{hero.cta}}</a>
    </div>
    <div data-reveal style="--i:3" class="md:w-1/2 w-full aspect-[4/5] bg-[var(--surface)] rounded-[var(--radius)] flex items-center justify-center text-[var(--muted)]">{{hero.image}}</div>
  </div>
</section>
```
Write `hero.image` as `{IMAGE: what it shows}`. Full-width photo: put the text on the empty side of the picture and check contrast there. Nothing covers the subject.

## nav (optional, never on opt-in or checkout pages)
```html
<header class="px-6 py-6">
  <div class="max-w-6xl mx-auto flex items-center justify-between">
    <span class="font-semibold">{{brand.name}}</span>
    <a href="[CTA_LINK]" class="py-3 text-sm font-semibold underline underline-offset-4">{{nav.cta}}</a>
  </div>
</header>
```
`nav.cta` goes to the same place as the main button. Opt-in pages show the brand name only.
