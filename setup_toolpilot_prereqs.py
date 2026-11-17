from PIL import Image
import os

# 1. Update partners.html
partners_path = r"C:\Users\Shawn\Desktop\websitesales\apex_local_website_backup\partners.html"
with open(partners_path, "r", encoding="utf-8") as f:
    html = f.read()

target = "</footer>"
badge_html = """
    <div style="margin: 20px auto 10px; max-width: 900px; padding: 16px 20px; background: rgba(255,255,255,0.02); border: 1px solid #1e293b; border-radius: 8px; text-align: center;">
        <span style="color: #64748b; font-size: 0.78rem; text-transform: uppercase; font-weight: 700; letter-spacing: 0.05em;">Featured Directory and Software Partners</span>
        <p style="color: #94a3b8; font-size: 0.85rem; margin-top: 6px;">
            Proudly indexed and verified on 
            <a href="https://www.toolpilot.ai" target="_blank" rel="noopener" style="color: #38bdf8; text-decoration: underline;">ToolPilot.ai</a> &bull; 
            <a href="https://sourceforge.net/projects/cutflow-pro" target="_blank" rel="noopener" style="color: #38bdf8; text-decoration: underline;">SourceForge</a> &bull; 
            <a href="https://alternativeto.net/software/cutflow-pro" target="_blank" rel="noopener" style="color: #38bdf8; text-decoration: underline;">AlternativeTo</a> &bull; 
            <a href="https://www.producthunt.com/products/apex-local-labs-offline-windows-suite" target="_blank" rel="noopener" style="color: #38bdf8; text-decoration: underline;">Product Hunt</a>
        </p>
    </div>
</footer>"""

if "ToolPilot.ai" not in html:
    html = html.replace(target, badge_html)
    with open(partners_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("[+] Added reciprocal partner badge to partners.html!")

# 2. Stage JPG logo
src_png = r"C:\Users\Shawn\.gemini\antigravity\brain\a2947075-1326-43d0-95e0-add5a4faea9b\browser_sandbox\uploads\ApexLocalLabs_Whop_Logo_Square_500.png"
dest_upload_dir = r"C:\Users\Shawn\.gemini\antigravity\brain\d0f3e79c-6033-4239-8dcb-144f77cdecf7\browser_sandbox\uploads"
os.makedirs(dest_upload_dir, exist_ok=True)
dest_jpg = os.path.join(dest_upload_dir, "toolpilot_logo_500.jpg")

im = Image.open(src_png).convert("RGB")
im.resize((500, 500)).save(dest_jpg, "JPEG", quality=95)
print(f"[+] Created and staged 500x500 JPG logo: {dest_jpg}")
