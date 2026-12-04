import os
from pathlib import Path

out_dir = Path("Thesis_Project/10_writing/figures")
out_dir.mkdir(parents=True, exist_ok=True)

def generate_fig1_svg():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 480" width="100%" height="100%">
  <style>
    .title { font-family: sans-serif; font-size: 18px; font-weight: bold; fill: #1e293b; text-anchor: middle; }
    .subtitle { font-family: sans-serif; font-size: 12px; fill: #64748b; text-anchor: middle; }
    .label { font-family: sans-serif; font-size: 13px; font-weight: bold; fill: #334155; text-anchor: middle; }
    .val { font-family: sans-serif; font-size: 11px; fill: #1e293b; text-anchor: middle; font-weight: 600; }
    .axis { stroke: #94a3b8; stroke-width: 1.5; }
    .grid { stroke: #e2e8f0; stroke-width: 1; stroke-dasharray: 4,4; }
    .legend-text { font-family: sans-serif; font-size: 12px; fill: #334155; }
    .callout { font-family: sans-serif; font-size: 11px; font-weight: bold; fill: #0f172a; }
  </style>

  <rect width="800" height="480" fill="#ffffff" rx="8" />
  
  <text x="400" y="32" class="title">Figure 1: Causal Modality Perturbation Response</text>
  <text x="400" y="52" class="subtitle">% Delta in mAP10 from Unperturbed Baseline Across Models</text>

  <!-- Legend -->
  <rect x="180" y="70" width="16" height="12" fill="#2b5c8f" rx="2" />
  <text x="202" y="81" class="legend-text">Zero State</text>

  <rect x="290" y="70" width="16" height="12" fill="#4682b4" rx="2" />
  <text x="312" y="81" class="legend-text">Shuffle State (Permuted)</text>

  <rect x="480" y="70" width="16" height="12" fill="#d95f02" rx="2" />
  <text x="502" y="81" class="legend-text">Zero Visual</text>

  <rect x="590" y="70" width="16" height="12" fill="#fdae61" rx="2" />
  <text x="612" y="81" class="legend-text">Shuffle Visual (Permuted)</text>

  <!-- Grid Lines -->
  <!-- 0% is at y = 140 -->
  <!-- -5% is at y = 210 -->
  <!-- -10% is at y = 280 -->
  <!-- -15% is at y = 350 -->
  <!-- scale: 14 px per 1% -->
  <line x1="80" y1="140" x2="740" y2="140" stroke="#000000" stroke-width="1.5" />
  <text x="68" y="144" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">0%</text>

  <line x1="80" y1="210" x2="740" y2="210" class="grid" />
  <text x="68" y="214" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">-5%</text>

  <line x1="80" y1="280" x2="740" y2="280" class="grid" />
  <text x="68" y="284" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">-10%</text>

  <line x1="80" y1="350" x2="740" y2="350" class="grid" />
  <text x="68" y="354" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">-15%</text>

  <!-- Group 1: B1 Visual Only (center x = 160) -->
  <!-- zero vis: -4.5% = 63 px -> y = 140, h = 63 -->
  <rect x="150" y="140" width="20" height="63" fill="#d95f02" rx="2" />
  <text x="160" y="215" class="val">-4.5%</text>
  <text x="160" y="420" class="label">B1 (Visual Only)</text>

  <!-- Group 2: B2 State Only (center x = 280) -->
  <!-- zero state: -9.8% = 137.2 px -> y = 140, h = 137 -->
  <rect x="270" y="140" width="20" height="137" fill="#2b5c8f" rx="2" />
  <text x="280" y="290" class="val">-9.8%</text>
  <text x="280" y="420" class="label">B2 (State Only)</text>

  <!-- Group 3: B3 Fusion (center x = 420) -->
  <!-- zero state: -7.5% = 105 px -->
  <rect x="375" y="140" width="20" height="105" fill="#2b5c8f" rx="2" />
  <text x="385" y="258" class="val">-7.5%</text>

  <!-- shuffle state: -14.3% = 200.2 px -->
  <rect x="400" y="140" width="20" height="200" fill="#4682b4" rx="2" />
  <text x="410" y="353" class="val">-14.3%</text>

  <!-- zero vis: -15.6% = 218.4 px -->
  <rect x="425" y="140" width="20" height="218" fill="#d95f02" rx="2" />
  <text x="435" y="371" class="val">-15.6%</text>

  <!-- shuffle vis: -0.8% = 11.2 px -->
  <rect x="450" y="140" width="20" height="11" fill="#fdae61" rx="2" />
  <text x="460" y="132" class="val" fill="#d95f02">-0.8%</text>
  <text x="422" y="420" class="label">B3 (Multimodal Fusion)</text>

  <!-- Group 4: B4 Flat Relations (center x = 560) -->
  <rect x="525" y="140" width="16" height="66" fill="#2b5c8f" rx="2" />
  <rect x="545" y="140" width="16" height="150" fill="#4682b4" rx="2" />
  <rect x="565" y="140" width="16" height="4" fill="#d95f02" rx="2" />
  <rect x="585" y="140" width="16" height="1" fill="#fdae61" rx="2" />
  <text x="560" y="420" class="label">B4 (+Flat Rel)</text>

  <!-- Group 5: B5 Graph Relations (center x = 680) -->
  <rect x="645" y="140" width="16" height="77" fill="#2b5c8f" rx="2" />
  <rect x="665" y="140" width="16" height="179" fill="#4682b4" rx="2" />
  <rect x="685" y="140" width="16" height="132" fill="#d95f02" rx="2" />
  <rect x="705" y="118" width="16" height="22" fill="#fdae61" rx="2" />
  <text x="680" y="420" class="label">B5 (+GNN Rel)</text>

  <!-- Highlight Callout Boxes -->
  <g transform="translate(480, 110)">
    <rect x="0" y="0" width="150" height="42" fill="#fef2f2" stroke="#ef4444" stroke-width="1.2" rx="6" />
    <text x="75" y="18" text-anchor="middle" font-family="sans-serif" font-size="10" font-weight="bold" fill="#991b1b">Visual Shuffle: -0.8%</text>
    <text x="75" y="32" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#7f1d1d">Near-zero dynamic sensitivity</text>
    <line x1="0" y1="21" x2="-20" y2="30" stroke="#ef4444" stroke-width="1.2" />
  </g>

  <g transform="translate(250, 370)">
    <rect x="0" y="0" width="150" height="42" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.2" rx="6" />
    <text x="75" y="18" text-anchor="middle" font-family="sans-serif" font-size="10" font-weight="bold" fill="#1e40af">State Shuffle: -14.3%</text>
    <text x="75" y="32" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#1e3a8a">Severe physical collapse</text>
    <line x1="150" y1="15" x2="168" y2="-10" stroke="#3b82f6" stroke-width="1.2" />
  </g>
</svg>'''
    with open(out_dir / "fig1_modality_perturbation.svg", "w", encoding="utf-8") as f:
        f.write(svg)
    print("Generated: fig1_modality_perturbation.svg")

def generate_fig2_svg():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="100%" height="100%">
  <style>
    .title { font-family: sans-serif; font-size: 18px; font-weight: bold; fill: #1e293b; text-anchor: middle; }
    .subtitle { font-family: sans-serif; font-size: 12px; fill: #64748b; text-anchor: middle; }
    .label { font-family: sans-serif; font-size: 13px; fill: #475569; text-anchor: middle; }
    .legend-text { font-family: sans-serif; font-size: 12px; fill: #334155; }
    .grid { stroke: #e2e8f0; stroke-width: 1; stroke-dasharray: 4,4; }
  </style>

  <rect width="800" height="450" fill="#ffffff" rx="8" />

  <text x="400" y="32" class="title">Figure 2: Causal Dose-Response: State Perturbation Decay</text>
  <text x="400" y="52" class="subtitle">Graceful Degradation vs. Visual Control (mAP10 over Noise Level)</text>

  <!-- Legend -->
  <line x1="220" y1="75" x2="250" y2="75" stroke="#000000" stroke-width="2" stroke-dasharray="6,4" />
  <text x="258" y="79" class="legend-text">B1 Visual Control (Flat, no state input)</text>

  <line x1="480" y1="75" x2="510" y2="75" stroke="#2b5c8f" stroke-width="3" />
  <circle cx="495" cy="75" r="4" fill="#2b5c8f" />
  <text x="518" y="79" class="legend-text">B2 State Only</text>

  <line x1="620" y1="75" x2="650" y2="75" stroke="#d95f02" stroke-width="3" />
  <circle cx="635" cy="75" r="4" fill="#d95f02" />
  <text x="658" y="79" class="legend-text">B3 Fusion</text>

  <!-- Plot Axes -->
  <!-- X ranges: 140 to 700 (5 points: 140, 280, 420, 560, 700) -->
  <!-- Y ranges: 0.115 (y=370) to 0.140 (y=120) -> 10 px per 0.001 mAP -->
  <line x1="140" y1="120" x2="140" y2="370" stroke="#94a3b8" stroke-width="1.5" />
  <line x1="140" y1="370" x2="720" y2="370" stroke="#94a3b8" stroke-width="1.5" />

  <!-- Y Ticks -->
  <line x1="140" y1="120" x2="720" y2="120" class="grid" />
  <text x="125" y="124" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">0.140</text>

  <line x1="140" y1="170" x2="720" y2="170" class="grid" />
  <text x="125" y="174" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">0.135</text>

  <line x1="140" y1="220" x2="720" y2="220" class="grid" />
  <text x="125" y="224" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">0.130</text>

  <line x1="140" y1="270" x2="720" y2="270" class="grid" />
  <text x="125" y="274" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">0.125</text>

  <line x1="140" y1="320" x2="720" y2="320" class="grid" />
  <text x="125" y="324" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">0.120</text>

  <!-- X Ticks -->
  <text x="140" y="395" class="label">0% (Clean)</text>
  <text x="280" y="395" class="label">25%</text>
  <text x="420" y="395" class="label">50%</text>
  <text x="560" y="395" class="label">75%</text>
  <text x="700" y="395" class="label">100% (Destroyed)</text>

  <!-- B1 Curve: y for 0.1270 is 370 - (12 * 10) = 250 -->
  <line x1="140" y1="250" x2="700" y2="250" stroke="#000000" stroke-width="2" stroke-dasharray="6,4" />

  <!-- B2 Curve: [0.1350, 0.1365, 0.1361, 0.1284, 0.1210] -->
  <!-- y values: 170, 155, 159, 236, 310 -->
  <polyline points="140,170 280,155 420,159 560,236 700,310" fill="none" stroke="#2b5c8f" stroke-width="3" />
  <circle cx="140" cy="170" r="5" fill="#2b5c8f" />
  <circle cx="280" cy="155" r="5" fill="#2b5c8f" />
  <circle cx="420" cy="159" r="5" fill="#2b5c8f" />
  <circle cx="560" cy="236" r="5" fill="#2b5c8f" />
  <circle cx="700" cy="310" r="5" fill="#2b5c8f" />

  <!-- B3 Curve: [0.1334, 0.1324, 0.1326, 0.1280, 0.1234] -->
  <!-- y values: 186, 196, 194, 240, 286 -->
  <polyline points="140,186 280,196 420,194 560,240 700,286" fill="none" stroke="#d95f02" stroke-width="3" />
  <circle cx="140" cy="186" r="5" fill="#d95f02" />
  <circle cx="280" cy="196" r="5" fill="#d95f02" />
  <circle cx="420" cy="194" r="5" fill="#d95f02" />
  <circle cx="560" cy="240" r="5" fill="#d95f02" />
  <circle cx="700" cy="286" r="5" fill="#d95f02" />

  <!-- Annotation on knee-point -->
  <g transform="translate(470, 175)">
    <rect x="0" y="0" width="180" height="38" fill="#f8fafc" stroke="#64748b" stroke-width="1" rx="4" />
    <text x="90" y="16" text-anchor="middle" font-family="sans-serif" font-size="10" font-weight="bold" fill="#0f172a">Knee-Shaped Causal Decay</text>
    <text x="90" y="29" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#475569">State noise drops past 50% dose</text>
  </g>
</svg>'''
    with open(out_dir / "fig2_dose_response.svg", "w", encoding="utf-8") as f:
        f.write(svg)
    print("Generated: fig2_dose_response.svg")

def generate_fig3_svg():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="100%" height="100%">
  <style>
    .title { font-family: sans-serif; font-size: 18px; font-weight: bold; fill: #1e293b; text-anchor: middle; }
    .subtitle { font-family: sans-serif; font-size: 12px; fill: #64748b; text-anchor: middle; }
    .label { font-family: sans-serif; font-size: 13px; font-weight: bold; fill: #334155; text-anchor: middle; }
    .val { font-family: sans-serif; font-size: 13px; fill: #0f172a; text-anchor: middle; font-weight: bold; }
    .grid { stroke: #e2e8f0; stroke-width: 1; stroke-dasharray: 4,4; }
  </style>

  <rect width="800" height="450" fill="#ffffff" rx="8" />

  <text x="400" y="32" class="title">Figure 3: Resolving the Relational Trap</text>
  <text x="400" y="52" class="subtitle">Impact of Branch Regularization (Leave-One-Match-Out, n=9)</text>

  <!-- Y range: 0.100 (y=370) to 0.160 (y=100) -> 45 px per 0.01 mAP -->
  <line x1="120" y1="100" x2="720" y2="100" class="grid" />
  <text x="105" y="104" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">0.160</text>

  <line x1="120" y1="145" x2="720" y2="145" class="grid" />
  <text x="105" y="149" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">0.150</text>

  <line x1="120" y1="190" x2="720" y2="190" class="grid" />
  <text x="105" y="194" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">0.140</text>

  <line x1="120" y1="235" x2="720" y2="235" class="grid" />
  <text x="105" y="239" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">0.130</text>

  <line x1="120" y1="280" x2="720" y2="280" class="grid" />
  <text x="105" y="284" font-family="sans-serif" font-size="11" fill="#64748b" text-anchor="end">0.120</text>

  <line x1="120" y1="370" x2="720" y2="370" stroke="#000000" stroke-width="1.5" />

  <!-- Bar 1: B3 (No Rel): 0.1347 -> y = 370 - (34.7 * 4.5) = 213.8 px, h = 156.2 -->
  <rect x="170" y="214" width="70" height="156" fill="#7570b3" rx="4" />
  <text x="205" y="200" class="val">0.1347</text>
  <text x="205" y="395" class="label">B3 (No Rel)</text>

  <!-- Bar 2: B4 (Naive Flat Rel): 0.1229 -> y = 370 - (22.9 * 4.5) = 267 px, h = 103 -->
  <rect x="310" y="267" width="70" height="103" fill="#e7298a" rx="4" />
  <text x="345" y="253" class="val">0.1229</text>
  <text x="345" y="395" class="label">B4 (Naive Flat)</text>

  <!-- Bar 3: B5 (Graph GNN): 0.1410 -> y = 370 - (41 * 4.5) = 185.5 px, h = 184.5 -->
  <rect x="450" y="185" width="70" height="185" fill="#1b9e77" rx="4" />
  <text x="485" y="171" class="val">0.1410</text>
  <text x="485" y="395" class="label">B5 (Graph GNN)</text>

  <!-- Bar 4: B4 + Dropout (p=0.4): 0.1497 -> y = 370 - (49.7 * 4.5) = 146 px, h = 224 -->
  <rect x="590" y="146" width="70" height="224" fill="#d95f02" rx="4" />
  <text x="625" y="132" class="val">0.1497</text>
  <text x="625" y="395" class="label">B4 + Drop (p=0.4)</text>

  <!-- Callouts -->
  <g transform="translate(240, 290)">
    <rect x="0" y="0" width="130" height="42" fill="#fff1f2" stroke="#e11d48" stroke-width="1.2" rx="6" />
    <text x="65" y="17" text-anchor="middle" font-family="sans-serif" font-size="10" font-weight="bold" fill="#be123c">Significant Drop</text>
    <text x="65" y="31" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#9f1239">p = 0.019 (vs B3)</text>
  </g>

  <g transform="translate(560, 80)">
    <rect x="0" y="0" width="150" height="42" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.2" rx="6" />
    <text x="75" y="17" text-anchor="middle" font-family="sans-serif" font-size="10" font-weight="bold" fill="#15803d">+0.0268 Regularization</text>
    <text x="75" y="31" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#166534">Overcomes scale dominance</text>
  </g>
</svg>'''
    with open(out_dir / "fig3_relational_regularization.svg", "w", encoding="utf-8") as f:
        f.write(svg)
    print("Generated: fig3_relational_regularization.svg")

if __name__ == "__main__":
    generate_fig1_svg()
    generate_fig2_svg()
    generate_fig3_svg()
    print("Done generating all SVG figures in Thesis_Project/10_writing/figures!")
