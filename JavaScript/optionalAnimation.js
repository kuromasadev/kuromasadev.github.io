// Media URLs are attached only after an explicit request to play an animation.
document.querySelectorAll('[data-animation]').forEach((container) => {
  const video = container.querySelector('video');
  const button = container.querySelector('button');
  const status = container.querySelector('[role="status"]');
  let requested = false;
  button.hidden = false;

  const showPoster = (message = '') => {
    requested = false;
    video.pause();
    video.hidden = true;
    button.textContent = 'Play animation';
    button.setAttribute('aria-pressed', 'false');
    status.textContent = message;
  };

  button.addEventListener('click', async () => {
    if (requested) {
      showPoster();
      return;
    }
    requested = true;
    button.textContent = 'Stop animation';
    button.setAttribute('aria-pressed', 'true');
    status.textContent = 'Loading animation…';
    if (!video.getAttribute('src')) video.src = video.dataset.src;
    try {
      await video.play();
      if (requested) {
        video.hidden = false;
        status.textContent = '';
      }
    } catch (error) {
      if (requested) showPoster('Animation could not play. You can still browse every project.');
    }
  });
  video.addEventListener('error', () => {
    showPoster('Animation could not load. You can still browse every project.');
  });
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) showPoster();
  });
});
