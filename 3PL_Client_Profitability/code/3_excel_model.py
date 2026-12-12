import pandas as pd, json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
A=json.load(open('assump.json')); cl=pd.read_pickle('cl.pkl').sort_values('revenue',ascending=False); act=pd.read_csv('sample_3pl_activity_2026.csv')
F=Font(name='Arial',size=10); B=Font(name='Arial',size=10,bold=True); HF=PatternFill('solid',fgColor='DDE4EC'); BLUE=Font(name='Arial',size=10,color='0000FF')
wb=Workbook(); ws=wb.active; ws.title='Read me'
for i,t in enumerate(["Metric Mind Analytics - Sample Client Profitability Model (synthetic data)","",
 "Sample 3PL Co. is fictional. All numbers are generated to show how a client-profitability pilot works.",
 "Sheets: Client P&L (summary, formulas), Assumptions (rate card and cost drivers, blue = inputs), Activity (monthly volumes by client).",
 "Contribution = revenue billed minus direct costs. Overheads (rent, management) are not allocated.",
 "Contact: Aaikit Haider, aaikithaider@gmail.com"],1):
    ws.cell(i,1,t).font=B if i==1 else F
ws.column_dimensions['A'].width=110
a=wb.create_sheet('Assumptions'); a.append(['Rate card (billed to clients)','Value']); 
for k,v in A['RATE'].items(): a.append([k.replace('_',' '),v])
a.append([]); a.append(['Cost drivers (3PL internal)','Value'])
for k,v in A['COST'].items(): a.append([k.replace('_',' '),v])
a.append([]); a.append(['Unbilled carrier surcharge (% of carrier cost)','Value'])
for k,v in A['SURCH'].items(): a.append([k,v])
a.append(['All other clients',0.01])
for r in a.iter_rows():
    for c in r:
        c.font=F
        if c.column==2 and isinstance(c.value,(int,float)): c.font=BLUE
for r in (1,9,19): 
    for c in a[r]: c.font=B; c.fill=HF
a.column_dimensions['A'].width=46; a.column_dimensions['B'].width=12
p=wb.create_sheet('Client P&L',1)
cols=['Client','Category','Orders','Returns','Return rate','Revenue ($)','Direct cost ($)','Contribution ($)','Margin','Share of revenue','Share of profit']
p.append(cols); n=len(cl)
for i,(_,r) in enumerate(cl.iterrows(),2):
    p.append([r.client,r.category,int(r.orders),int(r.returns),f'=D{i}/C{i}',round(r.revenue,2),round(r.cost,2),f'=F{i}-G{i}',f'=H{i}/F{i}',f'=F{i}/F${n+2}',f'=H{i}/H${n+2}'])
t=n+2
p.append(['Total','',f'=SUM(C2:C{t-1})',f'=SUM(D2:D{t-1})',f'=D{t}/C{t}',f'=SUM(F2:F{t-1})',f'=SUM(G2:G{t-1})',f'=SUM(H2:H{t-1})',f'=H{t}/F{t}','',''])
for row in p.iter_rows():
    for c in row:
        c.font=B if row[0].row in (1,t) else F
        if c.column in (3,4): c.number_format='#,##0'
        if c.column in (6,7,8): c.number_format='$#,##0;($#,##0);-'
        if c.column in (5,9,10,11): c.number_format='0.0%'
for c in p[1]: c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical='center')
for i,w in enumerate([22,16,10,10,11,14,14,15,9,11,11],1): p.column_dimensions[get_column_letter(i)].width=w
p.freeze_panes='B2'
v=wb.create_sheet('Activity'); v.append(list(act.columns))
for r in act.itertuples(index=False): v.append(list(r))
for c in v[1]: c.font=B; c.fill=HF
for row in v.iter_rows(min_row=2):
    for c in row: c.font=F
for i in range(1,len(act.columns)+1): v.column_dimensions[get_column_letter(i)].width=16
v.freeze_panes='A2'
wb.save('Metric_Mind_Sample_Client_Profitability_Model.xlsx')
