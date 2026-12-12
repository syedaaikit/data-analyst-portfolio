import pandas as pd, numpy as np, json, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
cl=pd.read_pickle('cl.pkl'); full=pd.read_pickle('full.pkl'); A=json.load(open('assump.json'))
lab=A['COST']['labour_hr']/60
cost_ret=A['COST']['return_min']*lab; cost_kit=A['COST']['kit_min']*lab
tot_rev=cl.revenue.sum(); tot_con=cl.contribution.sum()
# whale curve
w=cl.sort_values('contribution',ascending=False).reset_index(drop=True)
w['cum']=w.contribution.cumsum()/tot_con*100
peak=w.cum.max()
# fixes impact (targeted, conservative: only where a client is under-recovering)
f=full.copy()
new_ret=round(cost_ret,2); new_kit=5.50
ret_cl=['Urban Thread','Stride Footwear']; kit_cl=['Petal & Co']; sur_cl=['Summit Bikes Parts','Luma Home']
uplift_ret=(f[f.client.isin(ret_cl)].returns*(new_ret-A['RATE']['return'])).sum()
uplift_kit=(f[f.client.isin(kit_cl)].kitted_orders*(new_kit-A['RATE']['kitting_order'])).sum()
uplift_sur=sum((f[f.client==k].carrier_cost*A['SURCH'][k]).sum() for k in sur_cl)
uplift_acct=0.0
fixes=dict(ret=uplift_ret,kit=uplift_kit,sur=uplift_sur,acct=uplift_acct)
new_con=tot_con+sum(fixes.values())
stats=dict(tot_rev=tot_rev,tot_con=tot_con,margin=tot_con/tot_rev,peak=peak,new_con=new_con,new_margin=new_con/(tot_rev+sum(fixes.values())),cost_ret=cost_ret,cost_kit=cost_kit,new_ret=new_ret,new_kit=new_kit,**fixes)
ut=cl[cl.client=='Urban Thread'].iloc[0]; pc=cl[cl.client=='Petal & Co'].iloc[0]; sb=cl[cl.client=='Summit Bikes Parts'].iloc[0]
rank_rev=cl.sort_values('revenue',ascending=False).client.tolist().index('Urban Thread')+1
stats.update(ut_rev=ut.revenue,ut_con=ut.contribution,ut_share_rev=ut.revenue/tot_rev,ut_share_con=ut.contribution/tot_con,ut_rank=rank_rev,
 pc_con=pc.contribution,sb_con=sb.contribution,sb_margin=sb.margin_pct,
 ut_ret_rate=ut.returns/ut.orders,avg_ret_rate=(cl.returns.sum()-ut.returns)/(cl.orders.sum()-ut.orders))
json.dump({k:float(v) if not isinstance(v,str) else v for k,v in stats.items()},open('stats.json','w'),indent=1)
for k,v in stats.items(): print(k, round(v,3) if isinstance(v,float) else v)
# charts
NAVY='#1f3b5c'; RED='#c0392b'; GRAY='#9aa5b1'
c1=cl.sort_values('revenue',ascending=False)
fig,ax=plt.subplots(figsize=(7.2,3.0),dpi=200)
x=np.arange(len(c1)); wdt=0.4
ax.bar(x-wdt/2,c1.revenue/tot_rev*100,wdt,color=GRAY,label='Share of revenue')
ax.bar(x+wdt/2,c1.contribution/tot_con*100,wdt,color=[RED if v<0.05*r else NAVY for v,r in zip(c1.contribution,c1.revenue)],label='Share of profit')
ax.axhline(0,color='#333',lw=.6)
ax.set_xticks(x); ax.set_xticklabels([n.split()[0] for n in c1.client],rotation=40,ha='right',fontsize=7)
ax.set_ylabel('% of 3PL total',fontsize=8); ax.tick_params(axis='y',labelsize=7)
i=c1.client.tolist().index('Urban Thread')
ax.annotate(f"Urban Thread: {stats['ut_share_rev']*100:.1f}% of revenue,\nonly {stats['ut_share_con']*100:.1f}% of profit",xy=(i+wdt/2,stats['ut_share_con']*100),xytext=(i+1.6,22),fontsize=7.5,arrowprops=dict(arrowstyle='-',color='#555',lw=.7))
ax.legend(fontsize=7,frameon=False,loc='upper right'); ax.spines[['top','right']].set_visible(False)
ax.set_title('Clients ranked by revenue: big accounts are not always profitable ones',fontsize=9,loc='left',color='#222')
plt.tight_layout(); plt.savefig('share.png'); plt.close()
c2=cl.sort_values('margin_pct')
fig,ax=plt.subplots(figsize=(7.2,3.2),dpi=200)
cols=[RED if m<0.05 else NAVY for m in c2.margin_pct]
ax.barh(c2.client,c2.margin_pct*100,color=cols)
for i,(m,r) in enumerate(zip(c2.margin_pct,c2.revenue)):
    ax.text(max(m*100,0)+0.3,i,f'{m*100:.1f}%  (rev ${r/1000:,.0f}k)',va='center',ha='left',fontsize=6.8)
ax.axvline(stats['margin']*100,color=GRAY,ls='--',lw=1); ax.text(stats['margin']*100+.2,-0.9,f'Average {stats["margin"]*100:.1f}%',fontsize=7,color='#555')
ax.set_xlabel('Contribution margin (% of client revenue)',fontsize=8); ax.tick_params(labelsize=7)
ax.set_xlim(-8,c2.margin_pct.max()*100+9); ax.set_ylim(-1.4,len(c2)-0.5); ax.spines[['top','right']].set_visible(False)
ax.set_title('Margin by client, 2026 (red = under 5%)',fontsize=9,loc='left',color='#222')
plt.tight_layout(); plt.savefig('margin.png'); plt.close()
