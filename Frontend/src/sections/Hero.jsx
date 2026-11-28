import Button from '../components/Button.jsx';
import KineticHeading from '../components/KineticHeading.jsx';
import Ring from '../components/Ring.jsx';
import { heroSlides, heroTagline, heroContent } from '../data/home.js';

const DOC_LINES = [
  { width: '40%', accent: true },
  { width: '90%' },
  { width: '75%' },
  { width: '85%' },
  { width: '55%' },
];

function Hero() {
  return (
    <header className="container hero" aria-labelledby="hero-heading">
      <div>
        <span className="tag">{heroContent.tag}</span>
        <KineticHeading
          id="hero-heading"
          className="hero__title"
          text={heroContent.title}
          emphasis={heroContent.emphasis}
        />
        <p className="lead">{heroContent.lead}</p>
        <div className="hero__actions">
          <Button variant="red" to="/#levels">{heroContent.primaryCta}</Button>
          <Button variant="outline" to="/#about">{heroContent.secondaryCta}</Button>
        </div>
      </div>

      <div className="hero__art">
        <Ring className="hero__ring" />
        <svg className="hero__net" viewBox="0 0 170 120" aria-hidden="true" focusable="false">
          <g stroke="#0B1F4D" strokeWidth="1.5" opacity=".5" fill="none">
            <path d="M20 90L60 40L110 70L150 20M60 40L90 100M110 70L90 100" />
          </g>
          <circle cx="20" cy="90" r="7" fill="#0A57E5" />
          <circle cx="60" cy="40" r="7" fill="#E61117" />
          <circle cx="110" cy="70" r="7" fill="#FEA500" />
          <circle cx="150" cy="20" r="7" fill="#008001" />
          <circle cx="90" cy="100" r="7" fill="#0B1F4D" />
        </svg>
        <div className="hero__doc" aria-hidden="true">
          {DOC_LINES.map((line, index) => (
            <i key={index} className={line.accent ? 'hero__doc-line--accent' : undefined} style={{ width: line.width }} />
          ))}
        </div>

        <div className="stage" role="img" aria-label={heroTagline}>
          {heroSlides.map((slide, index) => (
            <div
              key={slide.id}
              className="stage__slide"
              style={{
                background: slide.bg,
                '--c': slide.glowA,
                '--d': slide.glowB,
                '--t': slide.text,
                animationDelay: `${index * 4}s`,
              }}
            >
              <b>
                {slide.lines[0]}
                <br />
                {slide.lines[1]}
              </b>
            </div>
          ))}
        </div>
      </div>
    </header>
  );
}

export default Hero;
