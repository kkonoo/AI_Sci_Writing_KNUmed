"""Situation figures for the Before/After examples: what was done, what was seen, what can be said.

One layout, many examples. Each entry in FIGS becomes assets/img/<week>/<name>.svg (Korean)
and <name>.en.svg (English). Text comes from the example on the week page only.

    python3 figs/situations.py
"""
import random

from common import scene, save, icon

HEAD = {"ko": ("한 일", "본 것", "말할 수 있는 것"), "en": ("What was done", "What was seen", "What you can say")}
NOTE = {"ko": "가상의 예시", "en": "Fictional example"}
UUO = {"ko": ("UUO 마우스", "compound X 투여"), "en": ("Mice with UUO", "given compound X")}


def R(ko, en, src=None, no=False):
    """A box in the right column. src: indices of the middle boxes that lead to it. no: cannot be said."""
    return dict(ko=ko, en=en, src=src, no=no)


FIGS = [
    dict(week="w01", name="ex_conclusion_wet", left=UUO,
         mid=[dict(ko=("Masson's trichrome 염색", "섬유화 면적을 정량"), en=("Masson's trichrome staining", "fibrotic area quantified"))],
         right=[R(("알아낸 것", "compound X가 UUO 신장의 섬유화 면적을 줄임"), ("What was found", "compound X reduced the fibrotic area in UUO kidneys"))],
         note=dict(ko="Before는 한 일, After는 알아낸 것을 씀", en="Before states what was done. After states what was found.")),
    dict(week="w01", name="ex_conclusion_dry",
         left=dict(ko=("사람 신장 생검", "공개 단일세포 RNA 시퀀싱 데이터를 다시 분석"), en=("Human kidney biopsies", "public single-cell RNA sequencing data, reanalyzed")),
         mid=[dict(ko=("섬유아세포 아형의 비율", "샘플별로 비교"), en=("Proportions of fibroblast subtypes", "compared across samples"))],
         right=[R(("알아낸 것", "섬유화 환자의 생검에서 MF2 아형의 비율이 더 큼"), ("What was found", "MF2 made up a larger share of fibroblasts in patients with fibrosis"))],
         note=dict(ko="Before는 한 일, After는 알아낸 것을 씀", en="Before states what was done. After states what was found.")),
    dict(week="w03", name="ex_claim_first", left=UUO,
         mid=[dict(ko=("Masson's trichrome 염색", "섬유화 면적 감소 (조직 수준)"), en=("Masson's trichrome staining", "lower fibrotic area (tissue level)")),
              dict(ko=("qPCR", "Col1a1, Acta2 발현 감소 (유전자 발현 수준)"), en=("qPCR", "lower Col1a1 and Acta2 expression (gene expression level)"))],
         right=[R(("주장 하나", "compound X가 두 수준에서 섬유화를 줄임"), ("One claim", "compound X reduced fibrosis at both levels"))],
         head=dict(ko=("한 일", "본 것", "문단의 주장"), en=("What was done", "What was seen", "The claim of the paragraph")),
         note=dict(ko="Before는 측정부터, After는 주장부터 씀", en="Before starts with the measurements. After starts with the claim.")),
    dict(week="w03", name="ex_new_info_last",
         left=dict(ko=("섬유아세포", "네 아형으로 나눔"), en=("Fibroblasts", "divided into four subtypes")),
         mid=[dict(ko=("그중 한 아형, MF2", "섬유아세포 중 비율(중앙값): 섬유화 환자 24%, 대조군 7% (P = 0.008)"),
                   en=("One subtype, MF2", "median 24% of fibroblasts in patients, 7% in controls (P = 0.008)"))],
         right=[R(("새 정보", "MF2는 섬유화 환자에서 더 흔함"), ("New information", "MF2 was more common in patients with fibrosis"))],
         head=dict(ko=("앞 문장", "본 것", "문장 끝에 둘 것"), en=("Sentence before", "What was seen", "What goes at the end")),
         note=dict(ko="아는 말(subtypes)로 시작하고 새 정보(수치)로 끝냄", en="Start with the known word (subtypes) and end with the new information (the numbers).")),
    dict(week="w03", name="ex_connectives", left=UUO,
         mid=[dict(ko=("섬유화 면적", "낮아짐"), en=("Fibrotic area", "lower")),
              dict(ko=("Smad3 인산화", "낮아짐"), en=("Smad3 phosphorylation", "lower")),
              dict(ko=("체중", "군 사이에 차이 없음"), en=("Body weight", "no difference between the groups"))],
         right=[R(("바뀐 것 둘", "덧붙임: also"), ("Two things changed", "addition: also"), src=[0, 1]),
                R(("바뀌지 않은 것", "대조: In contrast"), ("One thing did not change", "contrast: In contrast"), src=[2])],
         head=dict(ko=("한 일", "본 것", "문장 사이의 관계"), en=("What was done", "What was seen", "How the sentences relate")),
         note=dict(ko="Before는 세 결과를 모두 Moreover로 이음", en="Before joins all three results with Moreover.")),
    dict(week="w03", name="ex_parallel",
         left=dict(ko=("MF2의 정체", "두 가지로 확인"), en=("The identity of MF2", "confirmed in two ways")),
         mid=[dict(ko=("표지 유전자", "MF2 세포가 알려진 근섬유아세포 표지 유전자를 발현"), en=("Marker genes", "MF2 cells expressed known myofibroblast marker genes")),
              dict(ko=("공간 전사체", "신장 절편 데이터에 MF2 세포가 있음"), en=("Spatial transcriptomics", "MF2 cells were present in data from kidney sections"))],
         right=[R(("같은 형식 두 문장", "First, MF2 cells … Second, MF2 cells …"), ("Two sentences, one form", "First, MF2 cells … Second, MF2 cells …"))],
         head=dict(ko=("주제문", "근거 두 가지", "쓰는 법"), en=("Topic sentence", "Two lines of evidence", "How to write them")),
         note=dict(ko="Before는 두 근거를 서로 다른 형식으로 씀", en="Before writes the two lines of evidence in different forms.")),
    dict(week="w03", name="ex_this", left=UUO,
         mid=[dict(ko=("섬유화 면적", "낮아짐"), en=("Fibrotic area", "lower")),
              dict(ko=("Smad3 인산화", "낮아짐"), en=("Smad3 phosphorylation", "lower"))],
         right=[R(("추정", "compound X는 TGF-β/Smad3 신호를 거쳐 작용함"), ("Suggestion", "compound X acts through TGF-β/Smad3 signaling"), src=[1])],
         head=dict(ko=("한 일", "본 것", "근거가 가리키는 것"), en=("What was done", "What was seen", "What the evidence suggests")),
         note=dict(ko="추정의 근거는 Smad3 인산화 감소임. Before의 This는 둘 중 무엇인지 알 수 없음",
                   en="The suggestion rests on the lower Smad3 phosphorylation. In Before, This could be either result.")),
    dict(week="w05", name="ex_mechanism", left=UUO,
         mid=[dict(ko=("Smad3 인산화", "폐쇄된 신장에서 낮아짐"), en=("Smad3 phosphorylation", "lower in the obstructed kidney"))],
         right=[R(("그림이 보여 주는 것", "compound X가 Smad3 인산화를 낮춤"), ("What the figure shows", "compound X lowers Smad3 phosphorylation")),
                R(("그림이 보여 주지 않는 것", "TGF-β/Smad3 신호를 막아서 섬유화를 예방함"), ("Not shown by the figure", "it prevents fibrosis by blocking TGF-β/Smad3 signaling"), no=True)],
         note=dict(ko="결론 문장은 데이터가 보여 주는 만큼만 씀", en="A conclusion sentence says only as much as the data show.")),
    dict(week="w07", name="ex_model_scope",
         left=dict(ko=("UUO 마우스", "compound X 투여, 군당 n = 6"), en=("Mice with UUO", "given compound X, n = 6 per group")),
         mid=[dict(ko=("섬유화 면적 (Fig. 2b)", "18.2%에서 9.6%로 낮아짐 (P = 0.0004)"), en=("Fibrotic area (Fig. 2b)", "lowered from 18.2% to 9.6% (P = 0.0004)"))],
         right=[R(("해석", "compound X가 UUO 모델에서 섬유화를 제한함"), ("Interpretation", "compound X limits fibrosis in the UUO model")),
                R(("넓힌 것", "만성 신장 질환의 유망한 치료제임"), ("Too wide", "it is a promising therapy for chronic kidney disease"), no=True)],
         note=dict(ko="이 모델의 결과를 사람 질환이나 치료 효과로 넓히지 않음", en="Do not widen a result from this model to human disease or treatment.")),
    dict(week="w07", name="ex_no_difference",
         left=dict(ko=("두 군 비교", "UUO + vehicle, UUO + compound X"), en=("Two groups compared", "UUO + vehicle and UUO + compound X")),
         mid=[dict(ko=("체중 (Fig. 1b)", "차이 없음 (P = 0.41)"), en=("Body weight (Fig. 1b)", "no difference (P = 0.41)")),
              dict(ko=("혈청 크레아티닌 (Fig. 1c)", "차이 없음 (P = 0.57)"), en=("Serum creatinine (Fig. 1c)", "no difference (P = 0.57)"))],
         right=[R(("쓸 수 있는 문장", "두 군 사이에 차이가 없었음 (did not differ)"), ("What you can write", "the two groups did not differ")),
                R(("쓸 수 없는 문장", "신장 기능이 유의하게 좋아졌음"), ("What you cannot write", "kidney function improved significantly"), no=True)],
         note=dict(ko="차이를 찾지 못했다는 것이 효과가 없다는 증거는 아님", en="Finding no difference is not evidence of no effect.")),
    dict(week="w07", name="ex_accompanied", left=UUO,
         mid=[dict(ko=("섬유화", "줄어듦"), en=("Fibrosis", "reduced")),
              dict(ko=("Smad3 (Fig. 4b)", "인산화 Smad3 / 전체 Smad3 비율이 낮아짐"), en=("Smad3 (Fig. 4b)", "lower ratio of phosphorylated to total Smad3"))],
         right=[R(("보인 것", "두 변화가 함께 나타남"), ("What was shown", "the two changes occurred together")),
                R(("보이지 않은 것", "Smad3 신호를 억제해서 섬유화가 줄었음"), ("What was not shown", "fibrosis fell because Smad3 signaling was inhibited"), no=True)],
         note=dict(ko="차단 실험(억제제, knockout)이 없으면 by inhibiting을 쓰지 않음", en="Without a blocking experiment (inhibitor, knockout), do not write by inhibiting.")),
    dict(week="w08", name="ex_result_vs_interpretation",
         left=dict(ko=("두 군 비교", "compound X, vehicle"), en=("Two groups compared", "compound X and vehicle")),
         mid=[dict(ko=("qPCR (Figure 3A)", "Col1a1 mRNA가 vehicle보다 52% 낮음"), en=("qPCR (Figure 3A)", "Col1a1 mRNA 52% lower than with vehicle"))],
         right=[R(("Results에 쓸 것", "측정한 것: Col1a1 mRNA가 52% 줄었음"), ("For the Results", "what was measured: Col1a1 mRNA fell by 52%")),
                R(("Results에 쓰지 않을 것", "기전: TGF-β 신호를 막음"), ("Not for the Results", "mechanism: it blocks TGF-β signaling"), no=True)],
         head=dict(ko=("한 일", "본 것", "리뷰어가 나눠 읽을 것"), en=("What was done", "What was seen", "What the reviewer separates")),
         note=dict(ko="기전이나 의미는 Discussion에서 다룸", en="Mechanism and meaning belong in the Discussion.")),
    dict(week="w09", name="ex_match_conditions",
         left=dict(ko=("인용할 논문 [7]", "간 성상세포 배양 실험"), en=("The paper to cite [7]", "cultured hepatic stellate cells")),
         mid=[dict(ko=("[7]이 보인 것", "배양한 간 성상세포에서 compound X가 Smad3 인산화를 낮춤"), en=("What [7] showed", "compound X lowered Smad3 phosphorylation in cultured hepatic stellate cells"))],
         right=[R(("인용할 수 있는 주장", "간 성상세포 배양에서 낮췄음"), ("A claim [7] supports", "it lowered it in cultured hepatic stellate cells")),
                R(("인용할 수 없는 주장", "신장 섬유아세포에서 억제함"), ("A claim [7] does not support", "it inhibits it in kidney fibroblasts"), no=True)],
         head=dict(ko=("논문", "논문의 결과", "내 문장"), en=("The paper", "Its result", "Your sentence")),
         note=dict(ko="세포와 조직이 같아야 같은 주장으로 인용할 수 있음", en="Cite a paper for a claim only when the cells and tissue match.")),
    dict(week="w10", name="ex_gap",
         left=dict(ko=("compound X", "지금까지의 문헌"), en=("Compound X", "the literature so far")),
         mid=[dict(ko=("알려진 것 [6]", "배양한 섬유아세포에서 Smad3 인산화를 낮춤"), en=("Known [6]", "it lowers Smad3 phosphorylation in cultured fibroblasts")),
              dict(ko=("보고되지 않은 것", "in vivo에서 신장 섬유화를 줄이는지"), en=("Not reported", "whether it reduces kidney fibrosis in vivo"))],
         right=[R(("Gap", "이 연구가 답할 수 있는 크기의 빈틈"), ("Gap", "a gap of the size this study can answer"), src=[0, 1]),
                R(("너무 넓은 gap", "신장에서 항섬유화 약물을 연구한 논문이 없음"), ("Too wide", "no study of anti-fibrotic drugs in the kidney"), src=[], no=True)],
         head=dict(ko=("대상", "문헌에서 찾은 것", "Introduction에 쓸 gap"), en=("Subject", "What the literature shows", "The gap for the Introduction")),
         note=dict(ko="gap은 검색한 만큼만 씀", en="State a gap only as far as your search supports it.")),
    dict(week="w11", name="ex_creatinine",
         left=dict(ko=("UUO 모델", "한쪽 신장만 폐쇄. 반대쪽 신장은 온전함"), en=("The UUO model", "one kidney is obstructed, the contralateral kidney is intact")),
         mid=[dict(ko=("혈청 크레아티닌", "두 신장을 함께 반영. 이 연구에서는 변화 없음"), en=("Serum creatinine", "reflects both kidneys; no change in this study"))],
         right=[R(("다른 이유", "폐쇄된 신장이 손상되어도 정상으로 남을 수 있음"), ("Why the results differ", "it can stay normal even when the obstructed kidney is injured"))],
         head=dict(ko=("모델", "측정", "이전 연구 [8]과 다른 이유"), en=("Model", "Measurement", "Why it differs from [8]")),
         note=dict(ko="기존 연구와 다르면 가장 그럴듯한 이유를 씀", en="When your result differs from earlier work, give the most likely reason.")),
    dict(week="w11", name="ex_alternatives",
         left=dict(ko=("결과", "compound X가 섬유화를 줄임"), en=("Result", "compound X reduced fibrosis")),
         mid=[dict(ko=("다른 설명 1: 마우스가 아파서", "체중 차이 없음 (Fig. 1b)"), en=("Alternative 1: the mice were ill", "body weight did not differ (Fig. 1b)")),
              dict(ko=("다른 설명 2: 세뇨관 손상이 줄어서", "초기 세뇨관 손상을 측정하지 않음"), en=("Alternative 2: less tubular injury", "early tubular injury was not measured"))],
         right=[R(("배제함", "근거 데이터를 그림 번호와 함께 씀"), ("Ruled out", "give the data with the figure number"), src=[0]),
                R(("열어 둠", "가능성으로 남기고 한계에도 씀"), ("Left open", "keep it as a possibility and list it as a limitation"), src=[1])],
         head=dict(ko=("결과", "다른 설명과 내 데이터", "쓰는 법"), en=("Result", "Alternatives and your data", "How to write it")),
         note=dict(ko="Before는 다른 설명을 따지지 않고 시험하지 않은 기전 하나를 주장함", en="Before claims one untested mechanism without weighing the alternatives.")),
    dict(week="w11", name="ex_timing",
         left=dict(ko=("compound X 투여", "수술 당일부터 시작"), en=("Compound X dosing", "started on the day of surgery")),
         mid=[dict(ko=("이 설계가 보여 주는 것", "섬유화가 생기는 것을 제한함"), en=("What this design shows", "it limits the development of fibrosis"))],
         right=[R(("다음 단계", "UUO 3일 뒤부터 주면 되돌리는지 시험할 수 있음"), ("Next step", "starting 3 days after UUO would test reversal")),
                R(("보여 주지 않는 것", "이미 생긴 섬유화를 되돌림"), ("What it does not show", "it reverses established fibrosis"), no=True)],
         head=dict(ko=("설계", "결론", "한계와 다음 단계"), en=("Design", "Conclusion", "Limitation and next step")),
         note=dict(ko="한계는 이 설계에서 실제로 생기는 것만 씀", en="List only the limitations that this design really has.")),
]

THUMBS = {'ex_conclusion_wet': ['stain'], 'ex_conclusion_dry': ['up'], 'ex_claim_first': ['stain', 'down'], 'ex_new_info_last': ['up'], 'ex_connectives': ['down', 'down', 'same'], 'ex_parallel': ['cells', 'spatial'], 'ex_this': ['down', 'blot'], 'ex_mechanism': ['blot'], 'ex_model_scope': ['down'], 'ex_no_difference': ['same', 'same'], 'ex_accompanied': ['down', 'blot'], 'ex_result_vs_interpretation': ['down'], 'ex_creatinine': ['same'], 'ex_alternatives': ['same', None]}
DRY = {'ex_new_info_last', 'ex_parallel', 'ex_conclusion_dry'}
KEY = {"wet": dict(ko="작은 그림은 모양만 보여 주는 모식도임. 옅은 색은 vehicle, 짙은 색은 compound X",
                   en="The small pictures are schematic. Light is vehicle, dark is compound X."),
       "dry": dict(ko="작은 그림은 모양만 보여 주는 모식도임. 옅은 색은 대조군, 짙은 색은 섬유화 환자(세포 그림에서는 MF2)",
                   en="The small pictures are schematic. Light is controls, dark is patients with fibrosis (MF2 in the cell pictures).")}

LX, LW, MX, MW, RX, RW = 4, 48, 62, 100, 172, 64
TW = 30  # thumbnail width inside the middle column
TOP, MH, RH, GAP = 13, 23, 27, 5
DARK, LIGHT, PALE, EDGE = "2F343B", "A6A9AD", "ECEDEE", "C9CCD1"


def _rng(seed):
    return random.Random(seed).random


def _dots(x, y, w, h, groups, seed):
    """Two groups of dots with a mean line. groups: (n, level 0-1, colour)."""
    r, out = _rng(seed), [f'<line x1="{x:.2f}" y1="{y + h:.2f}" x2="{x + w:.2f}" y2="{y + h:.2f}" stroke="#{EDGE}" stroke-width="0.3"/>']
    for g, (n, level, colour) in enumerate(groups):
        cx = x + w * (0.27 + 0.46 * g)
        cy = y + h * (1 - level)
        out.append(f'<line x1="{cx - 3.6:.2f}" y1="{cy:.2f}" x2="{cx + 3.6:.2f}" y2="{cy:.2f}" stroke="#{colour}" stroke-width="0.5"/>')
        for i in range(n):
            out.append(f'<circle cx="{cx - 3 + 6 * (i + 0.5) / n:.2f}" cy="{cy + (r() - 0.5) * h * 0.34:.2f}" r="0.8" fill="#{colour}"/>')
    return "".join(out)


def _stain(x, y, w, h, seed):
    """Two tissue tiles: many dark streaks (vehicle), few (compound X)."""
    r, out, tw = _rng(seed), [], (w - 2) / 2
    for t, n in enumerate((11, 4)):
        tx = x + t * (tw + 2)
        out.append(f'<rect x="{tx:.2f}" y="{y:.2f}" width="{tw:.2f}" height="{h:.2f}" rx="0.8" fill="#{PALE}" stroke="#{DARK if t else LIGHT}" stroke-width="0.5"/>')
        for i in range(5):
            out.append(f'<circle cx="{tx + 2.2 + r() * (tw - 4.4):.2f}" cy="{y + 2.2 + r() * (h - 4.4):.2f}" r="1.5" fill="#FFFFFF" stroke="#{EDGE}" stroke-width="0.3"/>')
        for i in range(n):
            ax, ay = tx + 1.5 + r() * (tw - 4.5), y + 1.5 + r() * (h - 4)
            out.append(f'<path d="M{ax:.2f},{ay:.2f} q{1 + r():.2f},{r() * 2 - 1:.2f} {2.2 + r():.2f},{r() - 0.5:.2f}" fill="none" stroke="#{DARK}" stroke-width="0.7" stroke-linecap="round"/>')
    return "".join(out)


def _blot(x, y, w, h):
    """Two rows of bands: the top band is fainter in the second lane, the bottom bands are equal."""
    out, lw = [f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.8" fill="#{PALE}"/>'], w * 0.3
    for row, fills in enumerate(((DARK, LIGHT), (DARK, DARK))):
        for lane, fill in enumerate(fills):
            out.append(f'<rect x="{x + w * (0.12 + 0.46 * lane):.2f}" y="{y + h * (0.2 + 0.42 * row):.2f}" width="{lw:.2f}" height="{h * 0.18:.2f}" rx="0.6" fill="#{fill}"/>')
    return "".join(out)


def _cells(x, y, w, h, seed, spatial=False):
    """Dots in four clusters, one dark (MF2). spatial: a grid of spots with some dark."""
    r, out = _rng(seed), []
    if spatial:
        for i in range(8):
            for j in range(5):
                dark = r() < 0.22
                out.append(f'<circle cx="{x + 1.6 + i * (w - 3.2) / 7:.2f}" cy="{y + 1.6 + j * (h - 3.2) / 4:.2f}" r="0.9" fill="#{DARK if dark else EDGE}"/>')
        return "".join(out)
    for (fx, fy), colour in zip(((0.25, 0.3), (0.72, 0.28), (0.3, 0.75), (0.74, 0.72)), (EDGE, LIGHT, EDGE, DARK)):
        for i in range(12):
            out.append(f'<circle cx="{x + w * fx + (r() - 0.5) * 7:.2f}" cy="{y + h * fy + (r() - 0.5) * 5.5:.2f}" r="0.7" fill="#{colour}"/>')
    return "".join(out)


def thumb(kind, x, y, w, h, seed, dry):
    a, b = (6, 8) if dry else (6, 6)
    if kind == "down":
        return _dots(x, y, w, h, [(a, 0.78, LIGHT), (b, 0.36, DARK)], seed)
    if kind == "up":
        return _dots(x, y, w, h, [(a, 0.22, LIGHT), (b, 0.72, DARK)], seed)
    if kind == "same":
        return _dots(x, y, w, h, [(a, 0.55, LIGHT), (b, 0.55, DARK)], seed)
    if kind == "stain":
        return _stain(x, y, w, h, seed)
    if kind == "blot":
        return _blot(x, y, w, h)
    return _cells(x, y, w, h, seed, spatial=(kind == "spatial"))


def draw(f, lang):
    head = f.get("head", HEAD)[lang]
    mids, rights = f["mid"], f["right"]
    thumbs = THUMBS.get(f["name"], [None] * len(mids))
    dry = f["name"] in DRY
    body = max(len(mids) * MH + (len(mids) - 1) * GAP, len(rights) * RH + (len(rights) - 1) * GAP, 30)
    key = any(thumbs)
    h = TOP + body + (20 if key else 14)
    s = scene(h=h, alt=f"{f['left'][lang][0]}: {rights[0][lang][1]}", budget=14)
    for x, w, t in ((LX, LW, head[0]), (MX, MW, head[1]), (RX, RW, head[2])):
        s.text(x, 4.5, w, 6, t, bold=True, name_pt=10.5)
    cy = TOP + body / 2
    left = s.box(LX, cy - 15, LW, 30, f["left"][lang][0], sub=f["left"][lang][1], style="soft", name_pt=11)

    def col(items, bh):
        total = len(items) * bh + (len(items) - 1) * GAP
        return [cy - total / 2 + i * (bh + GAP) for i in range(len(items))]

    mb, extra = [], []
    for k, (m, y) in enumerate(zip(mids, col(mids, MH))):
        tw = TW if thumbs[k] else 0
        mb.append(s.box(MX, y, MW, MH, "", align="left"))
        s.text(MX + 3, y, MW - tw - 6, MH, m[lang][0], sub=m[lang][1], bold=True, name_pt=10.5, valign="middle")
        if thumbs[k]:
            extra.append(thumb(thumbs[k], MX + MW - tw - 1.5, y + 3, tw - 1.5, MH - 6, len(f["name"]) + k, dry))
        s.link(left, mb[-1])
    for r, y in zip(rights, col(rights, RH)):
        no = r["no"]
        b = s.box(RX + (9 if no else 0), y, RW - (9 if no else 0), RH, r[lang][0], sub=r[lang][1],
                  style="plain" if no else "primary", align="left", name_pt=10.5)
        if no:
            extra.append(icon("ban", RX, y + RH / 2 - 3.5, 7, "E5484D"))
            continue
        for i in (r["src"] if r["src"] is not None else range(len(mb))):
            s.link(mb[i], b)
    s.text(LX, h - (16 if key else 10), 232, 6, f"{NOTE[lang]}. {f['note'][lang]}", name_pt=9.5, color="muted")
    if key:
        s.text(LX, h - 10, 232, 6, KEY["dry" if dry else "wet"][lang], name_pt=9.5, color="muted")
    return save(s, f["week"], f["name"] + ("" if lang == "ko" else ".en"), extra)


if __name__ == "__main__":
    for f in FIGS:
        for lang in ("ko", "en"):
            draw(f, lang)
