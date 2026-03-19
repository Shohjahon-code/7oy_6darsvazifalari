// Tailwind Config
if (typeof tailwind !== 'undefined') {
  tailwind.config = {
    theme: {
      extend: {
        colors: {
          primary: {
            300: '#7dd3fc',
            400: '#38bdf8',
            500: '#0ea5e9',
            600: '#0284c7',
          },
          accent: {
            400: '#818cf8',
            500: '#6366f1',
          },
          dark: {
            900: '#0a0f1e',
            800: '#111827',
            700: '#1f2937',
            600: '#374151',
          }
        },
        fontFamily: {
          outfit: ['Outfit', 'sans-serif'],
        }
      }
    }
  }
}

// Mobile Menu Toggle
function toggleMenu() {
  const menu = document.getElementById('mobile-menu');
  if (menu) {
    menu.classList.toggle('hidden');
  }
}

// Animate skill bars on page load
function animateSkillBars() {
  const bars = document.querySelectorAll('.skill-bar-fill');
  bars.forEach(bar => {
    const targetWidth = bar.getAttribute('data-width');
    if (targetWidth) {
      bar.style.width = targetWidth + '%';
    }
  });
}

// Run skill bars when skills section enters viewport
const skillSection = document.querySelector('#skills');
if (skillSection) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        animateSkillBars();
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.3 });
  observer.observe(skillSection);
} else {
  document.addEventListener('DOMContentLoaded', animateSkillBars);
}

// Toast Notification System
const Toast = {
  container: null,

  init() {
    if (!this.container) {
      this.container = document.createElement('div');
      this.container.className = 'fixed bottom-5 right-5 z-50 flex flex-col gap-3 font-outfit';
      document.body.appendChild(this.container);
    }
  },

  show(message, type = 'success') {
    this.init();

    const bgClass =
      type === 'success' ? 'bg-green-500/20 border-green-500' :
      type === 'error'   ? 'bg-red-500/20 border-red-500' :
                           'bg-primary-400/20 border-primary-400';

    const iconClass =
      type === 'success' ? 'fa-check-circle text-green-400' :
      type === 'error'   ? 'fa-times-circle text-red-400' :
                           'fa-info-circle text-primary-400';

    const toast = document.createElement('div');
    toast.className = `glass flex items-center gap-3 px-4 py-3 rounded-lg border-l-4 shadow-lg min-w-[250px] max-w-[340px] toast-enter ${bgClass}`;
    toast.innerHTML = `
      <i class="fas ${iconClass} text-xl"></i>
      <p class="text-white text-sm font-medium flex-1">${message}</p>
      <button onclick="this.parentElement.style.display='none'"
              class="text-gray-400 hover:text-white transition ml-2">
        <i class="fas fa-times text-xs"></i>
      </button>
    `;

    this.container.appendChild(toast);

    setTimeout(() => {
      if (toast.parentElement) {
        toast.classList.replace('toast-enter', 'toast-exit');
        setTimeout(() => toast.remove(), 320);
      }
    }, 3200);
  }
};

// Active nav link highlight
document.addEventListener('DOMContentLoaded', () => {
  const currentPath = window.location.pathname;

  document.querySelectorAll('[data-nav-link]').forEach(link => {
    const href = link.getAttribute('href');
    if (href && (currentPath === href || (href !== '/' && currentPath.startsWith(href)))) {
      link.classList.add('text-primary-400', 'font-semibold');
      link.classList.remove('text-gray-300');
    }
  });

  // Footer current year
  const yearSpan = document.getElementById('current-year');
  if (yearSpan) {
    yearSpan.textContent = new Date().getFullYear();
  }

  // Close mobile menu when clicking outside
  document.addEventListener('click', (e) => {
    const menu = document.getElementById('mobile-menu');
    const btn = document.getElementById('menu-toggle-btn');
    if (menu && !menu.classList.contains('hidden')) {
      if (!menu.contains(e.target) && btn && !btn.contains(e.target)) {
        menu.classList.add('hidden');
      }
    }
  });
});
