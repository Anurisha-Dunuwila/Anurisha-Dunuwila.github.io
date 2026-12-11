/**
 * Renders entry cards (title, meta, description, images) into every
 * `[data-entries="<key>"]` container from window.SITE_ENTRIES.
 * Layout is chosen per container: `data-layout="grid"` gives two equal-height
 * columns; the default is a single-column list that alternates image sides.
 *
 * Must load after assets/js/data/entries.js and before assets/js/main.js,
 * so GLightbox and AOS (initialised in main.js) pick up the generated markup.
 * Content strings are authored HTML (trusted); only attribute values are escaped.
 */
(function() {
  "use strict";

  const data = window.SITE_ENTRIES || {};

  const attr = (value) => String(value).replace(/"/g, '&quot;').replace(/</g, '&lt;');

  function renderDescription(description) {
    if (!description) return '';
    const paragraphs = Array.isArray(description) ? description : [description];
    return paragraphs.map(p => `<p class="entry-desc">${p}</p>`).join('');
  }

  function renderLinks(links) {
    if (!links || !links.length) return '';
    return `<p class="entry-links">${links.map(link =>
      `<a href="${attr(link.href)}" target="_blank" rel="noopener"><i class="bi bi-box-arrow-up-right"></i> ${link.label}</a>`
    ).join('')}</p>`;
  }

  /**
   * One fixed-size frame per card. Each image is shown uncropped over a blurred copy of
   * itself; several images form a stacked deck (first on top) that opens as a lightbox gallery.
   */
  function renderMedia(media, galleryId, title) {
    if (!media || !media.length) return '';
    const n = media.length;
    const frames = media.map((img, i) =>
      `<a href="${attr(img.src)}" class="media-frame glightbox" data-gallery="${galleryId}" data-title="${attr(title)}" style="--i:${i}">` +
        `<span class="media-backdrop" style="background-image:url('${attr(img.src)}')"></span>` +
        `<img src="${attr(img.src)}" alt="${attr(img.alt || title)}" loading="lazy">` +
      `</a>`
    ).join('');
    const count = n > 1 ? `<span class="media-count"><i class="bi bi-images"></i> ${n} photos</span>` : '';
    return `<div class="entry-media${n > 1 ? ' is-deck' : ''}" style="--n:${n}">` +
      `${frames}${count}<span class="media-zoom"><i class="bi bi-arrows-fullscreen"></i></span></div>`;
  }

  // Grid layouts keep every block the same shape, so entries without images get an icon tile
  function renderPlaceholder(icon) {
    return `<div class="entry-media is-placeholder" aria-hidden="true"><i class="bi bi-${icon}"></i></div>`;
  }

  function renderEntry(entry, index, key, defaultIcon, layout) {
    const galleryId = `${key}-${index}`;
    const icon = entry.icon || defaultIcon;
    const hasMedia = entry.media && entry.media.length;
    const media = hasMedia
      ? renderMedia(entry.media, galleryId, entry.title)
      : (layout === 'grid' ? renderPlaceholder(icon) : '');
    return `
      <article class="entry-card" data-aos="fade-up">
        <div class="entry-body">
          <div class="entry-head">
            <div class="icon flex-shrink-0"><i class="bi bi-${icon}"></i></div>
            <div>
              <h4>${entry.title}</h4>
              ${entry.meta ? `<p class="entry-meta">${entry.meta}</p>` : ''}
            </div>
          </div>
          ${renderDescription(entry.description)}
          ${renderLinks(entry.links)}
        </div>
        ${media}
      </article>`;
  }

  document.querySelectorAll('[data-entries]').forEach(container => {
    const key = container.getAttribute('data-entries');
    const section = data[key];
    if (!section) {
      console.warn(`No entries defined for "${key}" in window.SITE_ENTRIES`);
      return;
    }
    const layout = container.getAttribute('data-layout') || 'list';
    container.innerHTML = section.items
      .map((entry, i) => renderEntry(entry, i, key, section.icon || 'award', layout))
      .join('');
  });

})();
