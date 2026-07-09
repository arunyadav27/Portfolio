import re

def edit_html():
    path = r"c:\Users\arun7\OneDrive\文档\Arun\index.html"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # Regex to remove sl-bar elements
    # <div class="sl-bar"><div class="sl-fill" data-w="92"></div></div>
    # Let's match <div class="sl-bar">...</div>
    content = re.sub(r'<div class="sl-bar">.*?</div>\s*</div>', '', content)
    # Just in case, also match: <div class="sl-bar"><div class="sl-fill" data-w="\d+"></div></div>
    content = re.sub(r'<div class="sl-bar"><div class="sl-fill" data-w="\d+"></div></div>', '', content)

    # Let's clean up any double spaces or empty tags in lists
    # e.g., <li> \n \n </li>
    # Let's make sure the <li> tag is compact
    # e.g., <li>\n <span class="sl-name">...</span>\n </li>
    # We can do this cleanly by regex:
    # <li>\s*(<span class="sl-name">.*?</span>)\s*</li>
    content = re.sub(r'<li>\s*(<span class="sl-name">.*?</span>)\s*</li>', r'<li>\n            \1\n          </li>', content)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("HTML updated (removed skill bars).")

def edit_css():
    path = r"c:\Users\arun7\OneDrive\文档\Arun\style.css"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # Redesign .sg-list to be a tag list
    old_sg_list_style = """.sg-list { list-style:none; display:flex; flex-direction:column; gap:20px; }
.sg-list li { display:flex; align-items:center; gap:12px; }

.sl-name {
  font-family:var(--font-title); font-size:0.85rem; font-weight:600;
  color:var(--ink); display:flex; align-items:center; gap:8px;
  min-width:150px; white-space:nowrap;
}
.sl-name i { font-size:1rem; }

.sl-bar {
  flex:1; height:5px; background:rgba(255,255,255,0.07);
  border-radius:10px; overflow:hidden;
}
.sl-fill {
  height:100%; width:0;
  background:var(--accent-grad2); border-radius:10px;
  transition:width 1.4s cubic-bezier(0.4,0,0.2,1);
  position:relative;
}
.sl-fill::after {
  content:''; position:absolute; top:0; left:-100%; width:100%; height:100%;
  background:linear-gradient(90deg,transparent,rgba(255,255,255,0.35),transparent);
  animation:shimmer 2s infinite;
}
@keyframes shimmer { 0%{left:-100%} 100%{left:100%} }

.sl-pct {
  font-family:var(--font-title); font-size:0.73rem; font-weight:700;
  color:var(--a2); min-width:36px; text-align:right;
}"""

    new_sg_list_style = """.sg-list {
  list-style: none;
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
}
.sg-list li {
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  padding: 10px 18px;
  border-radius: 50px;
  display: flex;
  align-items: center;
  transition: border-color 0.25s, transform 0.22s, box-shadow 0.25s;
}
.sg-list li:hover {
  border-color: var(--a1);
  transform: translateY(-2px);
  box-shadow: var(--glow);
}

.sl-name {
  font-family: var(--font-title);
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--ink);
  display: flex;
  align-items: center;
  gap: 8px;
  white-space: nowrap;
}
.sl-name i { font-size: 1.05rem; }"""

    # Direct replacement
    if old_sg_list_style in content:
        content = content.replace(old_sg_list_style, new_sg_list_style)
    else:
        # Fallback to general replace if formatting differs slightly
        # Let's replace the properties individually
        print("CSS replacement pattern mismatch, replacing parts...")
        content = content.replace(".sg-list li { display:flex; align-items:center; gap:12px; }", "")
        # Remove sl-bar, sl-fill, sl-pct classes using regex
        content = re.sub(r'\.sl-bar\s*\{.*?\}\s*', '', content, flags=re.DOTALL)
        content = re.sub(r'\.sl-fill\s*\{.*?\}\s*', '', content, flags=re.DOTALL)
        content = re.sub(r'\.sl-fill::after\s*\{.*?\}\s*', '', content, flags=re.DOTALL)
        content = re.sub(r'@keyframes shimmer\s*\{.*?\}\s*', '', content, flags=re.DOTALL)
        content = re.sub(r'\.sl-pct\s*\{.*?\}\s*', '', content, flags=re.DOTALL)
        # Update sg-list and sl-name styles
        content = re.sub(r'\.sg-list\s*\{.*?\}', new_sg_list_style, content, flags=re.DOTALL)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("CSS updated (re-styled skills layout).")

def edit_js():
    path = r"c:\Users\arun7\OneDrive\文档\Arun\script.js"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Remove initSkillBars() invocation
    content = content.replace("  initSkillBars();\n", "")
    
    # 2. Remove initSkillBars function definition
    skill_bars_function = """/* ══ SKILL BARS ══ */
function initSkillBars() {
  const fills = document.querySelectorAll('.sl-fill');
  if (!fills.length) return;

  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        const w = e.target.getAttribute('data-w');
        setTimeout(() => { e.target.style.width = w + '%'; }, 200);
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.4 });

  fills.forEach(f => io.observe(f));
}"""
    content = content.replace(skill_bars_function, "")

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("JS updated (removed initSkillBars function).")

if __name__ == "__main__":
    edit_html()
    edit_css()
    edit_js()
