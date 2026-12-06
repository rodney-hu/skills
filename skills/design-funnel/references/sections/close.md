# Close blocks

Slots: `faq.label`, `faq.items[{q,a}]`, `finalCta.{headline,subhead,button}`, `footer.{copyright,links[]}`.

## faq
```html
<section class="bg-[var(--bg)] px-6 py-16 md:py-24">
  <div class="max-w-2xl mx-auto">
    <h2 class="text-2xl md:text-4xl font-bold mb-8 md:mb-12">{{faq.label}}</h2>
    <div class="divide-y divide-[var(--border)]">
      <details class="py-4"><summary class="font-semibold cursor-pointer">{{faq.items[0].q}}</summary><p class="text-[var(--muted)] mt-4">{{faq.items[0].a}}</p></details>
      <!-- repeat for 5 -->
    </div>
  </div>
</section>
```
Cover price, time, "will it work for me", refund, and support.

## final-CTA-A: simple
```html
<section class="bg-[var(--surface)] px-6 py-16 md:py-24 text-center">
  <div class="max-w-2xl mx-auto">
    <h2 class="text-2xl md:text-4xl font-bold mb-4">{{finalCta.headline}}</h2>
    <p class="text-[var(--muted)] mb-8">{{finalCta.subhead}}</p>
    <a href="[CTA_LINK]" class="inline-block w-full md:w-auto bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold hover:brightness-110">{{finalCta.button}}</a>
  </div>
</section>
```

## final-CTA-B: with form
Use final-CTA-A headings, then `capture-A` in place of the link.

## footer
```html
<footer class="bg-[var(--bg)] border-t border-[var(--border)] px-6 py-8">
  <div class="max-w-5xl mx-auto flex flex-col md:flex-row justify-between gap-4 text-sm text-[var(--muted)]">
    <span>{{footer.copyright}}</span>
    <span class="flex gap-6"><a href="[TERMS_LINK]">Terms</a><a href="[PRIVACY_LINK]">Privacy</a><a href="[CONTACT_LINK]">Contact</a></span>
  </div>
</footer>
```
