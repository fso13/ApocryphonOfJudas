(function () {
  'use strict';

  // Mobile nav
  const navToggle = document.getElementById('navToggle');
  const navLinks = document.getElementById('navLinks');

  if (navToggle && navLinks) {
    navToggle.addEventListener('click', () => {
      navLinks.classList.toggle('open');
    });

    navLinks.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => navLinks.classList.remove('open'));
    });
  }

  // Scroll reveal — chapters
  const chapters = document.querySelectorAll('.chapter');
  const testimonies = document.querySelectorAll('.testimony');

  const observerOptions = {
    root: null,
    rootMargin: '0px 0px -80px 0px',
    threshold: 0.15,
  };

  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
      }
    });
  }, observerOptions);

  chapters.forEach((chapter, i) => {
    chapter.style.transitionDelay = `${i * 0.08}s`;
    revealObserver.observe(chapter);
  });

  testimonies.forEach((item, i) => {
    item.style.transitionDelay = `${i * 0.1}s`;
    revealObserver.observe(item);
  });

  // Nav background on scroll
  const nav = document.getElementById('nav');
  let lastScroll = 0;

  window.addEventListener('scroll', () => {
    const current = window.scrollY;
    if (nav) {
      if (current > 100) {
        nav.style.boxShadow = '0 4px 30px rgba(0,0,0,0.7), 0 0 20px rgba(122,21,21,0.15)';
      } else {
        nav.style.boxShadow = 'none';
      }
    }
    lastScroll = current;
  }, { passive: true });

  // Evidence pins pulse on hover (board center glow)
  const pins = document.querySelectorAll('.evidence-pin:not(.evidence-pin--center)');
  const center = document.querySelector('.evidence-pin--center');

  pins.forEach((pin) => {
    pin.addEventListener('mouseenter', () => {
      if (center) center.style.boxShadow = '0 0 30px rgba(122, 21, 21, 0.4)';
    });
    pin.addEventListener('mouseleave', () => {
      if (center) center.style.boxShadow = 'none';
    });
  });

  // Smooth section highlight in nav (optional active state)
  const sections = document.querySelectorAll('section[id], header[id]');
  const navAnchors = document.querySelectorAll('.nav-links a');

  const sectionObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const id = entry.target.getAttribute('id');
          navAnchors.forEach((a) => {
            a.style.color =
              a.getAttribute('href') === `#${id}`
                ? 'var(--gold)'
                : '';
          });
        }
      });
    },
    { rootMargin: '-40% 0px -55% 0px', threshold: 0 }
  );

  sections.forEach((section) => sectionObserver.observe(section));
})();
