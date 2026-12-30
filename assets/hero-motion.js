/* Local decorative motion: do not download or play it for reduced-motion users. */
(() => {
  const video = document.querySelector('.hero-motion');
  const toggle = document.querySelector('#motion-toggle');
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  let userPaused = false;
  const updateButton = () => {
    toggle.textContent = video.paused ? 'Play background' : 'Pause background';
    toggle.setAttribute('aria-pressed', String(video.paused));
  };
  const start = async () => {
    if (preference.matches || userPaused || document.hidden) return;
    if (!video.getAttribute('src')) video.src = video.dataset.source;
    video.muted = true;
    try { await video.play(); toggle.hidden = false; updateButton(); }
    catch (_) { toggle.hidden = false; updateButton(); }
  };
  const sync = () => {
    if (preference.matches) {
      video.pause();
      video.removeAttribute('src');
      video.load();
      toggle.hidden = true;
    } else if (document.hidden || userPaused) {
      video.pause();
    } else start();
  };
  toggle.addEventListener('click', () => {
    userPaused = !video.paused;
    if (userPaused) video.pause(); else start();
  });
  video.addEventListener('play', updateButton);
  video.addEventListener('pause', updateButton);
  video.addEventListener('error', () => { toggle.hidden = true; });
  preference.addEventListener('change', sync);
  document.addEventListener('visibilitychange', sync);
  sync();
})();

