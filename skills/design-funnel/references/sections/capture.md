# Capture and thank-you

Slots: `capture.placeholder`, `capture.button`, `capture.microcopy`, `thankYou.headline`, `thankYou.steps[]`.

## capture-A: stacked on mobile, inline on desktop
```html
<form onsubmit="return false" class="flex flex-col md:flex-row gap-4 max-w-md mx-auto">
  <input type="email" placeholder="{{capture.placeholder}}" class="w-full bg-[var(--surface)] border border-[var(--border)] rounded-[var(--radius)] px-4 py-4 text-base text-[var(--text)]" />
  <button class="w-full md:w-auto bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold hover:brightness-110 whitespace-nowrap">{{capture.button}}</button>
</form>
```
In JSX use `onClick` on the button, not a form submit.

## capture-B: card with first name and email
```html
<div class="max-w-md mx-auto bg-[var(--surface)] border border-[var(--border)] rounded-[var(--radius)] p-6 space-y-4">
  <input type="text" placeholder="First name" class="w-full bg-[var(--bg)] border border-[var(--border)] rounded-[var(--radius)] px-4 py-4" />
  <input type="email" placeholder="{{capture.placeholder}}" class="w-full bg-[var(--bg)] border border-[var(--border)] rounded-[var(--radius)] px-4 py-4" />
  <button class="w-full bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold hover:brightness-110">{{capture.button}}</button>
  <p class="text-sm text-[var(--muted)] text-center">{{capture.microcopy}}</p>
</div>
```

## thank-you steps
```html
<section class="bg-[var(--bg)] px-6 py-16 md:py-24">
  <div class="max-w-2xl mx-auto">
    <h1 class="text-4xl md:text-6xl font-bold tracking-tight leading-[1.05] mb-8">{{thankYou.headline}}</h1>
    <ol class="space-y-6">
      <li class="flex gap-4"><span class="w-8 h-8 shrink-0 rounded-full bg-[var(--accent)] text-[var(--accent-fg)] flex items-center justify-center font-semibold">1</span><span>{{thankYou.steps[0]}}</span></li>
      <!-- repeat for 2 or 3 steps -->
    </ol>
  </div>
</section>
```
