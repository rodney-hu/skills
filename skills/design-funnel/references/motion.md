# Motion

Movement should feel like the page is breathing. If a visitor notices the animation before the words, it is too much.

## What to use

| Moment | Movement | Values |
|---|---|---|
| Page opens | Hero parts fade up, one after another | 700ms each, 90ms apart |
| Section enters the screen | Fade up once | 700ms, 24px |
| Main button | Color shift on hover, tiny press on click | 200ms, `scale(.98)` |
| Page change, form sent | New page fades up through its own `data-reveal` parts, scroll to top. The next quiz question fades in | 700ms, question 350ms |
| Custom part | One effect: opens once on entry, scroll-linked, slow looping, or hands-on (a slider the visitor drags) | The one place to be bold |

Easing: `cubic-bezier(.22,1,.36,1)`. Parts that enter, leave, or press use `opacity` and `transform` only. Two exceptions: the button's color shift, and colors or sizes inside the custom part. No bounce, no spin, no parallax on text, no counters running up. Never change how fast the page scrolls or block it; a pinned scene with normal scrolling is fine.

## Base code

The hidden state exists only when `html` has the `motion` class. The script adds that class, so a broken script or "reduce motion" leaves every word visible.

```css
.motion [data-reveal]{opacity:0;transform:translateY(24px);transition:opacity .7s cubic-bezier(.22,1,.36,1),transform .7s cubic-bezier(.22,1,.36,1);transition-delay:calc(var(--i,0)*90ms)}
.motion [data-reveal].in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
```

```js
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
if (!calm && 'IntersectionObserver' in window) {
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: .15 });
  document.documentElement.classList.add('motion');
  document.querySelectorAll('[data-reveal]').forEach(el => io.observe(el));
}
```

Put `data-reveal` on a part, and `style="--i:1"`, `--i:2` to stagger. Never put it on a button: it would slow the button's own movement. Put it on a wrapper around the button. Run the script after `CONTENT` is rendered. JSX: same CSS, and run the script in `useEffect` with `io.disconnect()` as cleanup. Run it again when the page state changes. In a new view, its headline has `data-reveal`.

## Scroll-linked custom part

Turn scroll into one number from 0 to 1, then let CSS use it.

```js
const part = document.querySelector('[data-part]');
let queued = false;
const update = () => { queued = false;
  const r = part.getBoundingClientRect();
  const p = Math.min(1, Math.max(0, -r.top / (r.height - innerHeight)));
  part.style.setProperty('--p', p.toFixed(3));
};
addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(update); } }, { passive: true });
update();
```

The section is taller than the screen (`height: 220svh`) with a `position: sticky; top: 0; height: 100svh` child. The end state must make sense as a still picture: "reduce motion" shows that one, at normal height (set `--p` to 1 and skip this script).

The pinned child holds its own words. No words from the section before or after may pass behind it.

Use the `gsap` skill only when the custom part needs one timeline with several pinned steps. Never load it for fade-ups. Not installed: use the code above.
