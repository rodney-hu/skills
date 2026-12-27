# Close parts

Slots: `faq.{headline,items[{q,a}]}`, `finalCta.{headline,subhead,body,button,decline}`, `footer.{copyright,links[{label,href}]}`.

## faq
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-6xl mx-auto flex flex-col md:flex-row gap-12 md:gap-24">
    <h2 data-reveal class="md:w-1/3 text-3xl md:text-5xl font-semibold leading-[1.1]">{{faq.headline}}</h2>
    <div class="md:w-2/3 divide-y divide-[var(--border)]"><details><summary class="py-6 font-semibold cursor-pointer">{{faq.items[0].q}}</summary><p class="max-w-xl text-[var(--muted)] pb-6">{{faq.items[0].a}}</p></details><!-- 3 to 5 --></div>
  </div>
</section>
```
Pick the real objections. Price, time, "will it work for me", and refund are the usual ones.

## final-CTA-A: one button
```html
<section class="px-6 py-24 md:py-40">
  <div class="max-w-6xl mx-auto">
    <h2 data-reveal class="max-w-3xl text-3xl md:text-5xl font-semibold leading-[1.1] mb-10">{{finalCta.headline}}</h2>
    <a data-cta="primary" href="[CTA_LINK]" class="inline-block w-full md:w-auto text-center bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold">{{finalCta.button}}</a>
  </div>
</section>
```
`finalCta.subhead` (up to 20 words) or `finalCta.body` (up to 40 words, for an About block) is optional: `<p class="max-w-xl text-[var(--muted)] mb-10">` under the heading. `finalCta.button` has the same words as the first button. `finalCta.decline` is optional: a quiet "no thanks" text link under the button (`py-3`).

## final-CTA-B: with form
The same heading, then `capture-A` in place of the link.

## footer
```html
<footer class="px-6 py-12"><div class="max-w-6xl mx-auto flex flex-col md:flex-row justify-between gap-4 text-sm text-[var(--muted)]"><span>{{footer.copyright}}</span><span class="flex gap-6"><a class="py-3" href="{{footer.links[0].href}}">{{footer.links[0].label}}</a></span></div></footer>
```
Default links: Terms, Privacy, Contact, with `[TERMS_LINK]`, `[PRIVACY_LINK]`, `[CONTACT_LINK]`. A demo made for someone else leaves out links with no real target.
