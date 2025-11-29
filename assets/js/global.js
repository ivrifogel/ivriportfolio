document.addEventListener('DOMContentLoaded', () => {
    // 0. URL Rewrite
    try {
        const path = window.location.pathname;
        if (path.endsWith('index.html')) {
            let newPath = path.substring(0, path.length - 'index.html'.length);
            if (newPath === '/' || newPath === '') {
                 newPath = '/home';
            }
            window.history.replaceState(null, '', newPath);
        } else if (path === '/') {
            window.history.replaceState(null, '', '/home');
        }
    } catch (e) {
        console.log('URL rewrite failed (likely local file system restrictions).');
    }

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
            // No delay
            cursorX = mouseX;
            cursorY = mouseY;

            cursorDot.style.transform = `translate(${cursorX}px, ${cursorY}px) translate(-50%, -50%)`;
            requestAnimationFrame(animateCursor);
        }
        animateCursor();
    }

    // 3. Lenis Smooth Scroll
    if (typeof Lenis !== 'undefined') {
        const lenis = new Lenis({
            duration: 4.5,
            easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
            direction: 'vertical',
            gestureDirection: 'vertical',
            smooth: true,
            mouseMultiplier: 0.5,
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
                document.body.style.overflow = 'hidden';
                // Ensure nav is visible/contrast against menu (white text)
                nav.classList.remove('bg-white', 'text-black');
                nav.classList.add('mix-blend-difference', 'text-white');

            } else {
                menuOverlay.classList.remove('active');
                document.body.style.overflow = '';
                // Trigger scroll check to reset nav state
                window.dispatchEvent(new Event('scroll'));
            }
        });

        if (menuOverlay) {
            const menuLinks = menuOverlay.querySelectorAll('a');
            menuLinks.forEach(link => {
                link.addEventListener('click', () => {
                    isMenuOpen = false;
                    menuOverlay.classList.remove('active');
                    document.body.style.overflow = '';
                    window.dispatchEvent(new Event('scroll'));
                });
            });
        }

        // Scroll Logic with Intersection Observer for 1st Section
        const hero = document.querySelector('header.h-screen') || document.querySelector('.hero-section');
        // Find the first REAL section after the header/hero wrapper
        // The hero is usually the <header> tag with h-screen.
        const firstSection = hero ? hero.nextElementSibling : document.querySelector('section');

        if (hero && firstSection) {
            // Options for intersection observer
            const observerOptions = {
                root: null,
                rootMargin: "0px",
                threshold: 0.1 // Trigger when 10% of the target is visible
            };

            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (isMenuOpen) return;

                    // If the first section is intersecting (entering view)
                    if (entry.isIntersecting) {
                        // We are in the content area -> Header White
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
                        // Check if we are above the section (in hero)
                        const bounding = firstSection.getBoundingClientRect();
                        if (bounding.top > 0) {
                             // We are above the first section -> Transparent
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
                    }
                });
            }, observerOptions);

            observer.observe(firstSection);
        } else {
            // Fallback for pages without hero
            nav.classList.add('bg-white', 'text-black', 'py-4');
            nav.classList.remove('mix-blend-difference', 'text-white', 'p-6', 'md:p-8');
            nav.classList.add('p-4', 'md:p-6');
            menuLines.forEach(l => {
                l.classList.remove('bg-white');
                l.classList.add('bg-black');
            });
        }
    }
});
