document.addEventListener("DOMContentLoaded", function () {
    // 1. Dynamic Form Fields in Media Detail (The Kanban Mantığı)
    const statusSelect = document.getElementById("statusSelect");
    if (statusSelect) {
        const progressDiv = document.getElementById("progressTrackingDiv");
        const ratingReviewDiv = document.getElementById("ratingReviewDiv");
        const abandonReasonDiv = document.getElementById("abandonReasonDiv");

        function updateFormFields() {
            const val = statusSelect.value;
            
            // Default all hidden
            if (progressDiv) progressDiv.classList.add("d-none");
            if (ratingReviewDiv) ratingReviewDiv.classList.add("d-none");
            if (abandonReasonDiv) abandonReasonDiv.classList.add("d-none");

            if (val === "watching_reading") {
                if (progressDiv) progressDiv.classList.remove("d-none");
            } else if (val === "completed") {
                if (ratingReviewDiv) ratingReviewDiv.classList.remove("d-none");
            } else if (val === "abandoned") {
                if (abandonReasonDiv) abandonReasonDiv.classList.remove("d-none");
            }
        }

        // Run on load and on change
        updateFormFields();
        statusSelect.addEventListener("change", updateFormFields);
    }

    // 2. Spoiler Revealing Click Handler
    const spoilers = document.querySelectorAll(".spoiler-curtain");
    spoilers.forEach(function (spoiler) {
        spoiler.addEventListener("click", function () {
            const blurredText = spoiler.querySelector(".spoiler-text-blurred");
            const overlay = spoiler.querySelector(".spoiler-overlay-msg");
            
            if (blurredText && overlay) {
                // Instantly remove blur and message
                blurredText.style.filter = "none";
                blurredText.style.opacity = "1";
                blurredText.style.userSelect = "auto";
                blurredText.style.pointerEvents = "auto";
                
                overlay.style.display = "none";
                spoiler.style.border = "1px solid rgba(255, 255, 255, 0.08)";
                spoiler.style.background = "var(--bg-card)";
                spoiler.style.cursor = "default";
            }
        });
    });

    // 3. AI Recommendation System via AJAX
    const aiForm = document.getElementById("aiRecommendForm");
    const aiMoodInput = document.getElementById("aiMoodInput");
    const aiResponseArea = document.getElementById("aiResponseArea");
    const aiSubmitBtn = document.getElementById("aiSubmitBtn");

    if (aiForm && aiMoodInput && aiResponseArea) {
        aiForm.addEventListener("submit", function (e) {
            e.preventDefault();
            const mood = aiMoodInput.value.trim();
            if (!mood) return;

            // Clear previous response and show beautiful loader
            aiResponseArea.innerHTML = `
                <div class="ai-bubble-user">
                    ${escapeHtml(mood)}
                </div>
                <div class="ai-bubble-bot d-flex align-items-center">
                    <span class="ai-loader me-2"></span>
                    <span>Modunu analiz ediyorum ve kütüphaneden en uygun eserleri seçiyorum...</span>
                </div>
            `;
            aiMoodInput.value = "";
            aiSubmitBtn.disabled = true;

            // Send to Flask route
            fetch("/ai/recommend", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ mood: mood })
            })
            .then(response => {
                if (!response.ok) {
                    throw new Error("Öneri servisinde bir hata oluştu.");
                }
                return response.json();
            })
            .then(data => {
                aiSubmitBtn.disabled = false;
                if (data.error) {
                    aiResponseArea.innerHTML += `
                        <div class="ai-bubble-bot text-danger">
                            ⚠️ Hata: ${escapeHtml(data.error)}
                        </div>
                    `;
                    return;
                }

                const recs = data.recommendations;
                if (!recs || recs.length === 0) {
                    aiResponseArea.innerHTML += `
                        <div class="ai-bubble-bot">
                            Kütüphanede bu moda uygun içerik bulamadım. Belki de yeni içerikler eklemelisin! 🍿
                        </div>
                    `;
                    return;
                }

                // Render Recommendations as beautiful premium cards
                let botResponseHTML = `
                    <div class="ai-bubble-bot">
                        <p class="mb-3">✨ İşte tam senin moduna göre seçtiğim 3 harika öneri:</p>
                        <div class="row g-3">
                `;

                recs.forEach(item => {
                    const itemTypeBadge = item.type === "book" ? "Kitap 📚" : (item.type === "movie" ? "Film 🎬" : "Dizi 📺");
                    const detailUrl = `/media/${item.id}`;
                    
                    botResponseHTML += `
                        <div class="col-12">
                            <div class="card glass-panel text-white h-100 overflow-hidden" style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.08);">
                                <div class="row g-0">
                                    <div class="col-4">
                                        <img src="${item.cover_image}" class="img-fluid h-100 w-100 object-fit-cover" style="min-height: 120px; object-fit: cover;" alt="${escapeHtml(item.title)}">
                                    </div>
                                    <div class="col-8">
                                        <div class="card-body p-3">
                                            <div class="d-flex justify-content-between align-items-start mb-1">
                                                <h6 class="card-title mb-0 font-weight-bold" style="font-family: 'Outfit'; font-size: 0.95rem;">${escapeHtml(item.title)}</h6>
                                                <span class="badge bg-secondary style-badge font-size-xs" style="font-size: 0.65rem; background: rgba(157, 78, 221, 0.2) !important; color: #dfb2ff !important; border: 1px solid rgba(157, 78, 221, 0.3);">${itemTypeBadge}</span>
                                            </div>
                                            <p class="card-text text-secondary mb-2" style="font-size: 0.75rem;">${escapeHtml(item.creator)} (${item.release_year})</p>
                                            <div class="p-2 rounded mb-2" style="background: rgba(0, 245, 212, 0.05); border: 1px solid rgba(0, 245, 212, 0.1);">
                                                <p class="card-text text-light" style="font-size: 0.8rem; font-style: italic;">💡 ${escapeHtml(item.reason)}</p>
                                            </div>
                                            <a href="${detailUrl}" class="btn btn-sm btn-premium py-1 px-3 w-100 text-center" style="font-size: 0.75rem;">Takip Listene Ekle & Detaylar</a>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    `;
                });

                botResponseHTML += `
                        </div>
                    </div>
                `;

                // Append and scroll response area
                aiResponseArea.innerHTML += botResponseHTML;
                aiResponseArea.scrollTop = aiResponseArea.scrollHeight;
            })
            .catch(error => {
                aiSubmitBtn.disabled = false;
                aiResponseArea.innerHTML += `
                    <div class="ai-bubble-bot text-danger">
                        ⚠️ Bağlantı hatası: ${escapeHtml(error.message)}
                    </div>
                `;
            });
        });
    }

    // Utility escape function for safety
    function escapeHtml(str) {
        return str
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#039;");
    }
});
