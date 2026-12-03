import os, zipfile

os.makedirs("paintings-by-cleora/images", exist_ok=True)

styles_css = """/* ==========================================================================
   Paintings by Cleora Azahra — Separated Stylesheet (styles.css)
   Landscape UMKM Showcase: Custom Acrylic, 3D Textured Art & Arabic Calligraphy
   ========================================================================== */

:root {
  --bg-cream: #faf6f0;
  --bg-warm: #f3ece1;
  --bg-card: #ffffff;
  --ink-primary: #241d18;
  --ink-secondary: #5e5248;
  --ink-muted: #86776a;
  --accent-terracotta: #b85d43;
  --accent-terracotta-dark: #964630;
  --accent-gold: #b68d40;
  --accent-sage: #5d6e5c;
  --border-soft: #e5dacb;
  --shadow-soft: 0 10px 30px rgba(36, 29, 24, 0.06);
  --shadow-hover: 0 18px 40px rgba(36, 29, 24, 0.12);
  --radius-sm: 8px;
  --radius-md: 14px;
  --radius-lg: 20px;
  --container-max: 1200px;
  --transition: 0.25s ease;
}

*,
*::before,
*::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html {
  scroll-behavior: smooth;
  font-size: 16px;
}

body {
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background-color: var(--bg-cream);
  color: var(--ink-primary);
  line-height: 1.65;
  -webkit-font-smoothing: antialiased;
}

img {
  display: block;
  max-width: 100%;
  height: auto;
}

a {
  color: inherit;
  text-decoration: none;
}

button,
input,
select,
textarea {
  font-family: inherit;
}

:focus-visible {
  outline: 3px solid var(--accent-gold);
  outline-offset: 2px;
}

.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

.container {
  width: 100%;
  max-width: var(--container-max);
  margin: 0 auto;
  padding: 0 1.25rem;
}

/* Header & Navigation */
.site-header {
  position: sticky;
  top: 0;
  z-index: 100;
  background: rgba(250, 246, 240, 0.94);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--border-soft);
}

.header-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  min-height: 72px;
}

.brand-mark {
  display: flex;
  flex-direction: column;
}

.brand-title {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 1.55rem;
  font-weight: 700;
  line-height: 1.1;
  color: var(--ink-primary);
}

.brand-sub {
  font-size: 0.72rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--accent-terracotta);
  font-weight: 600;
}

.nav-links {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  list-style: none;
}

.nav-links a {
  font-size: 0.92rem;
  font-weight: 500;
  color: var(--ink-secondary);
  transition: color var(--transition);
}

.nav-links a:hover,
.nav-links a:focus-visible {
  color: var(--accent-terracotta);
}

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.45rem;
  padding: 0.72rem 1.35rem;
  border-radius: 999px;
  font-weight: 600;
  font-size: 0.9rem;
  border: 1.5px solid transparent;
  cursor: pointer;
  transition: all var(--transition);
}

.btn-primary {
  background-color: var(--accent-terracotta);
  color: #ffffff;
  border-color: var(--accent-terracotta);
}

.btn-primary:hover,
.btn-primary:focus-visible {
  background-color: var(--accent-terracotta-dark);
  border-color: var(--accent-terracotta-dark);
  transform: translateY(-1px);
}

.btn-outline {
  background-color: transparent;
  color: var(--ink-primary);
  border-color: var(--border-soft);
}

.btn-outline:hover,
.btn-outline:focus-visible {
  border-color: var(--accent-terracotta);
  color: var(--accent-terracotta);
}

.btn-sm {
  padding: 0.5rem 0.95rem;
  font-size: 0.82rem;
}

/* Hero Banner (Landscape) */
.hero {
  padding: 3rem 0 2.5rem;
}

.hero-banner {
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 2rem;
  align-items: center;
  background: linear-gradient(135deg, #f5ede1 0%, #efe2d1 100%);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-lg);
  padding: 2.25rem;
  box-shadow: var(--shadow-soft);
}

.eyebrow {
  display: inline-block;
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--accent-terracotta);
  margin-bottom: 0.75rem;
}

.hero-title {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(2.2rem, 4vw, 3.25rem);
  line-height: 1.12;
  font-weight: 700;
  color: var(--ink-primary);
  margin-bottom: 1rem;
}

.hero-desc {
  color: var(--ink-secondary);
  font-size: 1rem;
  margin-bottom: 1.5rem;
  max-width: 56ch;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.85rem;
  margin-bottom: 1.5rem;
}

.hero-highlights {
  display: flex;
  flex-wrap: wrap;
  gap: 1.25rem;
  padding-top: 1rem;
  border-top: 1px solid var(--border-soft);
  font-size: 0.85rem;
  color: var(--ink-secondary);
}

.hero-highlights strong {
  color: var(--ink-primary);
}

.hero-visual-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 0.85rem;
}

.hero-frame {
  aspect-ratio: 4 / 3;
  border-radius: var(--radius-md);
  overflow: hidden;
  border: 3px solid #ffffff;
  box-shadow: var(--shadow-soft);
  background: var(--bg-warm);
}

.hero-frame--wide {
  grid-column: span 2;
  aspect-ratio: 16 / 9;
}

.hero-frame img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Artist Story & Portrait Section */
.artist-story {
  padding: 2.5rem 0;
}

.story-card {
  display: grid;
  grid-template-columns: 320px 1fr;
  gap: 2.25rem;
  align-items: center;
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-lg);
  padding: 2rem;
  box-shadow: var(--shadow-soft);
}

.portrait-box {
  border-radius: var(--radius-md);
  overflow: hidden;
  border: 1px solid var(--border-soft);
  background: var(--bg-warm);
  aspect-ratio: 4 / 5;
}

.portrait-box img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.story-content h2 {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(1.75rem, 3vw, 2.35rem);
  line-height: 1.18;
  margin-bottom: 0.85rem;
}

.story-content p {
  color: var(--ink-secondary);
  margin-bottom: 0.9rem;
  font-size: 0.96rem;
}

.story-meta-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 1rem;
}

.pill {
  background: var(--bg-warm);
  border: 1px solid var(--border-soft);
  color: var(--ink-primary);
  font-size: 0.8rem;
  font-weight: 600;
  padding: 0.35rem 0.75rem;
  border-radius: 999px;
}

/* Section Headers */
.section {
  padding: 2.75rem 0;
}

.section-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 1rem;
  margin-bottom: 1.75rem;
}

.section-title {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(1.8rem, 3vw, 2.4rem);
  line-height: 1.15;
}

.section-subtitle {
  color: var(--ink-secondary);
  font-size: 0.95rem;
  max-width: 58ch;
}

/* Category Pillars (Landscape 3-Column Grid) */
.categories-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1.35rem;
}

.category-card {
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-md);
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 1.1rem;
  box-shadow: var(--shadow-soft);
  transition: transform var(--transition), box-shadow var(--transition);
}

.category-card:hover {
  transform: translateY(-3px);
  box-shadow: var(--shadow-hover);
}

.category-tag {
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--accent-gold);
}

.category-card h3 {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 1.5rem;
  margin: 0.25rem 0 0.5rem;
}

.category-card p {
  font-size: 0.9rem;
  color: var(--ink-secondary);
}

/* Gallery Filter & Landscape Grid */
.filter-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.filter-btn {
  padding: 0.5rem 1rem;
  border-radius: 999px;
  border: 1px solid var(--border-soft);
  background: var(--bg-card);
  color: var(--ink-secondary);
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  transition: all var(--transition);
}

.filter-btn:hover,
.filter-btn[aria-pressed="true"] {
  background: var(--accent-terracotta);
  border-color: var(--accent-terracotta);
  color: #ffffff;
}

.gallery-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1.35rem;
}

.artwork-card {
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-md);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: var(--shadow-soft);
  transition: transform var(--transition), box-shadow var(--transition);
}

.artwork-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-hover);
}

.artwork-thumb {
  position: relative;
  aspect-ratio: 4 / 3;
  background: var(--bg-warm);
  overflow: hidden;
  cursor: pointer;
}

.artwork-thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.35s ease;
}

.artwork-card:hover .artwork-thumb img {
  transform: scale(1.03);
}

.artwork-body {
  padding: 1.1rem 1.2rem 1.25rem;
  display: flex;
  flex-direction: column;
  flex: 1;
  justify-content: space-between;
  gap: 0.9rem;
}

.artwork-cat {
  font-size: 0.73rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--accent-terracotta);
}

.artwork-title {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 1.3rem;
  font-weight: 700;
  line-height: 1.2;
  margin-top: 0.2rem;
}

.artwork-desc {
  font-size: 0.86rem;
  color: var(--ink-secondary);
  margin-top: 0.35rem;
}

.artwork-actions {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  padding-top: 0.5rem;
  border-top: 1px solid var(--border-soft);
}

/* Process & Testimonials Landscape Grid */
.two-col-landscape {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1.35rem;
}

.info-panel {
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-md);
  padding: 1.6rem;
  box-shadow: var(--shadow-soft);
}

.info-panel h3 {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 1.45rem;
  margin-bottom: 0.85rem;
}

.steps-list {
  list-style: decimal;
  padding-left: 1.25rem;
  display: grid;
  gap: 0.65rem;
  color: var(--ink-secondary);
  font-size: 0.92rem;
}

.steps-list strong {
  color: var(--ink-primary);
}

.testimonial-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1.25rem;
}

.quote-card {
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-md);
  padding: 1.35rem;
  box-shadow: var(--shadow-soft);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 0.9rem;
}

.quote-card blockquote {
  font-size: 0.9rem;
  color: var(--ink-secondary);
  font-style: italic;
}

.quote-author {
  font-size: 0.84rem;
  font-weight: 700;
  color: var(--ink-primary);
}

/* Commission & DM Generator Section */
.commission-box {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.75rem;
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-lg);
  padding: 2rem;
  box-shadow: var(--shadow-soft);
}

.form-grid {
  display: grid;
  gap: 0.95rem;
}

.field-group {
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
}

.field-group label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--ink-primary);
}

.field-group input,
.field-group select,
.field-group textarea {
  padding: 0.65rem 0.85rem;
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-sm);
  background: var(--bg-cream);
  color: var(--ink-primary);
  font-size: 0.92rem;
}

.dm-preview-card {
  background: var(--bg-warm);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-md);
  padding: 1.4rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 1rem;
}

.dm-message-box {
  background: #ffffff;
  border: 1px dashed var(--accent-gold);
  border-radius: var(--radius-sm);
  padding: 1rem;
  font-size: 0.9rem;
  color: var(--ink-primary);
  white-space: pre-line;
  min-height: 150px;
}

.status-note {
  font-size: 0.82rem;
  color: var(--accent-sage);
  font-weight: 600;
  min-height: 1.2rem;
}

/* Lightbox Modal */
.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(24, 19, 15, 0.72);
  display: none;
  align-items: center;
  justify-content: center;
  padding: 1rem;
  z-index: 200;
}

.modal-backdrop.is-open {
  display: flex;
}

.modal-dialog {
  background: var(--bg-card);
  border-radius: var(--radius-lg);
  max-width: 780px;
  width: 100%;
  overflow: hidden;
  box-shadow: var(--shadow-hover);
  border: 1px solid var(--border-soft);
}

.modal-img-wrap {
  aspect-ratio: 16 / 10;
  background: var(--bg-warm);
}

.modal-img-wrap img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.modal-body {
  padding: 1.35rem 1.5rem;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

/* Footer */
.site-footer {
  margin-top: 2.5rem;
  background: var(--bg-warm);
  border-top: 1px solid var(--border-soft);
  padding: 1.75rem 0;
  font-size: 0.88rem;
  color: var(--ink-secondary);
}

.footer-inner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

/* Responsive Breakpoints */
@media (max-width: 960px) {
  .hero-banner,
  .story-card,
  .commission-box,
  .two-col-landscape {
    grid-template-columns: 1fr;
  }

  .categories-grid,
  .gallery-grid,
  .testimonial-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .portrait-box {
    max-width: 340px;
    margin: 0 auto;
  }
}

@media (max-width: 640px) {
  .nav-links {
    display: none;
  }

  .categories-grid,
  .gallery-grid,
  .testimonial-grid {
    grid-template-columns: 1fr;
  }

  .hero-banner,
  .story-card,
  .commission-box {
    padding: 1.35rem;
  }
}
"""

index_html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Paintings by Cleora Azahra</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link
    href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap"
    rel="stylesheet"
  />
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <a href="#top" class="brand-mark" aria-label="Paintings by Cleora Azahra Home">
        <span class="brand-title">Paintings by Cleora Azahra</span>
        <span class="brand-sub">Custom Art &amp; Personal Commissions</span>
      </a>

      <nav aria-label="Primary Navigation">
        <ul class="nav-links">
          <li><a href="#about">Artist Story</a></li>
          <li><a href="#categories">Categories</a></li>
          <li><a href="#gallery">Gallery</a></li>
          <li><a href="#commission">Commission</a></li>
        </ul>
      </nav>

      <a href="#commission" class="btn btn-primary btn-sm" data-dm-subject="General Commission Inquiry">
        DM for Price / Commissions
      </a>
    </div>
  </header>

  <main id="top">
    <!-- Landscape Hero Section -->
    <section class="hero" aria-labelledby="hero-heading">
      <div class="container">
        <div class="hero-banner">
          <div>
            <span class="eyebrow">Handcrafted on Canvas • Balikpapan, Indonesia</span>
            <h1 id="hero-heading" class="hero-title">Paintings by Cleora Azahra</h1>
            <p class="hero-desc">
              Bespoke custom acrylic paintings, dimensional 3D textured art, and personalized Arabic name
              calligraphy crafted by hand for meaningful gifts, serene interiors, and timeless keepsakes.
            </p>
            <div class="hero-actions">
              <a href="#gallery" class="btn btn-primary">Explore Gallery</a>
              <a href="#commission" class="btn btn-outline" data-dm-subject="Custom Artwork Commission">
                DM for Price / Commissions
              </a>
            </div>
            <div class="hero-highlights">
              <span><strong>Custom Acrylic</strong> • Florals, Scenery &amp; Culture</span>
              <span><strong>3D Textured Art</strong> • Sculpted Petals &amp; Gold Leaf</span>
              <span><strong>Arabic Calligraphy</strong> • Personalized Names</span>
            </div>
          </div>

          <div class="hero-visual-grid" aria-label="Featured Landscape Artwork Preview">
            <div class="hero-frame hero-frame--wide">
              <img
                src="images/artwork-6.jpg"
                alt="Large golden tree landscape acrylic painting in a warm interior"
              />
            </div>
            <div class="hero-frame">
              <img
                src="images/artwork-1.jpg"
                alt="Custom blush pink peony painting with gold-accented petals on warm canvas"
              />
            </div>
            <div class="hero-frame">
              <img
                src="images/artwork-3.jpg"
                alt="Textured pathway and golden trees painting with delicate butterflies"
              />
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Artist Background & Portrait Section -->
    <section id="about" class="artist-story" aria-labelledby="about-heading">
      <div class="container">
        <div class="story-card">
          <div class="portrait-box">
            <img
              src="images/cleora-portrait.jpg"
              alt="Cleora Moureen Azahra holding a painted palette"
            />
          </div>

          <div class="story-content">
            <span class="eyebrow">Artist Background</span>
            <h2 id="about-heading">Self-Taught Young Artist from Balikpapan</h2>
            <p>
              <strong>Cleora Moureen Azahra</strong> (often called Cleora) is a young self-taught artist from
              Balikpapan who has loved drawing since age ten. Starting with digital art around 2017 and
              exploring watercolor, she began painting with acrylics on canvas in 2022 with full encouragement
              from her parents—especially her mother, who remains her main inspiration.
            </p>
            <p>
              Learning independently through practice and online tutorials, she has created over 50 artworks
              (including canvases up to 100&times;150 cm) and explored media such as acrylic, 3D textured art,
              watercolor, digital art, sketch, resin art, clay sculpture, and batik.
            </p>

            <div class="story-meta-pills" aria-label="Artist Highlights">
              <span class="pill">Self-Taught Since Age 10</span>
              <span class="pill">50+ Artworks Created</span>
              <span class="pill">Up to 100&times;150 cm Canvas</span>
              <span class="pill">Balikpapan, East Kalimantan</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Main Categories Section -->
    <section id="categories" class="section" aria-labelledby="categories-heading">
      <div class="container">
        <div class="section-header">
          <div>
            <span class="eyebrow">Signature Offerings</span>
            <h2 id="categories-heading" class="section-title">Custom Art Categories</h2>
          </div>
          <p class="section-subtitle">
            Every commission is tailored to your preferred size, color palette, and story. Reach out directly
            for availability and tailored quotes.
          </p>
        </div>

        <div class="categories-grid">
          <article class="category-card">
            <div>
              <span class="category-tag">Category 01</span>
              <h3>Custom Acrylic Paintings</h3>
              <p>
                Hand-painted canvas works featuring botanical blooms, serene landscapes, cultural themes,
                or custom references blended with gentle shading and luminous accents.
              </p>
            </div>
            <div>
              <button
                type="button"
                class="btn btn-primary btn-sm"
                data-dm-subject="Custom Acrylic Painting"
              >
                DM for Price / Commissions
              </button>
            </div>
          </article>

          <article class="category-card">
            <div>
              <span class="category-tag">Category 02</span>
              <h3>3D Textured Art</h3>
              <p>
                Dimensional sculpted petals, raised brushwork, and metallic gold textures that catch natural
                and warm interior lighting from every angle.
              </p>
            </div>
            <div>
              <button
                type="button"
                class="btn btn-primary btn-sm"
                data-dm-subject="3D Textured Art"
              >
                DM for Price / Commissions
              </button>
            </div>
          </article>

          <article class="category-card">
            <div>
              <span class="category-tag">Category 03</span>
              <h3>Arabic Calligraphy (Person&rsquo;s Name)</h3>
              <p>
                Personalized Arabic name calligraphy paired with soft floral or gold-leaf details—ideal for
                weddings, graduations, housewarmings, and heartfelt gifts.
              </p>
            </div>
            <div>
              <button
                type="button"
                class="btn btn-primary btn-sm"
                data-dm-subject="Arabic Calligraphy (Person's Name)"
              >
                DM for Price / Commissions
              </button>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- Landscape Artwork Gallery -->
    <section id="gallery" class="section" aria-labelledby="gallery-heading">
      <div class="container">
        <div class="section-header">
          <div>
            <span class="eyebrow">Selected Works</span>
            <h2 id="gallery-heading" class="section-title">Artwork Gallery</h2>
          </div>

          <div class="filter-bar" role="group" aria-label="Filter artworks by category">
            <button type="button" class="filter-btn" data-filter="all" aria-pressed="true">
              All Works
            </button>
            <button type="button" class="filter-btn" data-filter="acrylic" aria-pressed="false">
              Custom Acrylic
            </button>
            <button type="button" class="filter-btn" data-filter="3d" aria-pressed="false">
              3D Art
            </button>
            <button type="button" class="filter-btn" data-filter="calligraphy" aria-pressed="false">
              Arabic Calligraphy
            </button>
          </div>
        </div>

        <div id="gallery-grid" class="gallery-grid">
          <!-- Populated cleanly via JavaScript from artworkItems -->
        </div>
      </div>
    </section>

    <!-- How Commissioning Works & Customer Love -->
    <section class="section" aria-labelledby="process-heading">
      <div class="container">
        <div class="two-col-landscape">
          <div class="info-panel">
            <span class="eyebrow">Commission Flow</span>
            <h2 id="process-heading" class="section-title">How to Order a Custom Piece</h2>
            <ol class="steps-list">
              <li>
                <strong>Choose Your Style &amp; Concept:</strong> Pick Custom Acrylic, 3D Art, or Arabic Name
                Calligraphy, along with your preferred palette, size, and gift or room mood.
              </li>
              <li>
                <strong>DM for Price / Commissions:</strong> Send your reference idea and target date to
                <strong>@cleora.azahra</strong> for a tailored quote and slot confirmation.
              </li>
              <li>
                <strong>Handcrafted Creation &amp; Updates:</strong> Cleora paints your piece step by step and
                shares progress previews before finishing touches.
              </li>
              <li>
                <strong>Safe Packaging &amp; Delivery:</strong> Carefully packed artwork ready for display or
                gifting.
              </li>
            </ol>
          </div>

          <div class="info-panel">
            <span class="eyebrow">Transparent Inquiries</span>
            <h3 class="section-title">Why &ldquo;DM for Price / Commissions&rdquo;?</h3>
            <p class="section-subtitle">
              Because every canvas size, texture depth, floral detail, and custom Arabic name layout is made
              to order, pricing is shared directly upon consultation so you only pay for what fits your vision.
            </p>
            <div style="margin-top: 1.25rem;">
              <a
                href="#commission"
                class="btn btn-primary"
                data-dm-subject="Custom Commission Quote"
              >
                DM for Price / Commissions
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="testimonials-heading">
      <div class="container">
        <div class="section-header">
          <div>
            <span class="eyebrow">Collector &amp; Gift Notes</span>
            <h2 id="testimonials-heading" class="section-title">Kind Words from Buyers</h2>
          </div>
        </div>

        <div class="testimonial-grid">
          <article class="quote-card">
            <blockquote>
              &ldquo;The blush floral details and gold accents looked even warmer in person. Such a
              thoughtful centerpiece for our living room.&rdquo;
            </blockquote>
            <div class="quote-author">Nadia R. • Custom Floral Acrylic</div>
          </article>

          <article class="quote-card">
            <blockquote>
              &ldquo;The 3D sculpted texture catches the sunlight beautifully throughout the day. Every
              petal has real depth and care.&rdquo;
            </blockquote>
            <div class="quote-author">Raka P. • 3D Textured Canvas</div>
          </article>

          <article class="quote-card">
            <blockquote>
              &ldquo;Ordered a personalized Arabic name piece as a special gift—elegant lettering, soft
              florals, and super memorable.&rdquo;
            </blockquote>
            <div class="quote-author">Aisyah M. • Arabic Name Calligraphy</div>
          </article>
        </div>
      </div>
    </section>

    <!-- Commission Request & Instagram DM Generator -->
    <section id="commission" class="section" aria-labelledby="commission-heading">
      <div class="container">
        <div class="section-header">
          <div>
            <span class="eyebrow">Start Your Inquiry</span>
            <h2 id="commission-heading" class="section-title">DM for Price / Commissions</h2>
          </div>
          <p class="section-subtitle">
            Fill in your commission details below to generate a ready-to-send Instagram DM message for
            <strong>@cleora.azahra</strong>.
          </p>
        </div>

        <div class="commission-box">
          <form id="commission-form" class="form-grid">
            <div class="field-group">
              <label for="buyer-name">Your Name</label>
              <input
                type="text"
                id="buyer-name"
                name="buyerName"
                placeholder="e.g., Hana"
                required
              />
            </div>

            <div class="field-group">
              <label for="art-category">Art Category</label>
              <select id="art-category" name="artCategory">
                <option value="Custom Acrylic Painting">Custom Acrylic Painting</option>
                <option value="3D Textured Art">3D Textured Art</option>
                <option value="Arabic Calligraphy (Person's Name)">Arabic Calligraphy (Person&rsquo;s Name)</option>
              </select>
            </div>

            <div class="field-group">
              <label for="canvas-idea">Size / Theme / Name Details</label>
              <textarea
                id="canvas-idea"
                name="canvasIdea"
                rows="3"
                placeholder="Share your preferred canvas size, color mood, or the person's name for Arabic calligraphy..."
              ></textarea>
            </div>

            <button type="submit" class="btn btn-primary">
              Generate DM for Price / Commissions
            </button>
          </form>

          <div class="dm-preview-card">
            <div>
              <span class="eyebrow">Instagram DM Draft (@cleora.azahra)</span>
              <div id="dm-output" class="dm-message-box" role="region" aria-live="polite">
                Hi Cleora! I'd like to ask about a Custom Acrylic Painting commission and check pricing/availability. Here are my idea details: [your notes].
              </div>
            </div>

            <div>
              <p id="copy-status" class="status-note" role="status" aria-live="polite"></p>
              <div style="display: flex; flex-wrap: wrap; gap: 0.65rem; margin-top: 0.5rem;">
                <button type="button" id="copy-dm-btn" class="btn btn-outline btn-sm">
                  Copy DM Text
                </button>
                <a
                  href="https://www.instagram.com/cleora.azahra/"
                  target="_blank"
                  rel="noopener noreferrer"
                  class="btn btn-primary btn-sm"
                >
                  Open @cleora.azahra on Instagram
                </a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>

  <!-- Lightbox Modal for Artwork Inspection -->
  <div
    id="artwork-modal"
    class="modal-backdrop"
    role="dialog"
    aria-modal="true"
    aria-labelledby="modal-title"
  >
    <div class="modal-dialog">
      <div class="modal-img-wrap">
        <img id="modal-image" src="" alt="" />
      </div>
      <div class="modal-body">
        <div>
          <span id="modal-category" class="artwork-cat"></span>
          <h3 id="modal-title" class="artwork-title"></h3>
          <p id="modal-desc" class="artwork-desc"></p>
        </div>
        <div style="display: flex; flex-wrap: wrap; gap: 0.6rem;">
          <button type="button" id="modal-dm-btn" class="btn btn-primary btn-sm">
            DM for Price / Commissions
          </button>
          <button type="button" id="modal-close-btn" class="btn btn-outline btn-sm">
            Close
          </button>
        </div>
      </div>
    </div>
  </div>

  <footer class="site-footer">
    <div class="container footer-inner">
      <div>
        <strong>Paintings by Cleora Azahra</strong> &bull; Custom Acrylic, 3D Art &amp; Arabic Calligraphy
      </div>
      <div>
        Instagram: <a href="https://www.instagram.com/cleora.azahra/" target="_blank" rel="noopener noreferrer"><strong>@cleora.azahra</strong></a>
        &bull; &copy; <span id="year"></span> Paintings by Cleora Azahra. All rights reserved.
      </div>
    </div>
  </footer>

  <script>
    const artworks = [
      {
        id: 'art-1',
        category: 'acrylic',
        categoryLabel: 'Custom Acrylic',
        title: 'Blush Peonies & Gold Outline',
        desc: 'Delicate pink and cream blooms accented with fine metallic gold lines on a soft blush canvas.',
        image: 'images/artwork-1.jpg',
        alt: 'Custom acrylic painting of blush pink peonies with metallic gold outlines'
      },
      {
        id: 'art-2',
        category: '3d',
        categoryLabel: '3D Art',
        title: 'Sculpted Peach Blossom & Brush',
        desc: 'Thick dimensional textured petals with subtle golden highlights and expressive relief.',
        image: 'images/artwork-2.jpg',
        alt: '3D textured painting of sculpted peach flower petals with gold accents'
      },
      {
        id: 'art-3',
        category: '3d',
        categoryLabel: '3D Art',
        title: 'Winding Pathway & Butterflies',
        desc: 'Warm earthy landscape with textured tree canopies, a winding path, and delicate butterflies.',
        image: 'images/artwork-3.jpg',
        alt: 'Textured landscape painting of a winding path lined with golden trees and butterflies'
      },
      {
        id: 'art-4',
        category: 'acrylic',
        categoryLabel: 'Custom Acrylic',
        title: 'White Phalaenopsis Orchids',
        desc: 'Luminous white and soft-blush orchids painted against a deep forest-green background.',
        image: 'images/artwork-4.jpg',
        alt: 'Custom acrylic painting of white orchids against a deep green background'
      },
      {
        id: 'art-5',
        category: 'acrylic',
        categoryLabel: 'Custom Acrylic',
        title: 'Pink Lotus & Lily Pads',
        desc: 'Graceful pink lotus blossoms and layered teal-green leaves on a warm cream canvas.',
        image: 'images/artwork-5.jpg',
        alt: 'Custom acrylic painting of pink lotus flowers and green lily pads'
      },
      {
        id: 'art-6',
        category: '3d',
        categoryLabel: '3D Art',
        title: 'Grand Golden Tree Trio',
        desc: 'Statement landscape featuring three golden-leafed trees over soft hills in a warm room setting.',
        image: 'images/artwork-6.jpg',
        alt: 'Large textured painting of three golden trees in a warm sunlit room'
      },
      {
        id: 'art-7',
        category: 'calligraphy',
        categoryLabel: 'Arabic Calligraphy',
        title: 'Floral Gold Arabic Name Piece',
        desc: 'Custom Arabic calligraphy rendered in shimmering gold surrounded by soft 3D pastel blossoms.',
        image: 'images/artwork-7.jpg',
        alt: 'Custom Arabic calligraphy artwork in gold surrounded by pastel 3D flowers'
      },
      {
        id: 'art-8',
        category: '3d',
        categoryLabel: '3D Art',
        title: 'Golden Canopy & Falling Petals',
        desc: 'Up-close view of rich textured bark, golden-toned foliage, and drifting accents.',
        image: 'images/artwork-8.jpg',
        alt: 'Close-up of 3D textured tree with golden canopy and falling accents'
      },
      {
        id: 'art-9',
        category: '3d',
        categoryLabel: '3D Art',
        title: 'Blush Blooms & Metallic Drips',
        desc: 'Layered dimensional flower petals paired with subtle vertical metallic drips.',
        image: 'images/artwork-9.jpg',
        alt: '3D textured blush flowers with subtle metallic gold drips'
      }
    ];

    const galleryGrid = document.getElementById('gallery-grid');
    const filterButtons = document.querySelectorAll('.filter-btn');
    const artCategorySelect = document.getElementById('art-category');
    const canvasIdeaInput = document.getElementById('canvas-idea');
    const buyerNameInput = document.getElementById('buyer-name');
    const dmOutput = document.getElementById('dm-output');
    const copyStatus = document.getElementById('copy-status');
    const commissionForm = document.getElementById('commission-form');
    const copyDmBtn = document.getElementById('copy-dm-btn');

    const modal = document.getElementById('artwork-modal');
    const modalImg = document.getElementById('modal-image');
    const modalCat = document.getElementById('modal-category');
    const modalTitle = document.getElementById('modal-title');
    const modalDesc = document.getElementById('modal-desc');
    const modalDmBtn = document.getElementById('modal-dm-btn');
    const modalCloseBtn = document.getElementById('modal-close-btn');

    document.getElementById('year').textContent = new Date().getFullYear();

    function buildDmMessage() {
      const name = buyerNameInput.value.trim();
      const category = artCategorySelect.value;
      const idea = canvasIdeaInput.value.trim();
      const greeting = name ? `Hi Cleora! I'm ${name}.` : 'Hi Cleora!';
      const details = idea ? ` Details: ${idea}` : ' I would love to ask about pricing, sizes, and commission slots.';
      return `${greeting} I'd like to DM for price / commissions on a "${category}" piece.${details}`;
    }

    function updateDmPreview() {
      dmOutput.textContent = buildDmMessage();
    }

    function selectCommissionCategory(label, referenceTitle = '') {
      const mapping = {
        'Custom Acrylic': 'Custom Acrylic Painting',
        'Custom Acrylic Painting': 'Custom Acrylic Painting',
        '3D Art': '3D Textured Art',
        '3D Textured Art': '3D Textured Art',
        'Arabic Calligraphy': "Arabic Calligraphy (Person's Name)",
        "Arabic Calligraphy (Person's Name)": "Arabic Calligraphy (Person's Name)"
      };
      if (mapping[label]) {
        artCategorySelect.value = mapping[label];
      }
      if (referenceTitle && !canvasIdeaInput.value.trim()) {
        canvasIdeaInput.value = `Inspired by "${referenceTitle}"`;
      }
      updateDmPreview();
      document.getElementById('commission').scrollIntoView({ behavior: 'smooth' });
    }

    function openModal(item) {
      modalImg.src = item.image;
      modalImg.alt = item.alt;
      modalCat.textContent = item.categoryLabel;
      modalTitle.textContent = item.title;
      modalDesc.textContent = item.desc;
      modalDmBtn.onclick = () => {
        closeModal();
        selectCommissionCategory(item.categoryLabel, item.title);
      };
      modal.classList.add('is-open');
      modalCloseBtn.focus();
    }

    function closeModal() {
      modal.classList.remove('is-open');
    }

    function renderGallery(filter = 'all') {
      galleryGrid.innerHTML = '';
      const filtered = filter === 'all'
        ? artworks
        : artworks.filter((item) => item.category === filter);

      filtered.forEach((item) => {
        const card = document.createElement('article');
        card.className = 'artwork-card';

        const thumb = document.createElement('div');
        thumb.className = 'artwork-thumb';
        thumb.setAttribute('role', 'button');
        thumb.setAttribute('tabindex', '0');
        thumb.setAttribute('aria-label', `View larger preview of ${item.title}`);

        const img = document.createElement('img');
        img.src = item.image;
        img.alt = item.alt;
        img.loading = 'lazy';

        thumb.appendChild(img);
        thumb.addEventListener('click', () => openModal(item));
        thumb.addEventListener('keydown', (e) => {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            openModal(item);
          }
        });

        const body = document.createElement('div');
        body.className = 'artwork-body';

        const topInfo = document.createElement('div');
        const catSpan = document.createElement('span');
        catSpan.className = 'artwork-cat';
        catSpan.textContent = item.categoryLabel;

        const h3 = document.createElement('h3');
        h3.className = 'artwork-title';
        h3.textContent = item.title;

        const p = document.createElement('p');
        p.className = 'artwork-desc';
        p.textContent = item.desc;

        topInfo.append(catSpan, h3, p);

        const actions = document.createElement('div');
        actions.className = 'artwork-actions';

        const viewBtn = document.createElement('button');
        viewBtn.type = 'button';
        viewBtn.className = 'btn btn-outline btn-sm';
        viewBtn.textContent = 'Inspect';
        viewBtn.addEventListener('click', () => openModal(item));

        const dmBtn = document.createElement('button');
        dmBtn.type = 'button';
        dmBtn.className = 'btn btn-primary btn-sm';
        dmBtn.textContent = 'DM for Price / Commissions';
        dmBtn.addEventListener('click', () => selectCommissionCategory(item.categoryLabel, item.title));

        actions.append(viewBtn, dmBtn);
        body.append(topInfo, actions);
        card.append(thumb, body);
        galleryGrid.appendChild(card);
      });
    }

    filterButtons.forEach((btn) => {
      btn.addEventListener('click', () => {
        filterButtons.forEach((b) => b.setAttribute('aria-pressed', 'false'));
        btn.setAttribute('aria-pressed', 'true');
        renderGallery(btn.dataset.filter);
      });
    });

    document.querySelectorAll('[data-dm-subject]').forEach((el) => {
      el.addEventListener('click', () => {
        selectCommissionCategory(el.dataset.dmSubject);
      });
    });

    [buyerNameInput, artCategorySelect, canvasIdeaInput].forEach((input) => {
      input.addEventListener('input', updateDmPreview);
      input.addEventListener('change', updateDmPreview);
    });

    commissionForm.addEventListener('submit', (e) => {
      e.preventDefault();
      updateDmPreview();
      copyStatus.textContent = 'DM message generated below. Click "Copy DM Text" and paste into @cleora.azahra.';
    });

    copyDmBtn.addEventListener('click', async () => {
      const text = dmOutput.textContent.trim();
      try {
        await navigator.clipboard.writeText(text);
        copyStatus.textContent = 'Copied to clipboard! Paste it directly into your Instagram DM to @cleora.azahra.';
      } catch {
        const tempArea = document.createElement('textarea');
        tempArea.value = text;
        document.body.appendChild(tempArea);
        tempArea.select();
        document.execCommand('copy');
        document.body.removeChild(tempArea);
        copyStatus.textContent = 'Copied to clipboard! Paste it directly into your Instagram DM to @cleora.azahra.';
      }
    });

    modalCloseBtn.addEventListener('click', closeModal);
    modal.addEventListener('click', (e) => {
      if (e.target === modal) closeModal();
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && modal.classList.contains('is-open')) {
        closeModal();
      }
    });

    renderGallery('all');
    updateDmPreview();
  </script>
</body>
</html>
"""

readme_txt = """Paintings by Cleora Azahra — Website Source Files
================================================

Folder Structure:
- index.html      -> Semantic HTML structure + gallery & DM inquiry script
- styles.css      -> Separated stylesheet (landscape layout, responsive grid, accessibility styles)
- images/         -> Place your portrait and 9 painting photos here:
    * cleora-portrait.jpg
    * artwork-1.jpg
    * artwork-2.jpg
    * artwork-3.jpg
    * artwork-4.jpg
    * artwork-5.jpg
    * artwork-6.jpg
    * artwork-7.jpg
    * artwork-8.jpg
    * artwork-9.jpg

How to Publish:
1. Upload index.html, styles.css, and the images/ folder to a GitHub repository and enable GitHub Pages (Settings -> Pages -> Branch: main), OR drag the folder onto https://app.netlify.com/drop.
2. Open the live public URL and verify all images, filters, modals, and "DM for Price / Commissions" buttons work smoothly.
"""

with open("paintings-by-cleora/index.html", "w", encoding="utf-8") as f:
    f.write(index_html)

with open("paintings-by-cleora/styles.css", "w", encoding="utf-8") as f:
    f.write(styles_css)

with open("paintings-by-cleora/images/README.txt", "w", encoding="utf-8") as f:
    f.write(readme_txt)

zip_path = "paintings-by-cleora-website.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, dirs, files in os.walk("paintings-by-cleora"):
        for file in files:
            full_path = os.path.join(root, file)
            arcname = os.path.relpath(full_path, ".")
            zf.write(full_path, arcname)

print("Created:", zip_path, os.path.exists(zip_path), os.path.getsize(zip_path))