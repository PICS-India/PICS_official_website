const REEL = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0];

   
                                                                               
                                                                   
                                                   
   
function StatNumber({ value }) {
  const isLoneZero = value === '0';
  let digitIndex = 0;

  return (
    <div className="stat__number" role="img" aria-label={value} data-n={value}>
      <span className="stat__glyphs" aria-hidden="true">
        {[...value].map((char, i) => {
          if (!/\d/.test(char)) {
            return <span className="stat__suffix" key={i}>{char}</span>;
          }
          const n = digitIndex;
          digitIndex += 1;
          const digit = Number(char);
                                                                                                 
          const travel = isLoneZero ? 0 : digit === 0 ? 10 : digit;
          return (
            <span
              key={i}
              className={`stat__digit${isLoneZero ? ' stat__digit--zero' : ''}`}
              style={{ '--y': `-${travel}em`, '--t': `${(1.2 + n * 0.35).toFixed(2)}s`, '--w': `${(n * 0.1).toFixed(1)}s` }}
            >
              <span className="stat__reel">
                {REEL.map((r, k) => <b key={k}>{r}</b>)}
              </span>
            </span>
          );
        })}
      </span>
    </div>
  );
}

export default StatNumber;
