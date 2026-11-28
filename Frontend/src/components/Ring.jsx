const SPOKES = Array.from({ length: 24 }, (_, i) => i * 15);

                                                                      
function Ring({ className = '' }) {
  return (
    <svg
      className={className}
      viewBox="0 0 200 200"
      aria-hidden="true"
      focusable="false"
      fill="none"
      stroke="#0A57E5"
    >
      <circle cx="100" cy="100" r="94" strokeWidth="2" />
      <circle cx="100" cy="100" r="70" strokeWidth="1" strokeDasharray="2 6" />
      <circle cx="100" cy="100" r="10" strokeWidth="2" />
      <g strokeWidth=".8" opacity=".7">
        {SPOKES.map((angle) => (
          <line key={angle} x1="100" y1="100" x2="100" y2="14" transform={`rotate(${angle} 100 100)`} />
        ))}
      </g>
    </svg>
  );
}

export default Ring;
