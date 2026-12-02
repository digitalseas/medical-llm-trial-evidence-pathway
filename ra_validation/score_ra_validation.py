"""Score 2-RA blinded validation sheets: raw inter-RA kappa + Human Consensus vs Pipeline kappa.

Usage:
  1) After RA1 and RA2 submit completed CSVs:
     python3 score_ra_validation.py --inter-ra
     -> Prints raw RA1 vs RA2 % agreement & Cohen's kappa, and writes RA_DISAGREEMENTS_FOR_CONSENSUS.csv
        plus HUMAN_CONSENSUS_SHEET.csv (pre-filled where RA1 == RA2, blank where RA1 != RA2).
  2) After RA1 + RA2 (+ senior tie-breaker) fill blanks in HUMAN_CONSENSUS_SHEET.csv:
     python3 score_ra_validation.py --vs-pipeline
     -> Prints Human Reference vs Pipeline % agreement & Cohen's kappa, and writes
        HUMAN_VS_PIPELINE_DISCREPANCIES.csv for Supplementary Table S5 audit.
"""
import argparse, csv, json
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
COLS = [
    ('F8_Evaluation_Setting_Joint', 'Pipeline_F8'),
    ('F4_Intended_Unit', 'Pipeline_F4'),
    ('F10_Model_Identification', 'Pipeline_F10'),
    ('F11_Use_or_Exposure', 'Pipeline_F11'),
    ('Task_Work', 'Pipeline_Task_Work'),
    ('Specific_AI_Review', 'Pipeline_Specific_Review'),
    ('F13_Event_Prespecified', 'Pipeline_F13_State'),
    ('F17_Clinical_Severity', 'Pipeline_F17'),
]

def load_csv(path):
    with path.open('r', encoding='utf-8-sig') as f:
        return {r['Case_ID']: {k: v.strip() for k, v in r.items()} for r in csv.DictReader(f)}

def cohen_kappa(a_list, b_list):
    n = len(a_list)
    if n == 0:
        return 0.0, 0.0
    agree = sum(x == y for x, y in zip(a_list, b_list))
    po = agree / n
    ca, cb = Counter(a_list), Counter(b_list)
    pe = sum((ca[k] / n) * (cb[k] / n) for k in set(ca) | set(cb))
    kappa = 1.0 if pe == 1.0 else (po - pe) / (1.0 - pe)
    return po * 100.0, kappa

def run_inter_ra():
    ra1 = load_csv(BASE / 'RA1_BLINDED_CODING_SHEET.csv')
    ra2 = load_csv(BASE / 'RA2_BLINDED_CODING_SHEET.csv')
    cids = sorted(ra1.keys())
    print('=== RAW INTER-RA RELIABILITY (BEFORE RECONCILIATION) ===')
    disagreements = []
    consensus_rows = []
    for col, _ in COLS:
        a = [ra1[c][col] for c in cids]
        b = [ra2[c][col] for c in cids]
        pct, kap = cohen_kappa(a, b)
        print(f'  {col:30s}: {pct:5.1f}% agreement | Cohen kappa = {kap:.3f}')
        for c in cids:
            if ra1[c][col] != ra2[c][col]:
                disagreements.append({
                    'Case_ID': c, 'NCT_ID': ra1[c]['NCT_ID'], 'Construct': col,
                    'RA1': ra1[c][col], 'RA2': ra2[c][col], 'Consensus_Label': '', 'TieBreaker_Note': ''
                })
    for c in cids:
        row = {'Case_ID': c, 'NCT_ID': ra1[c]['NCT_ID'], 'Brief_Title': ra1[c]['Brief_Title']}
        for col, _ in COLS:
            row[col] = ra1[c][col] if ra1[c][col] == ra2[c][col] else ''
        consensus_rows.append(row)

    with (BASE / 'RA_DISAGREEMENTS_FOR_CONSENSUS.csv').open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=['Case_ID','NCT_ID','Construct','RA1','RA2','Consensus_Label','TieBreaker_Note'])
        w.writeheader(); w.writerows(disagreements)
    with (BASE / 'HUMAN_CONSENSUS_SHEET.csv').open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=['Case_ID','NCT_ID','Brief_Title'] + [c for c, _ in COLS])
        w.writeheader(); w.writerows(consensus_rows)
    print(f'\nTotal cell disagreements (RA1 != RA2): {len(disagreements)} / {len(cids)*len(COLS)}')
    print('Wrote RA_DISAGREEMENTS_FOR_CONSENSUS.csv and pre-filled HUMAN_CONSENSUS_SHEET.csv')

def run_vs_pipeline():
    hum = load_csv(BASE / 'HUMAN_CONSENSUS_SHEET.csv')
    key = {r['Case_ID']: r for r in json.loads((BASE / 'PI_ONLY_ANSWER_KEY_AND_STRATA.json').read_text())}
    cids = sorted(key.keys())
    print('=== HUMAN CONSENSUS REFERENCE VS. FINALIZED PIPELINE ===')
    diffs = []
    for col, pcol in COLS:
        h = [hum[c][col] for c in cids]
        p = [key[c][pcol] for c in cids]
        assert all(h), f'Blank consensus value found in {col}; complete HUMAN_CONSENSUS_SHEET.csv first.'
        pct, kap = cohen_kappa(h, p)
        print(f'  {col:30s}: {pct:5.1f}% agreement | Cohen kappa = {kap:.3f}')
        for c in cids:
            if hum[c][col] != key[c][pcol]:
                diffs.append({
                    'Case_ID': c, 'NCT_ID': key[c]['NCT_ID'], 'Construct': col,
                    'Human_Ref': hum[c][col], 'Pipeline': key[c][pcol],
                    'Discrepancy_Bucket (Pipeline_Error / Human_Omission / Borderline)': '',
                    'Resolution_Note': ''
                })
    with (BASE / 'HUMAN_VS_PIPELINE_DISCREPANCIES.csv').open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=['Case_ID','NCT_ID','Construct','Human_Ref','Pipeline','Discrepancy_Bucket (Pipeline_Error / Human_Omission / Borderline)','Resolution_Note'])
        w.writeheader(); w.writerows(diffs)
    print(f'\nTotal Human vs. Pipeline discrepancies: {len(diffs)} / {len(cids)*len(COLS)}')
    print('Wrote HUMAN_VS_PIPELINE_DISCREPANCIES.csv (ready for Supplementary Table S5).')

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--inter-ra', action='store_true')
    ap.add_argument('--vs-pipeline', action='store_true')
    args = ap.parse_args()
    if args.inter_ra: run_inter_ra()
    if args.vs_pipeline: run_vs_pipeline()
    if not (args.inter_ra or args.vs_pipeline): ap.print_help()
EOF