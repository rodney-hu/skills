# Proof

Real proof only, never invented. None given: `[TESTIMONIAL_1]`, `[STAT_1]`, `{IMAGE: logo}` in a mockup; no proof section at all on a real page.

Slots: `proof.headline`, `proof.stats[{value,label}]`, `proof.quotes[{quote,name,role}]`, `proof.logos[]`.

## stats
```html
<section class="px-6 py-24">
  <dl class="max-w-6xl mx-auto flex flex-col md:flex-row gap-12 md:gap-24">
    <div data-reveal><dd class="text-5xl md:text-7xl font-semibold tracking-tight">{{proof.stats[0].value}}</dd><dt class="text-[var(--muted)] mt-2">{{proof.stats[0].label}}</dt></div>
    <!-- 1 to 3 -->
  </dl>
</section>
```

## quotes-A: one large quote (default)
```html
<section class="px-6 py-24 md:py-40">
  <figure data-reveal class="max-w-4xl mx-auto">
    <blockquote class="text-2xl md:text-4xl leading-snug mb-6">{{proof.quotes[0].quote}}</blockquote>
    <figcaption class="text-[var(--muted)]"><span class="text-[var(--text)]">{{proof.quotes[0].name}}</span>, {{proof.quotes[0].role}}</figcaption>
  </figure>
</section>
```

## quotes-B: a list, for 2 to 4 short quotes
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-6xl mx-auto">
    <h2 data-reveal class="max-w-3xl text-3xl md:text-5xl font-semibold leading-[1.1] mb-10 md:mb-16">{{proof.headline}}</h2>
    <div class="divide-y divide-[var(--border)]">
      <figure data-reveal class="py-8 flex flex-col md:flex-row gap-4 md:gap-24"><figcaption class="md:w-1/4"><span>{{proof.quotes[0].name}}</span><br><span class="text-sm text-[var(--muted)]">{{proof.quotes[0].role}}</span></figcaption><blockquote class="md:w-3/4"><p class="max-w-xl">{{proof.quotes[0].quote}}</p></blockquote></figure>
    </div>
  </div>
</section>
```

## logos
```html
<section class="px-6 py-16"><div data-reveal class="max-w-6xl mx-auto flex flex-wrap gap-12 text-[var(--muted)]"><span>{{proof.logos[0]}}</span></div></section>
```
Write each logo as `{IMAGE: logo of <name>}` until the file exists.
