# Proof

Real proof only. With no given proof, render placeholders (`[TESTIMONIAL_1]`, `[STAT_1]`, `{IMAGE: logo}`), never invented ones.

Slots: `proof.label`, `proof.stats[{value,label}]`, `proof.quotes[{quote,name,role}]`, `proof.logos[]`.

## proof-stats
```html
<section class="bg-[var(--surface)] px-6 py-16 md:py-24">
  <div class="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-8 text-center">
    <div><p class="text-4xl md:text-6xl font-bold text-[var(--accent)]">{{proof.stats[0].value}}</p><p class="text-[var(--muted)] mt-2">{{proof.stats[0].label}}</p></div>
    <!-- repeat for 3 stats -->
  </div>
</section>
```

## proof-quotes-A: 3 cards
```html
<section class="bg-[var(--surface)] px-6 py-16 md:py-24">
  <div class="max-w-5xl mx-auto">
    <h2 class="text-2xl md:text-4xl font-bold mb-8 md:mb-12 text-center">{{proof.label}}</h2>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <figure class="bg-[var(--bg)] border border-[var(--border)] rounded-[var(--radius)] p-6">
        <blockquote class="mb-6">{{proof.quotes[0].quote}}</blockquote>
        <figcaption class="flex items-center gap-4"><span class="w-12 h-12 rounded-full bg-[var(--surface)] border border-[var(--border)]"></span><span><strong>{{proof.quotes[0].name}}</strong><br><span class="text-sm text-[var(--muted)]">{{proof.quotes[0].role}}</span></span></figcaption>
      </figure>
      <!-- repeat for 3 -->
    </div>
  </div>
</section>
```

## proof-quotes-B: one large quote
```html
<section class="bg-[var(--surface)] px-6 py-16 md:py-24">
  <figure class="max-w-2xl mx-auto text-center">
    <blockquote class="text-2xl md:text-4xl font-bold leading-snug mb-8">“{{proof.quotes[0].quote}}”</blockquote>
    <figcaption class="text-[var(--muted)]">{{proof.quotes[0].name}}, {{proof.quotes[0].role}}</figcaption>
  </figure>
</section>
```

## proof-logos
```html
<section class="bg-[var(--bg)] px-6 py-8 border-y border-[var(--border)]">
  <div class="max-w-5xl mx-auto flex flex-wrap justify-center gap-8 text-[var(--muted)]">
    <span>{IMAGE: logo 1}</span><span>{IMAGE: logo 2}</span><span>{IMAGE: logo 3}</span>
  </div>
</section>
```
