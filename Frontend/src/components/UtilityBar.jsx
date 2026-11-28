import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { SITE } from '../config/site.js';

const SIZES = [
  { id: 'sm', label: 'A-', aria: 'Decrease text size' },
  { id: 'md', label: 'A', aria: 'Normal text size' },
  { id: 'lg', label: 'A+', aria: 'Increase text size' },
];
const STORAGE_KEY = 'pics-text-size';

function readStoredSize() {
  try {
    const stored = window.localStorage.getItem(STORAGE_KEY);
    return SIZES.some((s) => s.id === stored) ? stored : 'md';
  } catch {
    return 'md';
  }
}

                                                                                     
function UtilityBar() {
  const [size, setSize] = useState(readStoredSize);

  useEffect(() => {
    document.documentElement.dataset.textSize = size;
    try {
      window.localStorage.setItem(STORAGE_KEY, size);
    } catch {
      // Storage may be unavailable in private browsing or restricted contexts.
    }
  }, [size]);

  return (
    <div className="utility">
      <div className="container utility__inner">
        <div className="utility__group">
          <span>An initiative of {SITE.organisation}</span>
          <span className="utility__sep utility__hide" aria-hidden="true" />
          <span className="utility__hide">{SITE.research_centre}</span>
        </div>
        <div className="utility__group">
          <a className="utility__skip" href="#main-content">Skip to main content</a>
          <span className="utility__sep" aria-hidden="true" />
          <span className="utility__sizes" role="group" aria-label="Text size">
            {SIZES.map((s) => (
              <button
                key={s.id}
                type="button"
                aria-label={s.aria}
                aria-pressed={size === s.id}
                onClick={() => setSize(s.id)}
              >
                {s.label}
              </button>
            ))}
          </span>
          <span className="utility__sep" aria-hidden="true" />
          <span>
            <Link to="/" lang="en" aria-current="true">English</Link>
            {' | '}
            {SITE.hindiUrl ? (
              <a href={SITE.hindiUrl} lang="hi" hrefLang="hi">हिन्दी</a>
            ) : (
              <span lang="hi" title="Hindi version coming soon">हिन्दी</span>
            )}
          </span>
        </div>
      </div>
    </div>
  );
}

export default UtilityBar;
