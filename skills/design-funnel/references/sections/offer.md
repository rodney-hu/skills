# Offer parts

Slots: `steps.{headline,items[{title,teaser}]}`, `inside.{headline,items[{title,result,value}]}`, `bonuses.{headline,items[{title,result}]}`, `author.{name,title,bio,image}`, `pricing.{headline,price,anchor,items[],cta,plan:{price,cta}}`, `guarantee.{headline,body}`, `checkout.{headline,item,price,button,note}`.

## steps-A: a path (days, modules, anything in order)
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-xl mx-auto">
    <h2 class="text-3xl md:text-5xl font-semibold leading-[1.1] mb-10 md:mb-16">{{steps.headline}}</h2>
    <ol class="border-l border-[var(--border)] space-y-12">
      <li data-reveal class="pl-8"><h3 class="text-lg md:text-xl font-semibold mb-2">{{steps.items[0].title}}</h3><p class="text-[var(--muted)]">{{steps.items[0].teaser}}</p></li>
    </ol>
  </div>
</section>
```

## steps-B: heading left, steps right
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-6xl mx-auto flex flex-col md:flex-row gap-12 md:gap-24">
    <h2 class="md:w-1/2 md:sticky md:top-24 self-start text-3xl md:text-5xl font-semibold leading-[1.1]">{{steps.headline}}</h2>
    <ol class="md:w-1/2 space-y-16"><li data-reveal><h3 class="text-lg md:text-xl font-semibold mb-2">{{steps.items[0].title}}</h3><p class="text-[var(--muted)]">{{steps.items[0].teaser}}</p></li></ol>
  </div>
</section>
```

## inside
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-6xl mx-auto">
    <h2 class="text-3xl md:text-5xl font-semibold leading-[1.1] mb-10 md:mb-16">{{inside.headline}}</h2>
    <dl class="divide-y divide-[var(--border)]"><div data-reveal class="py-6 flex flex-col md:flex-row gap-2 md:gap-24"><dt class="md:w-1/2 font-semibold">{{inside.items[0].title}}</dt><dd class="md:w-1/2 text-[var(--muted)]">{{inside.items[0].result}}</dd></div></dl>
  </div>
</section>
```
`inside.items[].value` is optional, for an offer stack with real prices.

## bonuses
Same shape as `inside`, with `bonuses.*`. Only real bonuses.

## author
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-6xl mx-auto flex flex-col md:flex-row gap-12 md:gap-24 md:items-end">
    <div class="w-full md:w-1/3 aspect-[4/5] bg-[var(--surface)] rounded-[var(--radius)] flex items-center justify-center text-sm text-[var(--muted)]">{{author.image}}</div>
    <div class="md:w-1/2"><h2 class="text-3xl md:text-5xl font-semibold leading-[1.1] mb-2">{{author.name}}</h2><p class="text-[var(--muted)] mb-6">{{author.title}}</p><p>{{author.bio}}</p></div>
  </div>
</section>
```

## pricing-A: one price
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-md mx-auto">
    <h2 class="text-3xl md:text-5xl font-semibold leading-[1.1] mb-10">{{pricing.headline}}</h2>
    <p class="text-5xl md:text-7xl font-semibold tracking-tight mb-2">{{pricing.price}}</p>
    <p class="text-[var(--muted)] mb-8">{{pricing.anchor}}</p>
    <ul class="space-y-4 mb-10"><li>{{pricing.items[0]}}</li></ul>
    <a data-cta="primary" href="[CHECKOUT_LINK]" class="block w-full text-center bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold">{{pricing.cta}}</a>
  </div>
</section>
```
`price` and `anchor` are `[PRICE]` placeholders unless given. The anchor is a true comparison, not a made-up crossed-out price.

## pricing-B: pay in full or in parts
Pricing-A with a quiet text link under the button: `{{pricing.plan.price}}`, `{{pricing.plan.cta}}`. Same checkout, second plan picked. One button stays the main one.

## guarantee
```html
<section class="px-6 py-24"><div data-reveal class="max-w-xl mx-auto"><h2 class="text-3xl md:text-5xl font-semibold leading-[1.1] mb-6">{{guarantee.headline}}</h2><p class="text-[var(--muted)]">{{guarantee.body}}</p></div></section>
```
Only with a real guarantee.

## checkout (stub)
```html
<section class="px-6 py-24">
  <div class="max-w-md mx-auto">
    <h1 class="text-4xl font-semibold leading-[1.05] mb-10">{{checkout.headline}}</h1>
    <p class="flex justify-between border-y border-[var(--border)] py-6 mb-10"><span>{{checkout.item}}</span><span>{{checkout.price}}</span></p>
    <button data-cta="primary" class="w-full bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold">{{checkout.button}}</button>
    <p class="text-sm text-[var(--muted)] mt-4">{{checkout.note}}</p>
  </div>
</section>
```
Never build card fields. The real checkout is a hosted page at `[CHECKOUT_LINK]`. A demo may show a mock one: an order summary and a button that opens the confirmed view.
