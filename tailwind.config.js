/** @type {import('tailwindcss').Config} */

// Build-time Tailwind config. Ported verbatim from the inline
// `tailwind.config = {...}` that used to sit in base.html beside the Play
// CDN <script>, with two deliberate changes: the astro palette gains its
// missing 200/300/400 stops (#186), and a safelist covers the class names
// templates build dynamically.
//
// WHY THE BUILT CSS IS COMMITTED
// The Cloud Run image is Python-only (see Dockerfile — single stage, uv,
// no Node). The Cloud Build trigger is configured GCP-side and is not
// visible in this working tree, so a Node build stage cannot be tested
// before it reaches production, and production is the first place code
// runs here. Committing src/astro_ai/static/css/app.css keeps the deploy
// path completely unchanged. scripts/verify_css_build.py fails if the
// committed file is stale.

module.exports = {
  content: [
    './src/astro_ai/templates/**/*.html',
    './src/astro_ai/static/**/*.js',
  ],

  // ─── Safelist: classes Tailwind's scanner provably cannot see ──────────
  // Several templates assemble class names at render time, e.g.
  //   numerology.html:139  border-{{ _nc }}-300
  //   muhurat_finder.html:300  bg-{{ ch_class }}      (var carries family+shade)
  //   manglik_check_result.html:32  bg-{{ status_color[0] }}-50
  // The scanner is a plain text matcher — it never sees the rendered value,
  // so without this every one of those utilities is purged and the panel
  // ships colourless. This did not bite under the Play CDN because the CDN
  // generated rules from the live DOM at runtime.
  //
  // Families come from the render-time sources, all enumerated:
  //   chart.py:3567-3576      label_class -> emerald | astro | amber | rose
  //   numerology.py:492-498   label_class -> emerald | astro | amber | rose
  //   numerology_compat.html:111  v_colors -> emerald | stone | amber
  //   muhurat_finder.html:235-298 colors/personal/couple/ch -> emerald | amber | stone | rose
  //   manglik_check_result.html:26 status_color -> emerald | amber
  //   sade_sati_check_result.html:31 phase_info -> stone (+ phase_labels)
  //
  // scripts/verify_css_build.py re-derives this family list from the
  // templates and fails if one appears that is not listed here, so adding a
  // sixth colour to a dict cannot silently ship an unstyled panel.
  safelist: [
    {
      pattern:
        /^(bg|text|border|from|via|to)-(astro|emerald|amber|rose|stone)-(50|100|200|300|400|500|600|700|800|900)$/,
    },
    // Exists ONLY so scripts/verify_contrast.py Gate 3 stays measurable: its
    // DECLARED_PAIRS row for text-white on the primary fills needs a rule to
    // exist in app.css, and since #262 deleted templates/rashifal.html no
    // template emits one. Retires with those legacy rows and the `cream`
    // colour token below, in a follow-up change.
    'text-white',
  ],

  theme: {
    extend: {
      fontFamily: {
        // TWO FAMILIES, BOTH SCRIPTS (redesign, 2026-12-29). Eczar 600 for
        // titles, Hind 400 and 600 for reading. Each carries Latin and
        // Devanagari, so nothing on a Hindi page depends on a fallback face.
        // The weights are the three base.html's font <link> asks for; the
        // reasons and the byte budget are in the comment beside it.
        //
        // `display`, `marcellus` and `manrope` are names from the look before
        // this one. About 45 templates use them, so they stay as aliases until
        // that look's last screen is rebuilt.
        sans: ['Hind', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        manrope: ['Hind', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        display: ['Eczar', 'ui-serif', 'Georgia', 'serif'],
        marcellus: ['Eczar', 'ui-serif', 'Georgia', 'serif'],
      },
      colors: {
        // STAYS, and the reason is a gate, not inertia. Nothing renders
        // `bg-cream` any more, so removing it looks like free hygiene — but
        // scripts/verify_contrast.py resolves five legacy DECLARED_PAIRS rows
        // (text-stone-600/800/900, text-astro-700/800) against `bg-cream`, and
        // deleting the token made that gate exit 2, COULD NOT VERIFY. Tried
        // 2026-09-04 and reverted.
        //
        // Those five rows guarded only templates/rashifal.html, which #262
        // deleted as dead code (no route, no test, no reference). They now
        // guard nothing, so the token, the five legacy rows and the
        // `text-white` safelist entry above should retire together in a
        // follow-up change, not this one: pulling the token alone silences a
        // working gate to tidy a line of config. Use `bhagya.cream` for
        // anything new.
        cream: '#faf7f2',

        // ─── Palette: indigo, white and turmeric (owner, 2026-12-29) ──
        // The owner approved the "Mool and Tika" design that day;
        // docs/decisions/2026-12-29-mool-and-tika-look.md has the reasons and
        // base.html's REDESIGN CANONICALS says which colour goes where.
        //
        // READ THE ROLE, NOT THE NAME. `sindoor` is indigo and `saffron` is
        // turmeric: the names belong to the look before this one and are kept
        // so that every template took the new colours in one step. They are
        // renamed when that look's last screen is rebuilt. Do not put the old
        // dark red or the warm cream back because a name suggests it.
        //
        // Every value is measured by scripts/verify_contrast.py, which reads
        // it from here. The lowest text pairing on a light surface is muted-2
        // on cream-2 at 6.15:1.
        bhagya: {
          night:       '#0E1440',  // the sky: heroes, the chart, the footer
          ink:         '#151A3B',  // titles, primary text on the light surfaces
          'ink-soft':  '#37406B',  // long-form body
          muted:       '#4B5378',  // meanings, secondary copy
          'muted-2':   '#525A80',  // micro-labels, meta
          placeholder: '#525A80',  // input placeholder
          cream:       '#FFFFFF',  // the page
          'cream-2':   '#F3F5FC',  // pale wash: alternating band, subtle card fill
          line:        '#D8DDEE',  // 1px dividers, hairline-grid gutters
          'line-2':    '#E6EAF8',  // list row dividers
          border:      '#AEB7DA',  // input + card borders
          saffron:     '#F6BE2C',  // TURMERIC: "now", the main button on night
          gold:        '#E2C078',  // fine lines and ornament — ON NIGHT ONLY
          sindoor:     '#2A3BB0',  // INDIGO: links, buttons on light, citations
        },
        astro: {
          50:  '#f6f1fb',
          100: '#ece1f6',
          // ─── #186 ───────────────────────────────────────────────────
          // 200/300/400 were referenced 106 times across the templates
          // (62 + 33 + 11) but never defined, so every one of those
          // utilities emitted no colour rule and the element fell back to
          // Tailwind's default border grey — 95 borders rendering cold.
          //
          // Values are Tailwind's own violet-200/300/400. That is not an
          // arbitrary pick: this palette's 500 (#8b5cf6) and 600 (#7c3aed)
          // are already violet-500 and violet-600 exactly, so borrowing the
          // adjacent stops continues the ramp the palette was built on
          // instead of introducing a hand-mixed hue that would read muddy
          // between 100 and 500.
          200: '#ddd6fe',
          300: '#c4b5fd',
          400: '#a78bfa',
          // ────────────────────────────────────────────────────────────
          500: '#8b5cf6',
          600: '#7c3aed',
          700: '#6b21a8',
          800: '#581c87',
          900: '#3b0764',
        },
      },
      // ─── Motion vocabulary ────────────────────────────────────────
      // Consistent durations + easings across the whole site. Every
      // animation the templates use should reach for one of these
      // rather than inventing its own keyframes. The gate in base.html
      // (@media prefers-reduced-motion) neutralises all of them for
      // motion-sensitive users.
      // Declared here means EMITTED only if a template uses the utility —
      // Tailwind is JIT. `reveal-up`, `flicker`, `draw-in`, `spin-slow` and
      // `shimmer` were declared and never used by any template, so none of the
      // five ever reached app.css: `grep -c revealUp app.css` returned 0. A
      // vocabulary nobody speaks is not a vocabulary, and `revealUp` was
      // actively misleading — base.html defines a DIFFERENT animation of the
      // same name (700ms, 32px, with scale) which is the only one that has
      // ever rendered, so reading this file gave you the wrong values for the
      // behaviour you were looking at. Removed 2026-09-02 (#240).
      //
      // Add one back when a template actually needs it, not before.
      keyframes: {
        breathe: {
          '0%, 100%': { transform: 'scale(1)' },
          '50%':      { transform: 'scale(1.025)' },
        },
        // The handoff's `bhagyaGlow`, verbatim. Both stops are OPACITY, and
        // 0%/100% carrying the same value is load-bearing: base.html's
        // prefers-reduced-motion gate sets animation-duration to 0.01ms and
        // iteration-count to 1, so a reduced-motion user lands on the 100%
        // frame immediately. A keyframe that ended somewhere else would leave
        // them staring at the end state of an animation they opted out of.
        glow: {
          '0%, 100%': { opacity: '0.55' },
          '50%':      { opacity: '0.9' },
        },
      },
      animation: {
        // matching.html. base.html carries an identical `breathe`
        // keyframe for #kundli-loader .caption, which is plain CSS rather than
        // a utility — both are needed, and their values must not drift apart.
        'breathe': 'breathe 3s ease-in-out infinite',
        // index.html, the hero's radial saffron glow (#242).
        'glow': 'glow 9s ease-in-out infinite',
      },
    },
  },
};
