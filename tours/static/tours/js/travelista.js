/* TRAVELISTA Interactive Experience */
(function () {
    'use strict';

    // Navbar scroll state
    const navbar = document.querySelector('.navbar');
    if (navbar && !navbar.classList.contains('navbar-solid')) {
        const updateNav = () => {
            navbar.classList.toggle('scrolled', window.scrollY > 48);
        };
        updateNav();
        window.addEventListener('scroll', updateNav, { passive: true });
    }

    // Mobile drawer
    const drawer = document.getElementById('mobileDrawer');
    const toggleBtn = document.getElementById('navToggle');
    const closeBtn = document.getElementById('drawerClose');
    const closeDrawer = () => drawer && drawer.classList.remove('open');

    if (toggleBtn && drawer) {
        toggleBtn.addEventListener('click', () => drawer.classList.add('open'));
    }
    if (closeBtn) closeBtn.addEventListener('click', closeDrawer);
    if (drawer) {
        drawer.addEventListener('click', (e) => {
            if (e.target === drawer) closeDrawer();
        });
        drawer.querySelectorAll('a').forEach((link) => {
            link.addEventListener('click', closeDrawer);
        });
    }

    // Flash message auto-dismiss & manual close
    document.querySelectorAll('.flash-msg').forEach((el) => {
        const btn = el.querySelector('.flash-close');
        if (btn) btn.addEventListener('click', () => el.remove());
        setTimeout(() => {
            if (el.parentNode) {
                el.style.opacity = '0';
                el.style.transform = 'translateX(20px)';
                el.style.transition = 'all 0.35s ease';
                setTimeout(() => el.remove(), 350);
            }
        }, 6500);
    });

    // Smooth scroll reveal
    const revealEls = document.querySelectorAll('[data-reveal]');
    if ('IntersectionObserver' in window && revealEls.length) {
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        const delay = entry.target.getAttribute('data-delay') || '0';
                        entry.target.style.transitionDelay = delay + 'ms';
                        entry.target.classList.add('revealed');
                        observer.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
        );
        revealEls.forEach((el) => observer.observe(el));
    } else {
        revealEls.forEach((el) => el.classList.add('revealed'));
    }

    // FAQ accordion
    document.querySelectorAll('.faq-item .faq-trigger').forEach((btn) => {
        btn.addEventListener('click', () => {
            const item = btn.closest('.faq-item');
            const isOpen = item.classList.contains('open');
            document.querySelectorAll('.faq-item.open').forEach((other) => {
                other.classList.remove('open');
                other.querySelector('.faq-trigger')?.setAttribute('aria-expanded', 'false');
            });
            if (!isOpen) {
                item.classList.add('open');
                btn.setAttribute('aria-expanded', 'true');
            }
        });
    });

    // Copy promo code
    document.querySelectorAll('.promo-copy-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
            const code = btn.getAttribute('data-code');
            if (!code) return;
            const done = () => {
                const orig = btn.textContent;
                btn.textContent = 'Copied!';
                setTimeout(() => (btn.textContent = orig), 2200);
            };
            if (navigator.clipboard && navigator.clipboard.writeText) {
                navigator.clipboard.writeText(code).then(done).catch(done);
            } else {
                const ta = document.createElement('textarea');
                ta.value = code;
                document.body.appendChild(ta);
                ta.select();
                document.execCommand('copy');
                document.body.removeChild(ta);
                done();
            }
        });
    });

    // Gallery category filter
    const filterPills = document.querySelectorAll('.filter-pill[data-filter]');
    const galleryItems = document.querySelectorAll('.gallery-item[data-category]');
    if (filterPills.length && galleryItems.length) {
        filterPills.forEach((pill) => {
            pill.addEventListener('click', () => {
                filterPills.forEach((p) => p.classList.remove('active'));
                pill.classList.add('active');
                const cat = pill.getAttribute('data-filter');
                galleryItems.forEach((item) => {
                    const show = cat === 'all' || item.getAttribute('data-category') === cat;
                    item.classList.toggle('hidden', !show);
                });
            });
        });
    }

    // Lightbox modal (gallery & package thumbnails)
    const lightbox = document.getElementById('lightbox');
    const lbImg = document.getElementById('lightboxImg');
    const lbTitle = document.getElementById('lightboxTitle');
    const lbCaption = document.getElementById('lightboxCaption');
    const lbClose = document.getElementById('lightboxClose');

    window.openLightbox = function (src, title, caption) {
        if (!lightbox || !lbImg) return;
        lbImg.src = src;
        if (lbTitle) lbTitle.textContent = title || '';
        if (lbCaption) lbCaption.textContent = caption || '';
        lightbox.classList.add('open');
        document.body.style.overflow = 'hidden';
    };

    const closeLightbox = () => {
        if (!lightbox) return;
        lightbox.classList.remove('open');
        document.body.style.overflow = '';
    };

    galleryItems.forEach((item) => {
        item.addEventListener('click', () => {
            const img = item.querySelector('img');
            window.openLightbox(
                img.src,
                item.getAttribute('data-title'),
                item.getAttribute('data-caption')
            );
        });
    });

    if (lbClose) lbClose.addEventListener('click', closeLightbox);
    if (lightbox) {
        lightbox.addEventListener('click', (e) => {
            if (e.target === lightbox) closeLightbox();
        });
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                closeLightbox();
                closeDrawer();
            }
        });
    }

    // Live booking price calculator & promo verification on package detail page
    const bookingForm = document.getElementById('bookingForm');
    if (bookingForm) {
        const unitPrice = parseFloat(bookingForm.getAttribute('data-unit-price') || '0');
        const packageSlug = bookingForm.getAttribute('data-package-slug') || '';
        const travelersInput = document.getElementById('travelersCount');
        const promoInput = document.getElementById('promoCodeInput');
        const applyBtn = document.getElementById('applyPromoBtn');
        const feedback = document.getElementById('promoFeedback');

        const elGuests = document.getElementById('summaryGuests');
        const elSubtotal = document.getElementById('summarySubtotal');
        const elPromoRow = document.getElementById('summaryPromoRow');
        const elPromoAmt = document.getElementById('summaryPromoAmt');
        const elTotal = document.getElementById('summaryTotal');

        let promoPercent = 0;

        const fmt = (n) => '$' + n.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });

        const recalc = () => {
            const count = Math.max(1, parseInt(travelersInput?.value || '1', 10) || 1);
            const subtotal = unitPrice * count;
            const discount = subtotal * (promoPercent / 100);
            const total = subtotal - discount;

            if (elGuests) elGuests.textContent = count;
            if (elSubtotal) elSubtotal.textContent = fmt(subtotal);
            if (elPromoRow && elPromoAmt) {
                elPromoRow.style.display = discount > 0 ? 'flex' : 'none';
                elPromoAmt.textContent = '-' + fmt(discount);
            }
            if (elTotal) elTotal.textContent = fmt(total);
        };

        const checkPromo = () => {
            const code = (promoInput?.value || '').trim().toUpperCase();
            if (!code) {
                promoPercent = 0;
                if (feedback) { feedback.textContent = ''; feedback.className = 'promo-feedback'; }
                recalc();
                return;
            }
            fetch(`/api/validate-promo/?code=${encodeURIComponent(code)}&package=${encodeURIComponent(packageSlug)}`)
                .then((r) => r.json())
                .then((data) => {
                    if (data.valid) {
                        promoPercent = data.discount_percent;
                        if (feedback) {
                            feedback.textContent = data.message;
                            feedback.className = 'promo-feedback ok';
                        }
                    } else {
                        promoPercent = 0;
                        if (feedback) {
                            feedback.textContent = data.message;
                            feedback.className = 'promo-feedback err';
                        }
                    }
                    recalc();
                })
                .catch(() => {
                    if (feedback) {
                        feedback.textContent = 'Could not verify code right now.';
                        feedback.className = 'promo-feedback err';
                    }
                });
        };

        if (travelersInput) travelersInput.addEventListener('input', recalc);
        if (applyBtn) applyBtn.addEventListener('click', checkPromo);
        recalc();
        if (promoInput && promoInput.value.trim()) checkPromo();
    }
})();
