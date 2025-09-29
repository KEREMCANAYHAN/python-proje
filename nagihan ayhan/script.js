// Modal aç/kapat
const modal = document.getElementById("hakkimdaModal");
const btn = document.getElementById("hakkimdaBtn");
const span = document.getElementsByClassName("close")[0];

btn.onclick = function() { modal.style.display = "block"; }
span.onclick = function() { modal.style.display = "none"; }
window.onclick = function(event) { if(event.target==modal){ modal.style.display="none"; } }

// Form submit simülasyonu
const form = document.getElementById("contactForm");
form.addEventListener("submit", function(e){
    e.preventDefault();
    alert("Mesajınız gönderildi! (Bu sadece simülasyon)");
    form.reset();
});
document.getElementById("HakkımdaBtn").addEventListener("click", function() {
    document.getElementById("Hakkımda-section").scrollIntoView({ behavior: "smooth" });
});
