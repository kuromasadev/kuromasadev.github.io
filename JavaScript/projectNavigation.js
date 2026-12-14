const sidebar = document.querySelector('.project-sidebar');
if (sidebar) {
  const updateHeight = () => {
    const height = getComputedStyle(sidebar).position === 'sticky' ? sidebar.getBoundingClientRect().height : 0;
    document.documentElement.style.setProperty('--navigation-height', `${height + 16}px`);
  };
  new ResizeObserver(updateHeight).observe(sidebar);
  const current = sidebar.querySelector('.project-list a[aria-current="page"]');
  const list = sidebar.querySelector('.project-list');
  if (current && list && getComputedStyle(list).display === 'flex') {
    // Keep the current project visible when the mobile project list overflows.
    list.scrollLeft = current.offsetLeft - list.offsetLeft;
  }
}
