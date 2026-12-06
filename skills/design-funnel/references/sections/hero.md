# Hero and nav

Slots: `hero.eyebrow`, `hero.headline`, `hero.subhead`, `hero.cta`, `hero.reassurance`, `hero.bullets[]`, `hero.image`.

## hero-A: centered, with email form
```html
<section class="bg-[var(--bg)] px-6 py-16 md:py-24 text-center">
  <div class="max-w-2xl mx-auto">
    <p class="text-xs tracking-widest uppercase text-[var(--accent)] mb-4">{{hero.eyebrow}}</p>
    <h1 class="text-4xl md:text-6xl font-bold tracking-tight leading-[1.05] mb-6">{{hero.headline}}</h1>
    <p class="text-base md:text-lg text-[var(--muted)] mb-8">{{hero.subhead}}</p>
    <!-- insert capture-A here -->
    <p class="text-sm text-[var(--muted)] mt-4">{{hero.reassurance}}</p>
  </div>
</section>
```

## hero-B: left text, 3 bullets
```html
<section class="bg-[var(--bg)] px-6 py-16 md:py-24">
  <div class="max-w-2xl mx-auto">
    <h1 class="text-4xl md:text-6xl font-bold tracking-tight leading-[1.05] mb-6">{{hero.headline}}</h1>
    <p class="text-base md:text-lg text-[var(--muted)] mb-8">{{hero.subhead}}</p>
    <ul class="space-y-4 mb-8">
      <li class="flex gap-4"><span class="text-[var(--accent)]">✓</span><span>{{hero.bullets[0]}}</span></li>
      <!-- repeat for 3 to 5 bullets -->
    </ul>
    <!-- insert capture-A or capture-B here -->
  </div>
</section>
```

## hero-C: split, text and image or video
```html
<section class="bg-[var(--bg)] px-6 py-16 md:py-24">
  <div class="max-w-5xl mx-auto flex flex-col md:flex-row gap-12 items-center">
    <div class="md:w-1/2">
      <h1 class="text-4xl md:text-6xl font-bold tracking-tight leading-[1.05] mb-6">{{hero.headline}}</h1>
      <p class="text-base md:text-lg text-[var(--muted)] mb-8">{{hero.subhead}}</p>
      <a href="[CTA_LINK]" class="inline-block w-full md:w-auto text-center bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold hover:brightness-110">{{hero.cta}}</a>
    </div>
    <div class="md:w-1/2 w-full aspect-video bg-[var(--surface)] border border-[var(--border)] rounded-[var(--radius)] flex items-center justify-center text-[var(--muted)]">{IMAGE: {{hero.image}}}</div>
  </div>
</section>
```

## nav (optional, never on opt-in or checkout pages)
```html
<header class="bg-[var(--bg)] border-b border-[var(--border)] px-6 py-4">
  <div class="max-w-5xl mx-auto flex items-center justify-between">
    <span class="font-semibold">{{brand.name}}</span>
    <a href="[CTA_LINK]" class="text-sm font-semibold text-[var(--accent)]">{{nav.cta}}</a>
  </div>
</header>
```
