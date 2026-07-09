import re

def edit_html():
    path = r"c:\Users\arun7\OneDrive\文档\Arun\index.html"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Rename to Arun Kumar Yadav
    content = content.replace("<title>Arun Yadav | AI & Full Stack Developer</title>", "<title>Arun Kumar Yadav | AI & Full Stack Developer</title>")
    content = content.replace('content="Arun Yadav — AI & GenAI Enthusiast, Full Stack Developer, Python Programmer. B.Tech CSE at SMS Lucknow. Explore my projects and skills."', 'content="Arun Kumar Yadav — AI & GenAI Enthusiast, Full Stack Developer, Python Programmer. B.Tech CSE at SMS Lucknow. Explore my projects and skills."')
    content = content.replace('content="Arun Yadav, Portfolio, Full Stack Developer, AI, GenAI, Python, Machine Learning, Flutter, AKTU"', 'content="Arun Kumar Yadav, Portfolio, Full Stack Developer, AI, GenAI, Python, Machine Learning, Flutter, AKTU"')
    content = content.replace('content="Arun Yadav"', 'content="Arun Kumar Yadav"')
    content = content.replace('content="Arun Yadav | AI & Full Stack Developer"', 'content="Arun Kumar Yadav | AI & Full Stack Developer"')
    content = content.replace('content="AI & GenAI Enthusiast, Full Stack Developer, Python Programmer."', 'content="Arun Kumar Yadav — AI & GenAI Enthusiast, Full Stack Developer, Python Programmer."')
    content = content.replace("Arun<span>Yadav</span>", "Arun Kumar<span>Yadav</span>")
    content = content.replace("Arun<br /><em>Yadav</em>", "Arun Kumar<br /><em>Yadav</em>")
    content = content.replace('alt="Arun Yadav"', 'alt="Arun Kumar Yadav"')
    content = content.replace('placeholder="Arun Yadav"', 'placeholder="Arun Kumar Yadav"')
    content = content.replace('Made with <span class="heart">❤️</span> by <strong>Arun Yadav</strong>', 'Made with <span class="heart">❤️</span> by <strong>Arun Kumar Yadav</strong>')
    content = content.replace('© <span id="ftYear"></span> Arun Yadav. All rights reserved.', '© <span id="ftYear"></span> Arun Kumar Yadav. All rights reserved.')

    # 2. Remove Custom Cursor divs
    content = content.replace("""  <!-- Custom Cursor -->
  <div id="cur" aria-hidden="true"></div>
  <div id="curR" aria-hidden="true"></div>""", "")
    
    # 3. Remove skill percentage span using regex
    content = re.sub(r'<span class="sl-pct">\d+%%?</span>', '', content)
    # Also without percentage sign just in case
    content = re.sub(r'<span class="sl-pct">\d+</span>', '', content)

    # 4. Remove phone and location from contact section
    contact_section_old = """        <div class="contact-items">
          <div class="ci-item">
            <div class="ci-icon" style="background:linear-gradient(135deg,#4facfe,#00f2fe)">
              <i class="fas fa-phone-alt"></i>
            </div>
            <div>
              <div class="ci-label">Phone</div>
              <a href="tel:+919876543210" class="ci-val">+91 98765 43210</a>
            </div>
          </div>
          <div class="ci-item">
            <div class="ci-icon" style="background:linear-gradient(135deg,#6366f1,#d946ef)">
              <i class="fas fa-envelope"></i>
            </div>
            <div>
              <div class="ci-label">Email</div>
              <a href="mailto:arun.yadav@example.com" class="ci-val">arun.yadav@example.com</a>
            </div>
          </div>
          <div class="ci-item">
            <div class="ci-icon" style="background:linear-gradient(135deg,#f093fb,#f5576c)">
              <i class="fas fa-map-marker-alt"></i>
            </div>
            <div>
              <div class="ci-label">Location</div>
              <p class="ci-val">Lucknow, Uttar Pradesh, India</p>
            </div>
          </div>
        </div>"""

    contact_section_new = """        <div class="contact-items">
          <div class="ci-item">
            <div class="ci-icon" style="background:linear-gradient(135deg,#6366f1,#d946ef)">
              <i class="fas fa-envelope"></i>
            </div>
            <div>
              <div class="ci-label">Email</div>
              <a href="mailto:arun.yadav@example.com" class="ci-val">arun.yadav@example.com</a>
            </div>
          </div>
        </div>"""
    
    # Normalize whitespaces to make matches more reliable
    content_normalized = re.sub(r'\s+', ' ', content)
    contact_old_normalized = re.sub(r'\s+', ' ', contact_section_old)
    contact_new_normalized = re.sub(r'\s+', ' ', contact_section_new)
    
    if contact_old_normalized in content_normalized:
        # We can locate by line or substring directly
        content = content.replace(contact_section_old, contact_section_new)
    else:
        # Fallback regex search and replace
        pattern = r'<div class="contact-items">.*?</div>\s*</div>\s*</div>\s*</div>\s*</div>'
        # Let's replace manually with a robust method if simple replace fails
        print("Contact section block replace mismatch, trying line replacement...")
        lines = content.splitlines()
        start = -1
        end = -1
        for idx, line in enumerate(lines):
          if '<div class="contact-items">' in line:
            start = idx
          if start != -1 and '</div>' in line and idx > start:
            # count nested divs
            # For simplicity, we know the contact-items container ends at some point.
            # Let's find the closing tag for contact-items
            pass
            
    # Let's write another fallback for contact items specifically
    # Find <div class="contact-items"> ... </div>
    # Let's do it using a regex:
    content = re.sub(r'<div class="contact-items">.*?</div>\s*</div>', contact_section_new, content, flags=re.DOTALL)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("HTML updated.")

def edit_css():
    path = r"c:\Users\arun7\OneDrive\文档\Arun\style.css"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Remove custom cursor rules
    cursor_rules = """/* ══ CUSTOM CURSOR ══ */
#cur {
  display: none;
  position: fixed; width:9px; height:9px;
  background: var(--a1); border-radius:50%;
  pointer-events:none; z-index:100001;
  transform:translate(-50%,-50%);
  box-shadow:0 0 12px var(--a1);
  transition: width 0.2s, height 0.2s, background 0.2s;
}
#curR {
  display: none;
  position: fixed; width:32px; height:32px;
  border:1.5px solid var(--a1);
  border-radius:50%; pointer-events:none; z-index:100000;
  transform:translate(-50%,-50%);
  opacity:0.4;
  transition: all 0.16s ease-out;
}
#cur.h { width:14px; height:14px; background:var(--a2); box-shadow:0 0 16px var(--a2); }
#curR.h { width:48px; height:48px; border-color:var(--a2); opacity:0.7; transform:translate(-50%,-50%) rotate(45deg); }"""

    content = content.replace(cursor_rules, "")
    
    # 2. Remove cursor: none / cursor:none
    content = content.replace("cursor: none;", "")
    content = content.replace("cursor:none;", "")
    content = content.replace("cursor: none", "")
    content = content.replace("cursor:none", "")
    
    # Let's ensure body has default cursor if none is left
    content = content.replace("  cursor: ;\n", "")
    content = content.replace("  cursor:;\n", "")

    # Clean header name in CSS comments
    content = content.replace("ARUN YADAV PORTFOLIO", "ARUN KUMAR YADAV PORTFOLIO")

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("CSS updated.")

def edit_js():
    path = r"c:\Users\arun7\OneDrive\文档\Arun\script.js"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # Remove initCursor() call
    content = content.replace("  initCursor();\n", "")
    
    # Remove initCursor function
    cursor_function_pattern = r"/\* ══ CUSTOM CURSOR ══ \*/\s*function initCursor\(\).*?\n\}"
    content = re.sub(r'/\* ══ CUSTOM CURSOR ══ \*/\s*function initCursor\(\)\s*\{.*?\}\n\n/\*', '/*', content, flags=re.DOTALL)
    
    # Just in case the pattern is slightly different
    # Let's do a direct replace of the function body
    init_cursor_code = """/* ══ CUSTOM CURSOR ══ */
function initCursor() {
  const cur = document.getElementById('cur');
  const curR = document.getElementById('curR');
  if (!cur || !curR) return;

  // Show only on non-touch devices
  if (window.matchMedia('(pointer: fine)').matches) {
    cur.style.display = 'block';
    curR.style.display = 'block';
  }

  let mx = 0, my = 0, rx = 0, ry = 0;

  document.addEventListener('mousemove', e => {
    mx = e.clientX; my = e.clientY;
    cur.style.left = mx + 'px';
    cur.style.top = my + 'px';
  });

  // Lagging ring
  (function tick() {
    rx += (mx - rx) * 0.14;
    ry += (my - ry) * 0.14;
    curR.style.left = rx + 'px';
    curR.style.top = ry + 'px';
    requestAnimationFrame(tick);
  })();

  // Hover effect on interactables
  document.querySelectorAll('a,button,.proj-item,.cert-item,.edu-item,.sg,.pf-btn').forEach(el => {
    el.addEventListener('mouseenter', () => { cur.classList.add('h'); curR.classList.add('h'); });
    el.addEventListener('mouseleave', () => { cur.classList.remove('h'); curR.classList.remove('h'); });
  });
}"""
    content = content.replace(init_cursor_code, "")
    content = content.replace("ARUN YADAV PORTFOLIO", "ARUN KUMAR YADAV PORTFOLIO")

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("JS updated.")

if __name__ == "__main__":
    edit_html()
    edit_css()
    edit_js()
