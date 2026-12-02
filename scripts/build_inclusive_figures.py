"""Generate updated Figure 2 and Figure 3 previews from REVIEWED_RECORDS_312.json (0 UNCLEAR)."""
import json
from collections import Counter
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
OUT = BASE / 'figures'
OUT.mkdir(exist_ok=True)

recs = json.loads((BASE / 'REVIEWED_RECORDS_312.json').read_text())
N = len(recs)
assert N == 312

TEAL = '#1A6576'
MUTED = '#5B8A96'
TEXT = '#111827'

plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'axes.edgecolor': 'none',
    'figure.facecolor': 'white',
    'axes.facecolor': 'white',
})

def draw_panels(panels, out_stem, figsize, left_margin=0.45):
    """panels: list of (title, [(label, count, denom, color), ...])"""
    ratios = [len(rows) + 1.2 for _, rows in panels]
    fig, axes = plt.subplots(
        len(panels), 1,
        figsize=figsize,
        gridspec_kw={'height_ratios': ratios, 'hspace': 0.52},
    )
    if len(panels) == 1:
        axes = [axes]

    # Exact x coordinate in axes fraction corresponding to left edge of figure (x=0.04)
    # axes spans [left_margin, 0.94], width = 0.94 - left_margin
    ax_width = 0.94 - left_margin
    left_ax_x = -(left_margin - 0.04) / ax_width

    for ax, (title, rows) in zip(axes, panels):
        labels = [r[0] for r in rows][::-1]
        counts = [r[1] for r in rows][::-1]
        denoms = [r[2] for r in rows][::-1]
        colors = [r[3] for r in rows][::-1]
        pcts = [c / d * 100.0 for c, d in zip(counts, denoms)]
        max_p = max(pcts) if pcts else 100.0

        y = list(range(len(labels)))
        bars = ax.barh(y, pcts, height=0.56, color=colors, edgecolor='none')

        ax.set_xlim(0, max_p * 1.28)
        ax.set_ylim(-0.6, len(labels) - 0.35)
        ax.set_yticks([])
        ax.tick_params(axis='x', bottom=False, labelbottom=False)
        for sp in ax.spines.values():
            sp.set_visible(False)

        # Left-aligned panel title
        ax.text(
            left_ax_x, 1.07, title,
            transform=ax.transAxes,
            ha='left', va='bottom',
            fontsize=13, fontweight='bold', color=TEXT,
        )

        # Left-aligned row labels at the exact same left margin
        for yi, lbl in zip(y, labels):
            ax.text(
                left_ax_x, yi, lbl,
                transform=ax.get_yaxis_transform(),
                ha='left', va='center',
                fontsize=11.5, color=TEXT,
            )

        for bar, c, p in zip(bars, counts, pcts):
            ax.text(
                bar.get_width() + max_p * 0.022,
                bar.get_y() + bar.get_height() / 2.0,
                f'{c} ({p:.1f}%)',
                va='center', ha='left',
                fontsize=11, color=TEXT,
            )

    fig.subplots_adjust(left=left_margin, right=0.94, top=0.93, bottom=0.03)
    for ext in ('png', 'pdf'):
        fig.savefig(OUT / f'{out_stem}.{ext}', dpi=300)
    plt.close(fig)

# --- Compute Figure 2 data ---
rep = [r for r in recs if r['fields']['11']['value'] != 'BOUNDED_EXPOSURE']
N_rep = len(rep)
c11 = Counter(r['fields']['11']['value'] for r in rep)
fig2_a = [
    ('Objective interaction or engagement', c11['OBJECTIVE_USE'], N_rep, TEAL),
    ('Use measured, method unspecified', c11['USE_MEASURED_METHOD_UNSPECIFIED'], N_rep, TEAL),
    ('Self-reported use', c11['SELF_REPORTED_USE'], N_rep, TEAL),
    ('Delivery only', c11['DELIVERY_ONLY'], N_rep, TEAL),
    ('Use measurement not reported', c11['NOT_REPORTED'], N_rep, MUTED),
]

hw_task_only = sum(1 for r in recs if r['fields']['task_work']['value'] == 'PRESENT' and r['fields']['specific_review']['value'] != 'PRESENT')
hw_spec_only = sum(1 for r in recs if r['fields']['task_work']['value'] != 'PRESENT' and r['fields']['specific_review']['value'] == 'PRESENT')
hw_both = sum(1 for r in recs if r['fields']['task_work']['value'] == 'PRESENT' and r['fields']['specific_review']['value'] == 'PRESENT')
hw_none = N - hw_task_only - hw_spec_only - hw_both
fig2_b = [
    ('Task-level time, effort, or efficiency only', hw_task_only, N, TEAL),
    ('Specific AI review, editing, or acceptance only', hw_spec_only, N, TEAL),
    ('Both task-level and specific AI review', hw_both, N, TEAL),
    ('Neither explicitly specified', hw_none, N, MUTED),
]

c9 = Counter(r['fields']['9']['value'] for r in recs)
fig2_c = [
    ('Patient health and an earlier stage', c9['HEALTH_AND_DISTINCT_EARLIER_STAGE'], N, TEAL),
    ('Human response only', c9['HUMAN_RESPONSE_ONLY'], N, TEAL),
    ('Multiple stages without patient health', c9['MULTIPLE_STAGES_WITHOUT_HEALTH'], N, TEAL),
    ('Patient health only', c9['HEALTH_ONLY'], N, TEAL),
    ('Clinical action only', c9['ACTION_ONLY'], N, TEAL),
    ('Model output only', c9['OUTPUT_ONLY'], N, TEAL),
    ('Feasibility or process only', c9['NO_QUALIFYING_OUTCOME'], N, MUTED),
]

draw_panels(
    [
        (f'A  Planned use measurement in non-bounded trials (n={N_rep})', fig2_a),
        (f'B  Planned human-work measurement across all trials (n={N})', fig2_b),
        (f'C  Outcome stages specified in the same trial (n={N})', fig2_c),
    ],
    'figure_2_inclusive_312',
    figsize=(11.5, 10.5),
    left_margin=0.46,
)

# --- Compute Figure 3 data ---
ev_trials = [r for r in recs if r['fields']['13']['state'] == 'IDENTIFIED']
N_ev = len(ev_trials)
ev_cats = Counter()
for r in ev_trials:
    for m in r['fields']['13']['members']:
        ev_cats[m] += 1

fig3_a = [
    ('Incorrect or unusable model output', ev_cats['OUTPUT_ERROR_UNUSABLE'], N, TEAL),
    ('Clinical decision or action error', ev_cats['CLINICAL_ACTION_ERROR'], N, TEAL),
    ('Service-period general AE (type unspecified)', ev_cats['SAFETY_TYPE_UNSPECIFIED'], N, MUTED),
    ('Error detection or correction in human review', ev_cats['HUMAN_INTERCEPTION'], N, TEAL),
    ('Patient harm related to intervention', ev_cats['PATIENT_HARM'], N, TEAL),
    ('Bias or fairness', ev_cats['BIAS_FAIRNESS'], N, TEAL),
    ('Technical or operational problem', ev_cats['TECHNICAL_DISRUPTION'], N, TEAL),
    ('Privacy or data security event', ev_cats['PRIVACY_DATA_SECURITY'], N, TEAL),
]

def_ok = sum(1 for r in ev_trials if r['fields']['15']['value'] in {'EXPLICIT', 'PARTIAL'})
tim_ok = sum(1 for r in ev_trials if r['fields']['19']['value'] == 'YES')
det_ok = sum(1 for r in ev_trials if r['fields']['16']['state'] == 'IDENTIFIED')
den_ok = sum(1 for r in ev_trials if r['fields']['20']['value'] in {'EXPLICIT', 'DERIVABLE'})
sev_ok = sum(1 for r in ev_trials if r['fields']['17']['value'] == 'YES')
five_comp = sum(any(e['complete_five_elements'] for e in r['events']) for r in ev_trials)

fig3_b = [
    ('Event definition (explicit or partial)', def_ok, N_ev, TEAL),
    ('Observation timing', tim_ok, N_ev, TEAL),
    ('Detection method', det_ok, N_ev, TEAL),
    ('Event denominator (explicit or derivable)', den_ok, N_ev, TEAL),
    ('Clinical-severity information', sev_ok, N_ev, TEAL),
    ('All five elements complete (≥1 event)', five_comp, N_ev, MUTED),
]

draw_panels(
    [
        (f'A  Planned intervention-related event categories (n={N}; overlapping)', fig3_a),
        (f'B  Reporting elements specified among trials with an event measure (n={N_ev})', fig3_b),
    ],
    'figure_3_inclusive_312',
    figsize=(11.5, 9.2),
    left_margin=0.46,
)

print('Polished figures generated! five_comp =', five_comp)
