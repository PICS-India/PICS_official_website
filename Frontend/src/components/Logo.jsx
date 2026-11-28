import { SITE } from '../config/site.js';

   
                                                                        
                                                                        
   
function Logo({ variant = 'masthead', className = '' }) {
  return (
    <span className={`logo logo--${variant} ${className}`.trim()}>
      <span className="visually-hidden">PICS</span>
      <span className="logo__mark" aria-hidden="true">
        {'PICS'.split('').map((letter) => (
          <span key={letter}>{letter}</span>
        ))}
      </span>
      <small className="logo__tag" aria-hidden="true">{SITE.tagline}</small>
    </span>
  );
}

export default Logo;
