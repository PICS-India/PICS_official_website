import { useEffect, useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import Logo from './Logo.jsx';
import ColorBar from './ColorBar.jsx';
import UtilityBar from './UtilityBar.jsx';
import { SITE, registerLinkProps } from '../config/site.js';

const links = [
  { to: '/', label: 'Home' },
  { to: '/#about', label: 'About' },
  { to: '/#levels', label: 'Programme' },
  { to: '/events', label: 'Events' },
  { to: '/#updates', label: 'Updates' },
  { to: '/#faq', label: 'FAQ' },
];

function isActive(link, { pathname, hash }) {
  if (link.to === '/events') return pathname.startsWith('/events');
  if (link.to === '/') return pathname === '/' && !hash;
  return pathname === '/' && hash === link.to.slice(1);
}

function RegisterLink({ className, children }) {
  const props = registerLinkProps();
  return props.href ? (
    <a className={className} {...props}>{children}</a>
  ) : (
    <Link className={className} to={props.to}>{children}</Link>
  );
}

function Masthead() {
  return (
    <div className="masthead">
      <div className="container masthead__inner">
        <Link to="/" className="masthead__id" aria-label="PICS home">
          <Logo variant="masthead" />
          <span className="masthead__text">
            <span className="masthead__name">{SITE.fullName}</span>
            <br />
            <span className="masthead__sub">{SITE.descriptor}</span>
          </span>
        </Link>
        <div className="masthead__cohort">
          <b>{SITE.cohort.name}</b>
          {SITE.cohort.dates}
        </div>
      </div>
    </div>
  );
}

function Navbar() {
  const [isOpen, setIsOpen] = useState(false);
  const location = useLocation();

  useEffect(() => {
    setIsOpen(false);
  }, [location.pathname, location.hash]);

  useEffect(() => {
    const onKeyDown = (event) => {
      if (event.key === 'Escape') setIsOpen(false);
    };
    document.addEventListener('keydown', onKeyDown);
    return () => document.removeEventListener('keydown', onKeyDown);
  }, []);

  return (
    <header className="site-header">
      <UtilityBar />
      <Masthead />
      <ColorBar />
      <div className="navbar">
        <div className="container navbar__inner">
          <nav
            id="primary-navigation"
            className={`navbar__menu${isOpen ? ' navbar__menu--open' : ''}`}
            aria-label="Primary"
          >
            <ul className="navbar__list">
              {links.map((link) => {
                const active = isActive(link, location);
                return (
                  <li key={link.label}>
                    <Link
                      to={link.to}
                      className={`navbar__link${active ? ' navbar__link--active' : ''}`}
                      aria-current={active ? (link.to.includes('#') ? 'location' : 'page') : undefined}
                    >
                      {link.label}
                    </Link>
                  </li>
                );
              })}
            </ul>
          </nav>

          <div className="navbar__actions">
            <RegisterLink className="navbar__cta">Register</RegisterLink>
            <button
              type="button"
              className="navbar__toggle"
              aria-expanded={isOpen}
              aria-controls="primary-navigation"
              aria-label={isOpen ? 'Close menu' : 'Open menu'}
              onClick={() => setIsOpen((open) => !open)}
            >
              <span className="navbar__toggle-bar" />
              <span className="navbar__toggle-bar" />
              <span className="navbar__toggle-bar" />
            </button>
          </div>
        </div>
      </div>
    </header>
  );
}

export default Navbar;
