import { Link } from 'react-router-dom';
import Button from '../components/Button.jsx';
import { programme } from '../data/home.js';

function Programme() {
  return (
    <section className="section" id="levels" aria-labelledby="levels-heading">
      <div className="container">
        <h2 id="levels-heading" className="section__title">{programme.title}</h2>
        <div className="grid grid--2">
          {programme.levels.map((level) => (
            <div className="flip" key={level.title}>
              <div className="flip__inner">
                <div className={`card card--top card--${level.tone} flip__front`}>
                  <span className={`tag tag--${level.tone}`}>{level.tag}</span>
                  <h3 className="level__title">{level.title}</h3>
                  <p>{level.text}</p>
                  <Button variant={level.variant} to="/#events">{level.cta}</Button>
                </div>
                
                <Link
                  to="/#events"
                  className={`flip__back flip__back--${level.tone}`}
                  aria-hidden="true"
                  tabIndex={-1}
                >
                  <strong>{level.flipStat}</strong>
                  <span>{level.title}</span>
                </Link>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default Programme;
