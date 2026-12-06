# Media blocks

Slots: `video.{title,runtime,embed}`, `calendar.{headline,subhead,embed}`.

## video
```html
<section class="bg-[var(--bg)] px-6 py-16 md:py-24">
  <div class="max-w-2xl mx-auto text-center">
    <h2 class="text-2xl md:text-4xl font-bold mb-8">{{video.title}}</h2>
    <div class="aspect-video bg-[var(--surface)] border border-[var(--border)] rounded-[var(--radius)] flex items-center justify-center text-[var(--muted)]">[VIDEO_URL] · {{video.runtime}}</div>
    <a href="[CTA_LINK]" class="inline-block w-full md:w-auto mt-8 bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold hover:brightness-110">{{hero.cta}}</a>
  </div>
</section>
```

## calendar
```html
<section class="bg-[var(--bg)] px-6 py-16 md:py-24">
  <div class="max-w-2xl mx-auto text-center">
    <h2 class="text-2xl md:text-4xl font-bold mb-4">{{calendar.headline}}</h2>
    <p class="text-[var(--muted)] mb-8">{{calendar.subhead}}</p>
    <div class="min-h-[480px] bg-[var(--surface)] border border-[var(--border)] rounded-[var(--radius)] flex items-center justify-center text-[var(--muted)]">[CALENDAR_EMBED_URL]</div>
  </div>
</section>
```
