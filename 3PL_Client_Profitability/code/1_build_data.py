import numpy as np, pandas as pd
rng=np.random.default_rng(42)
months=pd.period_range('2026-01','2026-12',freq='M')
# client profiles: name, category, orders/mo, units/order, pallets, return rate, kitting share, avg ship cost, billed markup
clients=[
("Brightwell Beauty","Beauty / DTC",3800,1.8,120,0.04,0.05,7.2,0.10),
("Northpeak Outdoor","Outdoor gear",2100,1.4,310,0.09,0.00,11.8,0.08),
("Luma Home","Home decor",1500,1.3,420,0.07,0.00,14.5,0.06),
("Fitcore Supplements","Supplements",5200,2.1,95,0.02,0.10,6.1,0.11),
("Urban Thread","Apparel",4600,1.6,180,0.28,0.00,6.8,0.07),
("Petal & Co","Gift boxes",900,4.5,60,0.03,0.85,8.9,0.06),
("Kiddo Toys","Toys",1700,1.5,260,0.06,0.00,9.4,0.08),
("Volt Gadgets","Electronics",1200,1.2,75,0.11,0.00,10.2,0.09),
("GreenLeaf Tea","Food & drink",2600,2.4,70,0.01,0.20,6.5,0.1),
("Summit Bikes Parts","Spare parts",400,1.1,380,0.05,0.00,16.0,0.05),
("Glow Skincare","Beauty / DTC",3100,1.9,85,0.05,0.30,7.0,0.1),
("Stride Footwear","Footwear",2300,1.2,210,0.24,0.00,9.1,0.07),
]
# rate card (what the 3PL bills)
RATE={'pick_order':2.75,'pick_extra_unit':0.45,'storage_pallet':22.0,'return':3.50,'kitting_order':1.25,'acct_fee':250}
# cost assumptions (what it really costs)
SURCH={'Summit Bikes Parts':0.20,'Luma Home':0.11,'Northpeak Outdoor':0.05}
ACCT={'Urban Thread':30,'Petal & Co':26,'Summit Bikes Parts':16,'Stride Footwear':18}
COST={'labour_hr':19.0,'pick_min_order':2.6,'pick_min_unit':0.35,'return_min':30.0,'kit_min':15.0,'storage_pallet':19.5,'pack_mat':0.62,'acct_hours':10}
rows=[]
for c in clients:
    name,cat,o,u,p,rr,kit,ship,mk=c
    for i,m in enumerate(months):
        season=1+0.35*np.exp(-((i-10.5)**2)/2)   # Nov-Dec peak
        orders=int(o*season*rng.normal(1,0.06)); units=round(orders*u*rng.normal(1,0.03))
        pallets=int(p*rng.normal(1,0.05)*(1.1 if i>=9 else 1)); returns=int(orders*rr*rng.normal(1,0.08))
        kitted=int(orders*kit); shipcost=orders*ship*rng.normal(1,0.04)
        rows.append(dict(month=str(m),client=name,category=cat,orders=orders,units=units,pallets=pallets,returns=returns,kitted_orders=kitted,carrier_cost=round(shipcost,2),ship_markup=mk))
act=pd.DataFrame(rows)
def pnl(df):
    d=df.copy()
    d['rev_pickpack']=d.orders*RATE['pick_order']+(d.units-d.orders).clip(lower=0)*RATE['pick_extra_unit']
    d['rev_storage']=d.pallets*RATE['storage_pallet']
    d['rev_returns']=d.returns*RATE['return']
    d['rev_kitting']=d.kitted_orders*RATE['kitting_order']
    d['rev_shipping']=d.carrier_cost*(1+d.ship_markup)
    d['rev_account']=RATE['acct_fee']
    d['revenue']=d[[c for c in d if c.startswith('rev_')]].sum(axis=1)
    lab=COST['labour_hr']/60
    d['cost_pickpack']=(d.orders*COST['pick_min_order']+(d.units-d.orders).clip(lower=0)*COST['pick_min_unit'])*lab+d.orders*COST['pack_mat']
    d['cost_storage']=d.pallets*COST['storage_pallet']
    d['cost_returns']=d.returns*COST['return_min']*lab
    d['cost_kitting']=d.kitted_orders*COST['kit_min']*lab
    d['cost_shipping']=d.carrier_cost*(1+d.client.map(SURCH).fillna(0.01))
    d['cost_account']=d.client.map(ACCT).fillna(COST['acct_hours'])*COST['labour_hr']*1.6
    d['cost']=d[[c for c in d if c.startswith('cost_') and c!='cost']].sum(axis=1)
    d['contribution']=d.revenue-d.cost
    return d
full=pnl(act)
cl=full.groupby(['client','category'],as_index=False).sum(numeric_only=True)
cl['margin_pct']=cl.contribution/cl.revenue
cl=cl.sort_values('contribution',ascending=False)
tot=cl[['revenue','cost','contribution']].sum()
print(cl[['client','revenue','contribution','margin_pct']].round(2).to_string())
print(tot, tot.contribution/tot.revenue)
act.to_csv('sample_3pl_activity_2026.csv',index=False)
full.to_pickle('full.pkl'); cl.to_pickle('cl.pkl')
import json; json.dump(dict(RATE=RATE,COST=COST,SURCH=SURCH,ACCT=ACCT),open('assump.json','w'))
