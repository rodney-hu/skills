# Forms and thank-you

Slots: `capture.emailLabel`, `capture.nameLabel`, `capture.placeholder`, `capture.button`, `capture.microcopy`, `capture.error`, `capture.href` (where the form sends: `[FORM_ENDPOINT]` until given), `application.{headline,questions[{label,type,options[]}],button,next,back,progress}`, `thankYou.{headline,steps[]}`, `confirmed.{headline,body,steps[]}`.

Give each form's fields unique `id`s. Validate email before moving on, show `capture.error` in `role="alert"`, sync `aria-invalid` and `aria-describedby`, and focus the invalid field on failed submit. Field borders use `--muted` (`--border` is too faint).

## capture-A: email only
```html
<form novalidate class="max-w-md">
  <label for="email-1" class="block text-sm mb-2">{{capture.emailLabel}}</label>
  <div class="flex flex-col md:flex-row gap-4">
    <input id="email-1" type="email" autocomplete="email" placeholder="{{capture.placeholder}}" class="w-full bg-transparent border border-[var(--muted)] rounded-[var(--radius)] px-4 py-4 text-base" />
    <button data-cta="primary" class="w-full md:w-auto whitespace-nowrap bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold">{{capture.button}}</button>
  </div>
  <p role="alert" class="text-sm mt-2"></p>
  <p class="text-sm text-[var(--muted)] mt-2">{{capture.microcopy}}</p>
</form>
```

## capture-B: first name and email
Same as A, stacked, with a first field: `<label for="name-1">{{capture.nameLabel}}</label>` and `<input id="name-1" type="text" autocomplete="given-name">`. Only when the emails use the name.

## application form
```html
<section class="px-6 py-24 md:py-40">
  <form novalidate class="max-w-xl mx-auto space-y-6">
    <h2 data-reveal class="text-3xl md:text-5xl font-semibold leading-[1.1]">{{application.headline}}</h2>
    <div><label for="q-1" class="block mb-2">{{application.questions[0].label}}</label><input id="q-1" class="w-full bg-transparent border-b border-[var(--muted)] py-4 text-base" /></div>
    <!-- 3 to 5 questions. The last one asks for the email. On a page with a hero button, application.button has the same words -->
    <button data-cta="primary" class="w-full md:w-auto bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold">{{application.button}}</button>
  </form>
</section>
```
A question with `options` is a `<fieldset>` with the question as its `<legend>`, and one labeled radio button for each option, each row 44px tall. `type` is `text`, `email`, or `choice`.

In the One question layout, one question shows at a time. A choice moves on by itself. A typed answer has a quiet outlined `application.next` button, which is not the main button. The main button comes after the last answer. `application.back` and `application.progress` work as in the quiz.

## thank-you steps
```html
<section class="min-h-[80svh] flex items-center px-6 py-24">
  <div class="w-full max-w-xl mx-auto">
    <h1 data-reveal class="text-4xl md:text-6xl font-semibold tracking-tight leading-[1.05] mb-10 md:mb-16">{{thankYou.headline}}</h1>
    <ol class="space-y-6 list-decimal pl-6"><li data-reveal>{{thankYou.steps[0]}}</li><!-- 2 or 3 short steps toward one action. The first says when the email comes: [SEND_TIME] if unknown --></ol>
  </div>
</section>
```

## confirmed (after a booking or purchase)
Same shape as thank-you, with `confirmed.headline`, one line of `confirmed.body` (date and time, or what was bought), and up to 2 `confirmed.steps`.
