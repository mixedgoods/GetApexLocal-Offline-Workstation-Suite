import os, re

BASE = r"C:\Users\Shawn\Desktop\profiles\newnew\home\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite"

COMMON_LIGHTBOX_CSS = """
/* ==========================================================================
   ENHANCED DESKTOP UI WINDOW FRAME & FULL-SCREEN LIGHTBOX MODAL
   ========================================================================== */
.ui-zoom-container {
    position: relative;
    cursor: zoom-in;
    overflow: hidden;
    display: block;
    border-radius: 8px;
    background: #020617;
}
.ui-zoom-container img {
    display: block;
    width: 100%;
    transition: transform 0.3s ease, filter 0.3s ease;
}
.ui-zoom-container:hover img {
    transform: scale(1.02);
    filter: brightness(1.05);
}
.ui-zoom-badge {
    position: absolute;
    bottom: 12px;
    right: 12px;
    background: rgba(15, 23, 42, 0.88);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.4);
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.5);
    padding: 6px 12px;
    border-radius: 9999px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    pointer-events: none;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    opacity: 0.9;
    transition: opacity 0.2s ease, transform 0.2s ease;
    z-index: 5;
}
.ui-zoom-container:hover .ui-zoom-badge {
    opacity: 1;
    transform: translateY(-2px);
    color: #fff;
    border-color: #38bdf8;
    box-shadow: 0 0 16px rgba(56, 189, 248, 0.5);
}

/* Card 16:10 Container & Metric Corner Badge */
.card-ui-wrapper {
    position: relative;
    width: 100%;
    aspect-ratio: 16 / 10;
    border-radius: 8px;
    overflow: hidden;
    border: 1px solid rgba(255, 255, 255, 0.12);
    background: #020617;
    margin-bottom: 14px;
    box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.05);
}
.card-ui-wrapper img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: top center;
}
.card-metric-badge {
    position: absolute;
    top: 10px;
    left: 10px;
    background: rgba(2, 6, 23, 0.88);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    color: #34d399;
    border: 1px solid rgba(52, 211, 153, 0.35);
    padding: 4px 10px;
    border-radius: 9999px;
    font-size: 0.72rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    z-index: 4;
    pointer-events: none;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.6);
}

/* Windows 11 Desktop Window Frame */
.win11-window {
    background: rgba(15, 23, 42, 0.85);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: 12px;
    box-shadow: 0 24px 60px -12px rgba(0, 0, 0, 0.75), 0 0 35px rgba(56, 189, 248, 0.12);
    overflow: hidden;
    position: relative;
}
.win11-titlebar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 10px 14px;
    background: rgba(30, 41, 59, 0.75);
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    font-size: 0.82rem;
    color: #94a3b8;
    user-select: none;
}
.win11-left {
    display: flex;
    align-items: center;
    gap: 8px;
    font-weight: 700;
    color: #e2e8f0;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}
.win11-badge {
    background: rgba(56, 189, 248, 0.15);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.3);
    font-size: 0.68rem;
    padding: 2px 7px;
    border-radius: 4px;
    font-weight: 800;
    text-transform: uppercase;
}
.win11-controls {
    display: flex;
    align-items: center;
    gap: 12px;
    color: #64748b;
    margin-left: 8px;
    flex-shrink: 0;
}
.win11-controls svg {
    display: block;
}

/* Lightbox Modal */
.ui-lightbox-modal {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background: rgba(2, 6, 23, 0.94);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    z-index: 999999;
    display: none;
    align-items: center;
    justify-content: center;
    padding: 20px;
    box-sizing: border-box;
    opacity: 0;
    transition: opacity 0.25s ease;
}
.ui-lightbox-modal.active {
    display: flex;
    opacity: 1;
}
.ui-lightbox-card {
    background: #0f172a;
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 14px;
    box-shadow: 0 30px 80px rgba(0, 0, 0, 0.9), 0 0 40px rgba(56, 189, 248, 0.15);
    max-width: 94vw;
    max-height: 94vh;
    display: flex;
    flex-direction: column;
    overflow: hidden;
    animation: lbZoomIn 0.25s cubic-bezier(0.16, 1, 0.3, 1);
}
@keyframes lbZoomIn {
    from { transform: scale(0.96); opacity: 0.6; }
    to { transform: scale(1); opacity: 1; }
}
.ui-lightbox-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 12px 18px;
    background: rgba(30, 41, 59, 0.9);
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    gap: 12px;
}
.ui-lightbox-header h4 {
    margin: 0;
    font-size: 1rem;
    color: #f8fafc;
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
}
.ui-lightbox-header .lb-badge {
    background: rgba(56, 189, 248, 0.15);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.3);
    font-size: 0.72rem;
    padding: 2px 8px;
    border-radius: 4px;
    font-weight: 700;
}
.ui-lightbox-close {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.15);
    color: #cbd5e1;
    width: 34px;
    height: 34px;
    border-radius: 8px;
    font-size: 1.1rem;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: all 0.15s ease;
    flex-shrink: 0;
}
.ui-lightbox-close:hover {
    background: #ef4444;
    border-color: #ef4444;
    color: #fff;
}
.ui-lightbox-body {
    display: flex;
    align-items: center;
    justify-content: center;
    background: #020617;
    overflow: auto;
    padding: 10px;
}
.ui-lightbox-body img {
    max-width: 92vw;
    max-height: 72vh;
    object-fit: contain;
    border-radius: 6px;
    display: block;
}
.ui-lightbox-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 12px 18px;
    background: #0b1120;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    flex-wrap: wrap;
    gap: 12px;
}
.ui-lightbox-caption {
    font-size: 0.88rem;
    color: #94a3b8;
    line-height: 1.4;
    flex: 1 1 300px;
}
.ui-lightbox-btn {
    background: #2563eb;
    color: #ffffff !important;
    text-decoration: none;
    font-weight: 800;
    font-size: 0.92rem;
    padding: 10px 20px;
    border-radius: 8px;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: all 0.2s ease;
    box-shadow: 0 4px 14px rgba(37, 99, 235, 0.4);
    flex-shrink: 0;
}
.ui-lightbox-btn:hover {
    background: #1d4ed8;
    transform: translateY(-1px);
    box-shadow: 0 6px 18px rgba(37, 99, 235, 0.5);
}
@media (max-width: 768px) {
    .ui-lightbox-body img {
        max-height: 60vh;
    }
    .ui-lightbox-footer {
        flex-direction: column;
        align-items: stretch;
        text-align: center;
    }
    .ui-lightbox-btn {
        width: 100%;
        justify-content: center;
    }
}
"""

COMMON_LIGHTBOX_HTML = """
<!-- Full-Screen UI Lightbox Modal -->
<div id="uiLightboxModal" class="ui-lightbox-modal" role="dialog" aria-modal="true" aria-label="Full-Screen UI Inspection">
    <div class="ui-lightbox-card">
        <div class="ui-lightbox-header">
            <h4>
                <span id="lbAppTitle">CutFlow Pro</span>
                <span id="lbAppBadge" class="lb-badge">v1.0 Desktop Edition</span>
            </h4>
            <button type="button" class="ui-lightbox-close" onclick="closeUiLightbox()" aria-label="Close UI Lightbox">&times;</button>
        </div>
        <div class="ui-lightbox-body">
            <img id="lbAppImg" src="/assets/media/cutflow-ui.webp?v=20261115" alt="Desktop UI Preview" width="1920" height="1080">
        </div>
        <div class="ui-lightbox-footer">
            <div id="lbAppCaption" class="ui-lightbox-caption">100% Offline Windows 10/11 Desktop Interface</div>
            <a id="lbAppBtn" href="https://apexlocallabs.gumroad.com/l/cutflow-pro" target="_blank" rel="noopener" class="ui-lightbox-btn">Buy CutFlow Pro &rarr;</a>
        </div>
    </div>
</div>
"""

COMMON_LIGHTBOX_JS = """
<script>
function openUiLightbox(imgSrc, title, badge, caption, buyUrl, buyText) {
    var modal = document.getElementById('uiLightboxModal');
    if (!modal) return;
    document.getElementById('lbAppImg').src = imgSrc;
    document.getElementById('lbAppImg').alt = title + ' ' + (badge || '');
    document.getElementById('lbAppTitle').textContent = title || 'Desktop Application Preview';
    var bElem = document.getElementById('lbAppBadge');
    if (badge) {
        bElem.textContent = badge;
        bElem.style.display = 'inline-block';
    } else {
        bElem.style.display = 'none';
    }
    document.getElementById('lbAppCaption').innerHTML = caption || '100% Offline Windows Desktop UI • Pay Once, Own Forever';
    var btn = document.getElementById('lbAppBtn');
    if (buyUrl) {
        btn.href = buyUrl;
        btn.innerHTML = buyText || 'Get Lifetime License &rarr;';
        btn.style.display = 'inline-flex';
    } else {
        btn.style.display = 'none';
    }
    modal.classList.add('active');
    document.body.style.overflow = 'hidden';
}

function closeUiLightbox() {
    var modal = document.getElementById('uiLightboxModal');
    if (!modal) return;
    modal.classList.remove('active');
    document.body.style.overflow = '';
}

document.addEventListener('DOMContentLoaded', function() {
    var modal = document.getElementById('uiLightboxModal');
    if (modal) {
        modal.addEventListener('click', function(e) {
            if (e.target === modal) {
                closeUiLightbox();
            }
        });
    }
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') {
            closeUiLightbox();
        }
    });
});
</script>
"""

print("Common components defined.")
