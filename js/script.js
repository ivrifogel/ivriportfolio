document.addEventListener('DOMContentLoaded', () => {
    // Menu Toggle
    const menuTrigger = document.querySelector('.menu-trigger');
    const menuOverlay = document.querySelector('.menu-overlay');
    const menuClose = document.querySelector('.menu-close');
    const menuLinks = document.querySelectorAll('.menu-link');
    const header = document.querySelector('header');

    function toggleMenu() {
        menuOverlay.classList.toggle('active');

        // Toggle body scroll
        if (menuOverlay.classList.contains('active')) {
            document.body.style.overflow = 'hidden';
            menuTrigger.textContent = 'Close';
            menuTrigger.style.color = '#ffffff'; // White text on dark overlay
        } else {
            document.body.style.overflow = '';
            menuTrigger.textContent = 'Menu';
            menuTrigger.style.color = ''; // Revert to default
        }
    }

    // Move menu trigger click listener to be more robust
    if (menuTrigger) {
        menuTrigger.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            toggleMenu();
        });
    }

    // Close on overlay click (if strictly outside content) could be problematic if not careful
    // But we are failing because "menu-overlay intercepts pointer events".
    // This implies that even though z-index is higher on trigger, Playwright thinks overlay covers it?
    // Or maybe the trigger is inside the overlay? No, it's in Header.

    // Let's inspect the DOM structure via script if needed, but the structure is:
    // Header > Container > Trigger (Fixed Z=2000)
    // Overlay (Fixed Z=1500)

    // Maybe the 'header' container itself has lower Z?
    // Header z-index is 100.
    // If the trigger is inside the header, but header is z-index 100...
    // Stacking context might be the issue.
    // Fixed elements create new stacking contexts.

    if (menuClose) {
        menuClose.addEventListener('click', toggleMenu);
    }

    menuLinks.forEach(link => {
        link.addEventListener('click', () => {
            if (menuOverlay.classList.contains('active')) {
                toggleMenu();
            }
        });
    });

    // Scroll Effects
    const observerOptions = {
        threshold: 0.1
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
            }
        });
    }, observerOptions);

    document.querySelectorAll('.reveal').forEach(el => {
        observer.observe(el);
    });

    // Header Scroll State
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    });

    // Accordion Logic
    const accordions = document.querySelectorAll('.accordion-item');
    accordions.forEach(item => {
        const header = item.querySelector('.accordion-header');
        header.addEventListener('click', () => {
            item.classList.toggle('active');
            const content = item.querySelector('.accordion-content');
            if (item.classList.contains('active')) {
                content.style.maxHeight = content.scrollHeight + 'px';
            } else {
                content.style.maxHeight = 0;
            }
        });
    });
});
