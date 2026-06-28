// Mobile menu toggle
const mobileMenuBtn = document.querySelector('.mobile-menu-btn');
const navLinks = document.querySelector('.nav-links');

if (mobileMenuBtn) {
    mobileMenuBtn.addEventListener('click', () => {
        navLinks.classList.toggle('active');
        mobileMenuBtn.classList.toggle('active');
    });
}

// Close mobile menu when clicking on a link
document.querySelectorAll('.nav-links a').forEach(link => {
    link.addEventListener('click', () => {
        navLinks.classList.remove('active');
        mobileMenuBtn.classList.remove('active');
    });
});

// Navbar scroll effect
window.addEventListener('scroll', () => {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});

// FAQ accordion
document.querySelectorAll('.faq-question').forEach(question => {
    question.addEventListener('click', () => {
        const faqItem = question.parentElement;
        const isActive = faqItem.classList.contains('active');

        // Close all other FAQ items
        document.querySelectorAll('.faq-item').forEach(item => {
            item.classList.remove('active');
        });

        // Toggle current item
        if (!isActive) {
            faqItem.classList.add('active');
        }
    });
});

// Form submission
const contactForm = document.querySelector('.contact-form');
if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
        e.preventDefault();

        // Get form data
        const formData = new FormData(contactForm);
        const data = Object.fromEntries(formData);

        // Simple validation
        let isValid = true;
        contactForm.querySelectorAll('input[required], textarea[required]').forEach(field => {
            if (!field.value.trim()) {
                isValid = false;
                field.style.borderColor = '#e74c3c';
            } else {
                field.style.borderColor = '';
            }
        });

        if (isValid) {
            // Show success message
            alert('Thank you for your message! We will get back to you soon.');
            contactForm.reset();
        }
    });
}

// ===== Split Reveal Scroll Animations =====
const revealObserverOptions = {
    threshold: 0.15,
    rootMargin: '0px 0px -50px 0px'
};

const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('revealed');
            // Optional: unobserve after reveal for performance
            // revealObserver.unobserve(entry.target);
        }
    });
}, revealObserverOptions);

// Initialize animations on page load
document.addEventListener('DOMContentLoaded', () => {
    // Service block split reveal - image from left, text from right
    document.querySelectorAll('.service-block-image').forEach(el => {
        el.classList.add('reveal-left');
        revealObserver.observe(el);
    });

    document.querySelectorAll('.service-block-text').forEach(el => {
        el.classList.add('reveal-right');
        revealObserver.observe(el);
    });

    // About page - image from left, text from right
    document.querySelectorAll('.about-bio-image').forEach(el => {
        el.classList.add('reveal-left');
        revealObserver.observe(el);
    });

    document.querySelectorAll('.about-bio-text').forEach(el => {
        el.classList.add('reveal-right');
        revealObserver.observe(el);
    });

    // Hero content - fade in and up
    document.querySelectorAll('.hero-content').forEach(el => {
        el.classList.add('reveal-up');
        el.classList.add('revealed'); // Reveal immediately on page load
    });

    // Welcome section
    document.querySelectorAll('.welcome-section h2, .welcome-quote').forEach(el => {
        el.classList.add('reveal-up');
        revealObserver.observe(el);
    });

    document.querySelectorAll('.welcome-text').forEach(el => {
        el.classList.add('reveal-fade');
        revealObserver.observe(el);
    });

    // Origin section (Chinese)
    document.querySelectorAll('.origin-box').forEach(el => {
        el.classList.add('reveal-up');
        revealObserver.observe(el);
    });

    // Mission section
    document.querySelectorAll('.mission-box').forEach(el => {
        el.classList.add('reveal-right');
        revealObserver.observe(el);
    });

    // Service cards - staggered reveal
    document.querySelectorAll('.service-card, .service-card-home').forEach((el, index) => {
        el.classList.add('reveal-up');
        el.style.transitionDelay = `${index * 0.15}s`;
        revealObserver.observe(el);
    });

    // FAQ items - staggered
    document.querySelectorAll('.faq-item').forEach((el, index) => {
        el.classList.add('reveal-up');
        el.style.transitionDelay = `${index * 0.05}s`;
        revealObserver.observe(el);
    });

    // CTA sections
    document.querySelectorAll('.cta-content').forEach(el => {
        el.classList.add('reveal-up');
        revealObserver.observe(el);
    });

    // OT Approach section
    document.querySelectorAll('.approach-title, .approach-content').forEach(el => {
        el.classList.add('reveal-up');
        revealObserver.observe(el);
    });

    // Episode items - staggered
    document.querySelectorAll('.episode-item').forEach((el, index) => {
        el.classList.add('reveal-up');
        el.style.transitionDelay = `${index * 0.08}s`;
        revealObserver.observe(el);
    });

    // Contact page elements
    document.querySelectorAll('.contact-info').forEach(el => {
        el.classList.add('reveal-left');
        revealObserver.observe(el);
    });

    document.querySelectorAll('.contact-form').forEach(el => {
        el.classList.add('reveal-right');
        revealObserver.observe(el);
    });

    // Page titles
    document.querySelectorAll('.about-title, .section-header').forEach(el => {
        el.classList.add('reveal-up');
        revealObserver.observe(el);
    });
});

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        const href = this.getAttribute('href');
        if (href !== '#') {
            e.preventDefault();
            const target = document.querySelector(href);
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        }
    });
});
