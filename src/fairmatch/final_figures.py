"""Render readable publication summaries from saved Phase 8B tables only."""
from .final_experiments import ROOT, read
import statistics
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def main():
    folder=ROOT/'results/final/phase8b'
    utility=read(folder/'utility_macro.csv');fair=read(folder/'fairness_per_job.csv')
    points={}
    for r in utility:
        gap=statistics.mean(float(x['absolute_selection_rate_gap']) for x in fair if x['mode']==r['mode'] and x['policy']==r['policy'] and x['k']=='10')
        points.setdefault((round(gap,12),round(float(r['ndcg_at_10']),12)),[]).append(r)
    fig,ax=plt.subplots(figsize=(10,6))
    for (x,y),rows in points.items():
        label=('Lexical' if rows[0]['mode']=='lexical' else 'Semantic + all hybrid profiles')+' / '+rows[0]['policy']
        ax.scatter(x,y,s=60,label=label)
    ax.set(xlabel='Full-population mean absolute selection-rate gap @10',ylabel='Mean pooled nDCG@10',title='Exploratory group disparity versus pooled utility')
    ax.legend(loc='center left',bbox_to_anchor=(1,0.5),fontsize=8)
    fig.tight_layout()
    for ext in ('png','svg','pdf'): fig.savefig(folder/f'tradeoffs_grouped.{ext}',dpi=300,bbox_inches='tight')
    plt.close(fig)
    lines=['# Aggregate results — expanded 238-pair judged pool','', '| Configuration | P@5 | P@10 | Pooled R@5 | Pooled R@10 | MRR | nDCG@5 | nDCG@10 |','|---|---:|---:|---:|---:|---:|---:|---:|']
    for r in utility:
        columns=('precision_at_5','precision_at_10','pooled_recall_at_5','pooled_recall_at_10','reciprocal_rank','ndcg_at_5','ndcg_at_10')
        lines.append('| '+r['mode']+' / '+r['policy']+' | '+' | '.join(f'{float(r[k]):.6f}' for k in columns)+' |')
    (folder/'RESULTS_TABLE.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')

if __name__=='__main__': main()
