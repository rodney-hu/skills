// Template: challenge-landing
// Type: Leads (Challenge). Words can say challenge, sprint, bootcamp, or workshop
// Pages: challenge page (hero + email form, 5-day path, quote, author, second form), thank-you
// Layout: Path. Style: dark + gold, Cormorant Garamond + DM Sans. Restyle via the :root variables.

import { useEffect, useState } from "react";

const CONTENT = {
  brand: { name: "{{CHALLENGE_NAME}}" },
  hero: {
    headline: "{{NUMBER}} days to fix {{TOPIC}}", // MOCK
    subhead: "One small task a day. By Day 5 you have {{OUTCOME}}.", // MOCK
  },
  capture: {
    emailLabel: "Your email", // MOCK ok
    placeholder: "you@example.com", // MOCK ok
    button: "Join the challenge", // MOCK
    microcopy: "{{PRICE_OR_FREE}}. Starts {{START_DATE}}. {{MINUTES}} minutes a day.", // MOCK
    error: "Please enter a valid email.", // MOCK ok
    href: "[FORM_ENDPOINT]",
  },
  steps: {
    headline: "Five days, five tasks", // MOCK
    items: [
      { title: "{{DAY_1_TITLE}}", teaser: "{{DAY_1_TEASER}}" },
      { title: "{{DAY_2_TITLE}}", teaser: "{{DAY_2_TEASER}}" },
      { title: "{{DAY_3_TITLE}}", teaser: "{{DAY_3_TEASER}}" },
      { title: "{{DAY_4_TITLE}}", teaser: "{{DAY_4_TEASER}}" },
      { title: "{{DAY_5_TITLE}}", teaser: "{{DAY_5_TEASER}}" },
    ],
  },
  proof: { quotes: [{ quote: "{{QUOTE_1}}", name: "{{NAME_1}}", role: "{{ROLE_1}}" }] },
  author: { name: "{{AUTHOR_NAME}}", title: "{{AUTHOR_TITLE}}", bio: "{{AUTHOR_BIO}}", image: "{IMAGE: portrait of the author}" },
  finalCta: { headline: "Start with Day 1", button: "Join the challenge" }, // MOCK
  thankYou: { headline: "You are in", steps: ["Day 1 arrives {{START_DATE}}.", "Look for an email from {{SENDER_NAME}}."] }, // MOCK
  footer: {
    copyright: "{{COPYRIGHT}}",
    links: [
      { label: "Terms", href: "[TERMS_LINK]" }, // MOCK ok
      { label: "Privacy", href: "[PRIVACY_LINK]" }, // MOCK ok
    ],
  },
};

const style = `
  @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500&family=DM+Sans:wght@400;500&display=swap');
  :root {
    --bg:#0d0d0b; --surface:#171713; --border:#34312a; --text:#f1ede3; --muted:#a8a294;
    --accent:#c9a84c; --accent-fg:#0d0d0b; --radius:4px;
    --font-heading:'Cormorant Garamond', Georgia, serif; --font-body:'DM Sans', system-ui, sans-serif;
  }
  *, *::before, *::after { box-sizing:border-box; margin:0; padding:0; }
  body { background:var(--bg); color:var(--text); font:400 17px/1.65 var(--font-body); -webkit-font-smoothing:antialiased; }
  h1, h2, h3, blockquote { font-family:var(--font-heading); font-weight:500; text-wrap:balance; }
  h1 { font-size:clamp(44px,8vw,84px); line-height:1.02; letter-spacing:-.02em; margin-bottom:24px; }
  h2 { font-size:clamp(34px,5vw,52px); line-height:1.1; margin-bottom:64px; }
  h3 { font-size:26px; line-height:1.25; margin-bottom:8px; }
  .wrap { max-width:960px; margin:0 auto; padding:0 24px; }
  .brand { padding:32px 0; font-weight:500; }
  .hero { min-height:80svh; display:flex; flex-direction:column; justify-content:center; padding:64px 0 96px; }
  .lead { max-width:36em; color:var(--muted); margin-bottom:40px; }
  .part { padding:96px 0; }
  .form { max-width:480px; }
  .form label { display:block; font-size:15px; margin-bottom:8px; }
  .row { display:flex; gap:12px; }
  .row input { flex:1; min-width:0; font:inherit; color:var(--text); background:transparent; border:1px solid var(--muted); border-radius:var(--radius); padding:14px 16px; }
  .row input::placeholder { color:var(--muted); }
  .row button { font:500 17px/1.65 var(--font-body); color:var(--accent-fg); background:var(--accent); border:0; border-radius:var(--radius); padding:14px 28px; cursor:pointer; white-space:nowrap; transition:filter .2s, transform .2s; }
  .row button:hover { filter:brightness(1.1); }
  .row button:active { transform:scale(.98); }
  :focus-visible { outline:2px solid var(--accent); outline-offset:3px; }
  .note, .error { font-size:15px; margin-top:12px; }
  .note, .muted { color:var(--muted); }
  .path { list-style:none; border-left:1px solid var(--border); max-width:560px; }
  .path li { padding:0 0 64px 40px; }
  .path li:last-child { padding-bottom:0; }
  .thanks { min-height:80svh; display:flex; flex-direction:column; justify-content:center; }
  .thanks ol { padding-left:24px; }
  .thanks li { margin-bottom:16px; }
  blockquote { font-size:clamp(28px,4vw,44px); line-height:1.25; margin-bottom:32px; }
  .author { display:flex; gap:64px; align-items:flex-end; }
  .author h2 { margin-bottom:8px; }
  .author .bio { margin-top:24px; max-width:30em; }
  .portrait { flex:0 0 280px; aspect-ratio:4/5; background:var(--surface); border-radius:var(--radius); display:flex; align-items:center; justify-content:center; text-align:center; padding:24px; font-size:15px; color:var(--muted); }
  footer { display:flex; justify-content:space-between; gap:16px; padding:48px 0; font-size:15px; color:var(--muted); }
  footer a { display:inline-block; padding:12px 0; color:inherit; margin-left:24px; }
  .motion [data-reveal] { opacity:0; transform:translateY(24px); transition:opacity .7s cubic-bezier(.22,1,.36,1), transform .7s cubic-bezier(.22,1,.36,1); transition-delay:calc(var(--i,0)*90ms); }
  .motion [data-reveal].in { opacity:1; transform:none; }
  @media (prefers-reduced-motion:reduce) { *, *::before, *::after { animation:none!important; transition:none!important; } }
  @media (max-width:640px) {
    .row, .author, footer { flex-direction:column; align-items:stretch; }
    .portrait { flex-basis:auto; }
    .part { padding:64px 0; }
    h2 { margin-bottom:40px; }
    footer a { margin:0 24px 0 0; }
  }
`;

function CaptureForm({ id, button, onDone }) {
  const [email, setEmail] = useState("");
  const [bad, setBad] = useState(false);
  const { capture } = CONTENT;
  const submit = () => {
    if (/^\S+@\S+\.\S+$/.test(email)) onDone();
    else setBad(true);
  };
  return (
    <div className="form">
      <label htmlFor={id}>{capture.emailLabel}</label>
      <div className="row">
        <input id={id} type="email" autoComplete="email" placeholder={capture.placeholder} value={email}
          onChange={(e) => { setEmail(e.target.value); setBad(false); }}
          onKeyDown={(e) => e.key === "Enter" && submit()} />
        <button data-cta="primary" onClick={submit}>{button}</button>
      </div>
      <p className="error" role="alert">{bad ? capture.error : ""}</p>
      <p className="note">{capture.microcopy}</p>
    </div>
  );
}

export default function ChallengeLanding() {
  const [page, setPage] = useState("challenge");
  // Thank-you: they just said yes. Tell them when Day 1 comes, sell nothing.
  const join = () => { setPage("thank-you"); window.scrollTo(0, 0); };
  const { brand, hero, capture, steps, proof, author, finalCta, thankYou, footer } = CONTENT;

  useEffect(() => {
    const calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (calm || !("IntersectionObserver" in window)) return;
    const io = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
    }), { threshold: 0.15 });
    document.documentElement.classList.add("motion");
    document.querySelectorAll("[data-reveal]").forEach((el) => io.observe(el));
    return () => { io.disconnect(); document.documentElement.classList.remove("motion"); };
  }, [page]);

  return (
    <>
      <style>{style}</style>
      <div className="wrap">
        <p className="brand">{brand.name}</p>

        {page === "thank-you" ? (
        <main key="thank-you" data-page="thank-you">
          <section className="thanks">
            <h1 data-reveal>{thankYou.headline}</h1>
            <ol>{thankYou.steps.map((s, i) => <li data-reveal style={{ "--i": i + 1 }} key={s}>{s}</li>)}</ol>
          </section>
        </main>
        ) : (
        <main key="challenge" data-page="challenge">
        <section className="hero">
          <h1 data-reveal>{hero.headline}</h1>
          <p data-reveal style={{ "--i": 1 }} className="lead">{hero.subhead}</p>
          <div data-reveal style={{ "--i": 2 }}>
            <CaptureForm id="email-top" button={capture.button} onDone={join} />
          </div>
        </section>

        <section className="part">
          <h2 data-reveal>{steps.headline}</h2>
          <ol className="path">
            {steps.items.map((d) => (
              <li data-reveal key={d.title}><h3>{d.title}</h3><p className="muted">{d.teaser}</p></li>
            ))}
          </ol>
          {/* CUSTOM PART: build it here, inside this section. It shows the five days working (layouts.md) */}
        </section>

        <section className="part">
          <figure data-reveal>
            <blockquote>{proof.quotes[0].quote}</blockquote>
            <figcaption>{proof.quotes[0].name}, <span className="muted">{proof.quotes[0].role}</span></figcaption>
          </figure>
        </section>

        <section className="part author">
          <div className="portrait">{author.image}</div>
          <div>
            <h2>{author.name}</h2>
            <p className="muted">{author.title}</p>
            <p className="bio">{author.bio}</p>
          </div>
        </section>

        <section className="part">
          <h2 data-reveal>{finalCta.headline}</h2>
          <CaptureForm id="email-end" button={finalCta.button} onDone={join} />
        </section>
        </main>
        )}

        <footer>
          <span>{footer.copyright}</span>
          <span>{footer.links.map((l) => <a key={l.label} href={l.href}>{l.label}</a>)}</span>
        </footer>
      </div>
    </>
  );
}
