document.addEventListener('DOMContentLoaded', function () {
  const menuToggle = document.getElementById('menuToggle');
  const nav = document.getElementById('mainNav');

  if (menuToggle && nav) {
    menuToggle.addEventListener('click', function () {
      nav.classList.toggle('open');
    });
  }

  const pollNotifications = () => {
    fetch('/api/notifications')
      .then((res) => res.json())
      .then((data) => {
        if (!data || !data.notifications) return;
        const count = data.unread_count || 0;
        const navLinks = document.querySelectorAll('.main-nav a');
        navLinks.forEach((link) => {
          if (link.textContent.trim() === 'Notifications') {
            const badge = link.querySelector('.notif-badge');
            if (count > 0) {
              if (!badge) {
                const node = document.createElement('span');
                node.className = 'notif-badge';
                node.textContent = count;
                link.appendChild(node);
              } else {
                badge.textContent = count;
              }
            } else if (badge) {
              badge.remove();
            }
          }
        });
      })
      .catch(() => {});
  };

  setInterval(pollNotifications, 15000);
  pollNotifications();
});
