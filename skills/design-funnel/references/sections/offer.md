# Offer blocks

Slots: `steps.label`, `steps.items[{title,teaser}]`, `inside.items[{title,result}]`, `author.{name,title,bio}`, `pricing.{price,anchor,items[],cta}`, `guarantee.{title,body}`.

## steps-A: numbered list (days, modules, steps)
```html
<section class="bg-[var(--bg)] px-6 py-16 md:py-24">
  <div class="max-w-2xl mx-auto">
    <h2 class="text-2xl md:text-4xl font-bold mb-8 md:mb-12">{{steps.label}}</h2>
    <ol class="space-y-6">
      <li class="flex gap-6"><span class="text-[var(--accent)] font-bold">01</span><div><h3 class="text-lg md:text-xl font-semibold">{{steps.items[0].title}}</h3><p class="text-[var(--muted)]">{{steps.items[0].teaser}}</p></div></li>
      <!-- repeat -->
    </ol>
  </div>
</section>
```

## steps-B: 3 columns
```html
<section class="bg-[var(--bg)] px-6 py-16 md:py-24">
  <div class="max-w-5xl mx-auto">
    <h2 class="text-2xl md:text-4xl font-bold mb-8 md:mb-12 text-center">{{steps.label}}</h2>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div class="bg-[var(--surface)] border border-[var(--border)] rounded-[var(--radius)] p-6"><p class="text-[var(--accent)] font-bold mb-2">1</p><h3 class="text-lg md:text-xl font-semibold mb-2">{{steps.items[0].title}}</h3><p class="text-[var(--muted)]">{{steps.items[0].teaser}}</p></div>
      <!-- repeat for 3 -->
    </div>
  </div>
</section>
```

## inside-A: checklist with results
```html
<section class="bg-[var(--surface)] px-6 py-16 md:py-24">
  <div class="max-w-2xl mx-auto">
    <h2 class="text-2xl md:text-4xl font-bold mb-8 md:mb-12">{{inside.label}}</h2>
    <ul class="space-y-6">
      <li class="flex gap-4"><span class="text-[var(--accent)]">✓</span><div><strong>{{inside.items[0].title}}</strong><p class="text-[var(--muted)]">{{inside.items[0].result}}</p></div></li>
      <!-- repeat -->
    </ul>
  </div>
</section>
```

## inside-B: stacked cards (offer stack)
```html
<section class="bg-[var(--surface)] px-6 py-16 md:py-24">
  <div class="max-w-2xl mx-auto space-y-4">
    <h2 class="text-2xl md:text-4xl font-bold mb-8">{{inside.label}}</h2>
    <div class="bg-[var(--bg)] border border-[var(--border)] rounded-[var(--radius)] p-6 flex justify-between gap-4"><div><h3 class="font-semibold">{{inside.items[0].title}}</h3><p class="text-[var(--muted)]">{{inside.items[0].result}}</p></div><span class="text-[var(--muted)]">{{inside.items[0].value}}</span></div>
    <!-- repeat -->
  </div>
</section>
```

## author
```html
<section class="bg-[var(--bg)] px-6 py-16 md:py-24">
  <div class="max-w-2xl mx-auto flex flex-col md:flex-row gap-6 items-start">
    <div class="w-24 h-24 shrink-0 rounded-full bg-[var(--surface)] border border-[var(--border)] flex items-center justify-center text-sm text-[var(--muted)]">{IMAGE: headshot}</div>
    <div><h2 class="text-2xl md:text-4xl font-bold">{{author.name}}</h2><p class="text-[var(--accent)] mb-4">{{author.title}}</p><p class="text-[var(--muted)]">{{author.bio}}</p></div>
  </div>
</section>
```

## pricing-A: single card
```html
<section class="bg-[var(--bg)] px-6 py-16 md:py-24">
  <div class="max-w-md mx-auto bg-[var(--surface)] border border-[var(--border)] rounded-[var(--radius)] p-6 text-center">
    <p class="text-[var(--muted)] line-through">{{pricing.anchor}}</p>
    <p class="text-4xl md:text-6xl font-bold mb-6">{{pricing.price}}</p>
    <ul class="space-y-2 text-left mb-8"><li class="flex gap-4"><span class="text-[var(--accent)]">✓</span>{{pricing.items[0]}}</li><!-- repeat --></ul>
    <a href="[CHECKOUT_LINK]" class="block w-full bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold hover:brightness-110">{{pricing.cta}}</a>
  </div>
</section>
```
`pricing.anchor` and `price` are `[PRICE]` placeholders unless given.

## pricing-B: payment plan, 2 cards (pay in full highlighted)
Same card as A, twice in `grid grid-cols-1 md:grid-cols-2 gap-6 max-w-2xl mx-auto`. Highlighted card: `border-[var(--accent)]`. Same button style on both.

## guarantee
```html
<section class="bg-[var(--surface)] px-6 py-16">
  <div class="max-w-2xl mx-auto border border-[var(--accent)] rounded-[var(--radius)] p-6 text-center">
    <h2 class="text-2xl md:text-4xl font-bold mb-4">{{guarantee.title}}</h2><p class="text-[var(--muted)]">{{guarantee.body}}</p>
  </div>
</section>
```
Only with a real guarantee. Otherwise skip the block.
