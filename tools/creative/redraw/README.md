# Logo-matched redraw (Jared, Dec 9-10 2026: "Match the art exactly", approved after the carrot pilot)
- jobs.json: the 43 lesson scenes (slug, scene, prod = real box in frame, spec = label positions).
- gen2.js: ChatGPT prompt builder with face spec v2 (store as localStorage.__hsgen2, call with SC, PROD).
- For each job: full navigate to chatgpt.com, run gen2, Return, save to Drive via __hssend, download,
  re-place label points on the new art (old specs are a starting point only), label.py, audit --social, then
  write media/blog/<slug>/hero.webp + hero.jpg.
- Done Dec 10 2026: all 43 lessons redrawn (carrot pilot + 42). Specs in specs/ match the new art. label.py supports title_x for off-centre titles.
