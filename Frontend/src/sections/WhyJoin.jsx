import { whyJoin } from '../data/home.js';

                                                                 
const ICONS = {
  person: (
    <>
      <circle cx="12" cy="8" r="4" />
      <path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7" />
    </>
  ),
  checklist: (
    <>
      <path d="M9 6h11M9 12h11M9 18h11" />
      <path d="M3.5 6l1.5 1.5L7.5 5M3.5 12l1.5 1.5L7.5 11M3.5 18l1.5 1.5L7.5 17" />
    </>
  ),
  award: (
    <>
      <circle cx="12" cy="9" r="6" />
      <path d="M8.5 14L7 22l5-3 5 3-1.5-8" />
    </>
  ),
};

function WhyJoin() {
  return (
    <section className="section section--alt" aria-labelledby="why-heading">
      <div className="container">
        <h2 id="why-heading" className="section__title">{whyJoin.title}</h2>
        <div className="grid grid--3">
          {whyJoin.items.map((item, index) => (
            <div className="card" key={item.title}>
              <div className={`icon-badge icon-badge--${item.tone}`} style={{ '--n': index }}>
                <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[item.icon]}</svg>
              </div>
              <h3 className="card__title">{item.title}</h3>
              <p>{item.text}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default WhyJoin;
