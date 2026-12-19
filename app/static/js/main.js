document.addEventListener("DOMContentLoaded", function () {

    /* =====================================================
       1. SCROLL REVEAL (Blueprint Elements)
    ====================================================== */
    const revealTargets = document.querySelectorAll(
        ".hero-copy, .vehicle-figure, .services-heading, .service-column, .about-copy, .about-visual, .contact-card"
    );

    revealTargets.forEach(function (el) {
        el.classList.add("reveal");
    });

    if ("IntersectionObserver" in window) {
        const observer = new IntersectionObserver(
            function (entries, obs) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        entry.target.classList.add("is-visible");
                        obs.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.12 }
        );

        revealTargets.forEach(function (el) {
            observer.observe(el);
        });
    } else {
        revealTargets.forEach(function (el) {
            el.classList.add("is-visible");
        });
    }

    /* =====================================================
       2. FLOATING BACK-TO-TOP VISIBILITY
    ====================================================== */
    const backToTop = document.querySelector(".back-to-top");

    function toggleBackToTop() {
        if (!backToTop) return;
        if (window.scrollY > 180) {
            backToTop.classList.add("is-visible");
        } else {
            backToTop.classList.remove("is-visible");
        }
    }

    window.addEventListener("scroll", toggleBackToTop, { passive: true });
    toggleBackToTop();

    /* =====================================================
       3. CONTACT FORM SUBMISSION (Preserved)
    ====================================================== */
    const form = document.getElementById("enquiryForm");
    if (!form) return;

    form.addEventListener("submit", async function (e) {
        e.preventDefault();
        const feedback = document.getElementById("formFeedback");
        feedback.innerHTML = "";

        const payload = {
            name: document.getElementById("name").value.trim(),
            email: document.getElementById("email").value.trim(),
            phone: document.getElementById("phone").value.trim() || null,
            service_interest: document.getElementById("service_interest").value || null,
            message: document.getElementById("message").value.trim(),
        };

        try {
            const res = await fetch("/api/enquiries", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload),
            });
            if (res.ok) {
                feedback.innerHTML =
                    '<div class="alert alert-success">Thank you! Your enquiry has been submitted.</div>';
                form.reset();
            } else {
                const err = await res.json();
                feedback.innerHTML =
                    '<div class="alert alert-danger">Please check your form: ' +
                    JSON.stringify(err.detail) +
                    "</div>";
            }
        } catch (error) {
            feedback.innerHTML =
                '<div class="alert alert-danger">Could not reach the server. Try again.</div>';
        }
    });

});
