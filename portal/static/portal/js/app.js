document.addEventListener("DOMContentLoaded", () => {
    const sidebar = document.querySelector("[data-sidebar]");
    const sidebarOverlay = document.querySelector("[data-sidebar-overlay]");
    const sidebarToggle = document.querySelector("[data-sidebar-toggle]");
    const sidebarClose = document.querySelector("[data-sidebar-close]");

    function setSidebar(open) {
        if (!sidebar || !sidebarOverlay) return;
        sidebar.classList.toggle("is-open", open);
        sidebarOverlay.classList.toggle("is-visible", open);
        document.body.classList.toggle("sidebar-open", open);
    }

    sidebarToggle?.addEventListener("click", () => {
        setSidebar(!sidebar.classList.contains("is-open"));
    });
    sidebarClose?.addEventListener("click", () => setSidebar(false));
    sidebarOverlay?.addEventListener("click", () => setSidebar(false));

    const publicMenuButton = document.querySelector("[data-public-menu]");
    const publicNavigation = document.querySelector(".public-nav");
    publicMenuButton?.addEventListener("click", () => {
        const isOpen = publicNavigation.classList.toggle("is-open");
        publicMenuButton.setAttribute("aria-expanded", String(isOpen));
    });

    const profileToggle = document.querySelector("[data-profile-toggle]");
    const profileMenu = document.querySelector("[data-profile-menu]");
    profileToggle?.addEventListener("click", () => {
        const isOpen = profileMenu.classList.toggle("is-open");
        profileToggle.setAttribute("aria-expanded", String(isOpen));
    });
    document.addEventListener("click", (event) => {
        if (profileMenu && profileToggle &&
            !profileMenu.contains(event.target) &&
            !profileToggle.contains(event.target)) {
            profileMenu.classList.remove("is-open");
            profileToggle.setAttribute("aria-expanded", "false");
        }
    });

    function openModal(modal) {
        modal?.classList.add("is-open");
        modal?.setAttribute("aria-hidden", "false");
        document.body.style.overflow = "hidden";
        modal?.querySelector("input, textarea, select, button")?.focus();
    }

    function closeModal(modal) {
        modal?.classList.remove("is-open");
        modal?.setAttribute("aria-hidden", "true");
        document.body.style.overflow = "";
    }

    document.querySelectorAll("[data-modal-open]").forEach((button) => {
        button.addEventListener("click", () => {
            const modal = document.querySelector(`[data-modal="${button.dataset.modalOpen}"]`);
            openModal(modal);
        });
    });

    document.querySelectorAll("[data-modal-close]").forEach((button) => {
        button.addEventListener("click", () => closeModal(button.closest(".modal-backdrop")));
    });

    document.querySelectorAll(".modal-backdrop").forEach((modal) => {
        modal.addEventListener("click", (event) => {
            if (event.target === modal) closeModal(modal);
        });
    });

    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") {
            document.querySelectorAll(".modal-backdrop.is-open").forEach(closeModal);
            setSidebar(false);
            profileMenu?.classList.remove("is-open");
        }
    });

    // Table search and status filters work entirely in the browser.
    const tableSearch = document.querySelector("[data-table-search]");
    const tableRows = Array.from(document.querySelectorAll("[data-row]"));
    const filterButtons = Array.from(document.querySelectorAll("[data-table-filter]"));
    let activeFilter = "all";

    function filterTable() {
        const query = (tableSearch?.value || "").trim().toLowerCase();
        let visibleCount = 0;

        tableRows.forEach((row) => {
            const textMatches = row.textContent.toLowerCase().includes(query);
            const status = (row.dataset.status || "").toLowerCase();
            const filterMatches = activeFilter === "all" ||
                status === activeFilter ||
                status.includes(activeFilter);
            const visible = textMatches && filterMatches;
            row.hidden = !visible;
            if (visible) visibleCount += 1;
        });

        const count = document.querySelector("[data-visible-count]");
        if (count) count.textContent = visibleCount;
    }

    tableSearch?.addEventListener("input", filterTable);
    filterButtons.forEach((button) => {
        button.addEventListener("click", () => {
            filterButtons.forEach((item) => item.classList.remove("is-selected"));
            button.classList.add("is-selected");
            activeFilter = button.dataset.tableFilter || "all";
            filterTable();
        });
    });

    // Small demo feedback for actions that need a real model/view connection.
    document.querySelectorAll("[data-demo-toast]").forEach((button) => {
        button.addEventListener("click", () => {
            showToast("This is a UI preview. Connect this action to your Django view to manage live records.");
        });
    });

    function showToast(message) {
        let stack = document.querySelector(".toast-stack");
        if (!stack) {
            stack = document.createElement("div");
            stack.className = "toast-stack";
            stack.setAttribute("aria-live", "polite");
            document.body.appendChild(stack);
        }

        const toast = document.createElement("div");
        toast.className = "toast toast-info";
        const dot = document.createElement("span");
        dot.className = "toast-dot";
        const text = document.createElement("span");
        text.textContent = message;
        const close = document.createElement("button");
        close.className = "toast-close";
        close.type = "button";
        close.setAttribute("aria-label", "Dismiss notification");
        close.textContent = "×";
        close.addEventListener("click", () => toast.remove());

        toast.append(dot, text, close);
        stack.appendChild(toast);
        window.setTimeout(() => toast.remove(), 5200);
    }

    document.querySelectorAll("[data-toast-close]").forEach((button) => {
        button.addEventListener("click", () => button.closest("[data-toast]")?.remove());
    });
    document.querySelectorAll("[data-toast]").forEach((toast) => {
        window.setTimeout(() => toast.remove(), 6000);
    });

    // Respect reduced-motion preferences while revealing sections on scroll.
    const revealItems = document.querySelectorAll(".reveal");
    if ("IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
        const revealObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.12 });

        revealItems.forEach((item) => revealObserver.observe(item));
    } else {
        revealItems.forEach((item) => item.classList.add("is-visible"));
    }

    const currentDate = document.querySelector("[data-current-date]");
    if (currentDate) {
        currentDate.textContent = new Intl.DateTimeFormat("en-IN", {
            weekday: "long",
            day: "2-digit",
            month: "long",
            year: "numeric"
        }).format(new Date());
    }

    // Simple icon lettering keeps this template pack dependency-free.
    const iconSymbols = {
        grid: "▦", user: "◉", bed: "⌂", calendar: "▣",
        message: "✉", check: "✓", wallet: "₹", bell: "♢",
        users: "♧", key: "⌑", clock: "◷", inbox: "▤",
        utensils: "♨", shield: "⬡", "user-check": "✓"
    };
    document.querySelectorAll("[data-icon]").forEach((element) => {
        element.textContent = iconSymbols[element.dataset.icon] || "•";
    });
});
