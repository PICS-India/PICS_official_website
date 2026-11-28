import { useEffect, useRef, useState } from 'react';
import Ring from '../components/Ring.jsx';
import StatNumber from '../components/StatNumber.jsx';
import { about } from '../data/home.js';

function Paragraph({ parts }) {
  return (
    <p className="lead">
      {parts.map((part, index) =>
        typeof part === 'string' ? part : <mark key={index}>{part.mark}</mark>
      )}
    </p>
  );
}

function About() {
  const statsRef = useRef(null);
  const [go, setGo] = useState(false);

                                                                  
  useEffect(() => {
    const el = statsRef.current;
    if (!el || !('IntersectionObserver' in window)) {
      setGo(true);
      return undefined;
    }
    const observer = new IntersectionObserver(
      (entries) => {
        if (entries.some((entry) => entry.isIntersecting)) {
          setGo(true);
          observer.disconnect();
        }
      },
      { threshold: 0.35 }
    );
    observer.observe(el);
    return () => observer.disconnect();
  }, []);

  return (
    <section className="section about" id="about" aria-labelledby="about-heading">
      <div className="container">
        <div className="about__intro">
          <div>
            <span className="tag">{about.tag}</span>
            <h2 id="about-heading" className="about__title">{about.title}</h2>
            {about.paragraphs.map((parts, index) => <Paragraph key={index} parts={parts} />)}
          </div>
          <Ring className="about__art" />
        </div>

        <div className={`stats${go ? ' stats--go' : ''}`} ref={statsRef}>
          {about.stats.map((stat) => (
            <div className={`stat stat--${stat.tone}`} key={stat.label}>
              <StatNumber value={stat.value} />
              <div className="stat__rule" />
              <p className="stat__label">{stat.label}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default About;
