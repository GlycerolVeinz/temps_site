import sys, json
from graphify.build import build_from_json
from graphify.cluster import score_all
from graphify.analyze import god_nodes, surprising_connections, suggest_questions
from graphify.report import generate
from graphify.export import to_json
from pathlib import Path

extraction = json.loads(Path('graphify-out/.graphify_extract.json').read_text(encoding="utf-8"))
detection  = json.loads(Path('graphify-out/.graphify_detect.json').read_text(encoding="utf-8"))
analysis   = json.loads(Path('graphify-out/.graphify_analysis.json').read_text(encoding="utf-8"))

G = build_from_json(extraction, root='/home/glycerolveinz/Documents/Work/temps_site', directed=False)
communities = {int(k): v for k, v in analysis['communities'].items()}
cohesion = {int(k): v for k, v in analysis['cohesion'].items()}
tokens = {'input': extraction.get('input_tokens', 0), 'output': extraction.get('output_tokens', 0)}

labels = {
    0: "ESLint Config",
    1: "Band & Music Pages",
    2: "App Layout & Fonts",
    3: "Shows Page & Components",
    4: "Sanity Studio Tool",
    5: "UI Components & Hooks",
    6: "Web Manifest",
    7: "Sanity Schema & Config",
    8: "Streaming Page & Cards",
    9: "JS/TS Config",
    10: "Ideas & Concepts",
    11: "Next.js Config",
    12: "Robots SEO",
    13: "PostCSS Config",
    14: "Agents Config",
    15: "Sanity Agents",
    16: "Cutout Rotor",
    17: "Landscape Background",
    18: "Portrait Background",
    19: "Logo SVG",
    20: "Apple Touch Icon",
    21: "Favicon 16x16",
    22: "Favicon 32x32",
    23: "Icon 192",
    24: "Icon 512",
    25: "OG Image"
}

questions = suggest_questions(G, communities, labels)

report = generate(G, communities, cohesion, labels, analysis['gods'], analysis['surprises'], detection, tokens, '/home/glycerolveinz/Documents/Work/temps_site', suggested_questions=questions)
Path('graphify-out/GRAPH_REPORT.md').write_text(report, encoding="utf-8")
Path('graphify-out/.graphify_labels.json').write_text(json.dumps({str(k): v for k, v in labels.items()}, ensure_ascii=False), encoding="utf-8")

wrote = to_json(G, communities, 'graphify-out/graph.json', community_labels=labels)
if not wrote:
    print('ERROR: refused to shrink graphify-out/graph.json (existing graph has more nodes; #479).')
    print('If this shrink is intentional (you deleted files), re-run a full build with --force.')
print('Report updated with community labels')
