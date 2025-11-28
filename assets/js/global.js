document.addEventListener('DOMContentLoaded', () => {
    // 1. Icons
    if (typeof lucide !== 'undefined') {
        lucide.createIcons();
    }

    // 2. Custom Cursor
    let cursorDot = document.getElementById('cursor-dot');
    if (!cursorDot) {
        cursorDot = document.createElement('div');
        cursorDot.id = 'cursor-dot';
        cursorDot.className = 'cursor-dot';
        document.body.appendChild(cursorDot);
    }

    if (cursorDot) {
        let mouseX = 0, mouseY = 0;
        let cursorX = 0, cursorY = 0;

        document.addEventListener('mousemove', (e) => {
            mouseX = e.clientX;
            mouseY = e.clientY;
        });

        function animateCursor() {
            // Lerp for delay/lag
            cursorX += (mouseX - cursorX) * 0.15;
            cursorY += (mouseY - cursorY) * 0.15;

            cursorDot.style.transform = `translate(${cursorX}px, ${cursorY}px) translate(-50%, -50%)`;
            requestAnimationFrame(animateCursor);
        }
        animateCursor();
    }

    // 3. Lenis Smooth Scroll (Tuned for heavier feel)
    if (typeof Lenis !== 'undefined') {
        const lenis = new Lenis({
            duration: 3.5, // Slower
            easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
            direction: 'vertical',
            gestureDirection: 'vertical',
            smooth: true,
            mouseMultiplier: 0.6, // More scroll needed for movement
            smoothTouch: false,
            touchMultiplier: 2,
        })

        function raf(time) {
            lenis.raf(time)
            requestAnimationFrame(raf)
        }

        requestAnimationFrame(raf)
    }

    // 4. Header & Menu Interaction
    const nav = document.getElementById('main-nav');
    const menuBtn = document.getElementById('menu-btn');
    const menuOverlay = document.getElementById('menu-overlay');
    let isMenuOpen = false;

    if (nav && menuBtn) {
        const menuLines = document.querySelectorAll('.menu-line');
        const logoBg = document.getElementById('logo-bg');
        const logoLine = document.getElementById('logo-line');
        const navInfo = document.getElementById('nav-info');

        // Menu Click
        menuBtn.addEventListener('click', () => {
            isMenuOpen = !isMenuOpen;

            if (isMenuOpen) {
                menuOverlay.classList.add('active');
                // Change menu button to X or similar (optional, usually just animates)
                // Here we keep lines but maybe rotate them or just keep as is for now
                document.body.style.overflow = 'hidden'; // Lock scroll
            } else {
                menuOverlay.classList.remove('active');
                document.body.style.overflow = ''; // Unlock scroll
            }
        });

        // Close menu when clicking a link inside it
        if (menuOverlay) {
            const menuLinks = menuOverlay.querySelectorAll('a');
            menuLinks.forEach(link => {
                link.addEventListener('click', () => {
                    isMenuOpen = false;
                    menuOverlay.classList.remove('active');
                    document.body.style.overflow = '';
                });
            });
        }

        // Scroll Logic
        window.addEventListener('scroll', () => {
            // Only apply scroll logic if menu is CLOSED
            if (isMenuOpen) return;

            if (window.scrollY > 100) {
                // Scrolled State
                nav.classList.add('bg-white', 'text-black', 'py-4');
                nav.classList.remove('mix-blend-difference', 'text-white', 'p-6', 'md:p-8');
                nav.classList.add('p-4', 'md:p-6');

                if (navInfo) navInfo.classList.add('opacity-0', 'pointer-events-none');

                menuLines.forEach(line => {
                    line.classList.remove('bg-white');
                    line.classList.add('bg-black');
                });

                if (logoBg) {
                    logoBg.classList.remove('bg-white');
                    logoBg.classList.add('bg-black');
                }
                if (logoLine) {
                    logoLine.classList.remove('bg-black');
                    logoLine.classList.add('bg-white');
                }

            } else {
                // Top State
                nav.classList.remove('bg-white', 'text-black', 'py-4');
                nav.classList.add('mix-blend-difference', 'text-white', 'p-6', 'md:p-8');
                nav.classList.remove('p-4', 'md:p-6');

                if (navInfo) navInfo.classList.remove('opacity-0', 'pointer-events-none');

                menuLines.forEach(line => {
                    line.classList.add('bg-white');
                    line.classList.remove('bg-black');
                });

                if (logoBg) {
                    logoBg.classList.add('bg-white');
                    logoBg.classList.remove('bg-black');
                }
                if (logoLine) {
                    logoLine.classList.add('bg-black');
                    logoLine.classList.remove('bg-white');
                }
            }
        });
    }
});
