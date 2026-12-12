import json
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,Table,TableStyle,PageBreak
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
S=json.load(open('stats.json'))
NAVY=colors.HexColor('#1f3b5c'); RED=colors.HexColor('#c0392b'); LG=colors.HexColor('#eef2f6')
ss=getSampleStyleSheet()
h1=ParagraphStyle('h1',parent=ss['Title'],fontSize=17,leading=21,alignment=0,textColor=NAVY,spaceAfter=2)
sub=ParagraphStyle('sub',parent=ss['Normal'],fontSize=9,leading=12,textColor=colors.HexColor('#555'))
h2=ParagraphStyle('h2',parent=ss['Heading2'],fontSize=11.5,leading=14,textColor=NAVY,spaceBefore=6,spaceAfter=3)
body=ParagraphStyle('b',parent=ss['Normal'],fontSize=9.4,leading=12.6)
small=ParagraphStyle('s',parent=body,fontSize=7.6,leading=10,textColor=colors.HexColor('#666'))
kpiv=ParagraphStyle('kv',parent=body,fontSize=15,leading=18,textColor=NAVY,alignment=1)
kpil=ParagraphStyle('kl',parent=body,fontSize=7.6,leading=9.5,alignment=1,textColor=colors.HexColor('#444'))
def m(x): return ("-" if x<0 else "")+(f"${abs(x)/1e6:.2f}M" if abs(x)>=1e6 else f"${abs(x)/1e3:,.0f}k")
def foot(c,d):
    c.saveState(); c.setFont('Helvetica',7); c.setFillColor(colors.HexColor('#777'))
    c.drawString(18*mm,10*mm,"SAMPLE REPORT - synthetic data for a fictional 3PL. Built by Metric Mind Analytics to show the deliverable format.")
    c.drawRightString(192*mm,10*mm,f"Page {d.page}"); c.restoreState()
doc=SimpleDocTemplate('Metric_Mind_Sample_Client_Profitability_Report.pdf',pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=14*mm,bottomMargin=16*mm,title='Client Profitability Report (Sample)',author='Metric Mind Analytics')
st=[]
st.append(Paragraph("Client Profitability Report: Sample 3PL Co.",h1))
st.append(Paragraph("Metric Mind Analytics &nbsp;|&nbsp; 12 clients, Jan-Dec 2026 &nbsp;|&nbsp; <b>Sample built on synthetic data</b> to show what a pilot delivers",sub))
st.append(Spacer(1,6))
fix_total=S['ret']+S['kit']+S['sur']
k=[[Paragraph(m(S['tot_rev']),kpiv),Paragraph(f"{m(S['tot_con'])} ({S['margin']*100:.1f}%)",kpiv),Paragraph("5 of 12",kpiv),Paragraph(f"+{m(fix_total)}",kpiv)],
   [Paragraph("Revenue billed",kpil),Paragraph("Contribution after direct costs",kpil),Paragraph("Clients earning under 5% margin",kpil),Paragraph("Yearly profit recoverable with 3 pricing fixes",kpil)]]
t=Table(k,colWidths=[43.5*mm]*4); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),LG),('BOX',(0,0),(-1,-1),0.3,colors.white),('INNERGRID',(0,0),(-1,-1),2,colors.white),('TOPPADDING',(0,0),(-1,0),7),('BOTTOMPADDING',(0,1),(-1,1),7)]))
st.append(t); st.append(Spacer(1,8))
st.append(Paragraph("The headline",h2))
st.append(Paragraph(f"Sample 3PL Co. looks healthy overall, but its profit is concentrated. <b>Urban Thread is the #{int(S["ut_rank"])} client by revenue ({S['ut_share_rev']*100:.1f}%) yet earns just {S['ut_share_con']*100:.1f}% of profit.</b> Five clients run below a 5% margin, and Petal &amp; Co loses money ({m(S['pc_con'])} a year). None of this is visible in the warehouse P&amp;L, because billing and operations data sit in separate spreadsheets.",body))
st.append(Spacer(1,4)); st.append(Image('share.png',width=174*mm,height=72.5*mm))
st.append(Paragraph("What is driving it",h2))
for b in [f"<b>Returns are billed below cost.</b> Each return takes about 30 minutes to receive, inspect and restock, costing about ${S['cost_ret']:.2f}, but the rate card bills $3.50. Urban Thread returns {S['ut_ret_rate']*100:.0f}% of orders against {S['avg_ret_rate']*100:.0f}% for the other clients.",
          f"<b>Kitting is underpriced.</b> Petal &amp; Co's gift boxes take about 15 minutes each (about ${S['cost_kit']:.2f} of labour) and are billed $1.25.",
          "<b>Oversize surcharges are absorbed.</b> Carrier dimensional and oversize charges on Summit Bikes Parts and Luma Home are paid by the 3PL and not passed on."]:
    st.append(Paragraph("&bull;&nbsp; "+b,body)); st.append(Spacer(1,2.5))
st.append(PageBreak())
st.append(Paragraph("Margin by client",h2)); st.append(Image('margin.png',width=174*mm,height=77*mm))
st.append(Paragraph("Three fixes and what they are worth",h2))
rows=[["Fix","Clients","Change","Yearly profit"],
 ["1. Price returns at cost","Urban Thread, Stride Footwear",f"Return fee $3.50 to ${S['cost_ret']:.2f}",m(S['ret'])],
 ["2. Reprice kitting","Petal & Co",f"Kitting fee $1.25 to ${5.50:.2f}",m(S['kit'])],
 ["3. Pass on carrier surcharges","Summit Bikes Parts, Luma Home","Bill oversize/dim charges at cost",m(S['sur'])],
 ["Total","","",m(fix_total)]]
t=Table(rows,colWidths=[48*mm,50*mm,48*mm,28*mm])
t.setStyle(TableStyle([('FONT',(0,0),(-1,-1),'Helvetica',8.6),('FONT',(0,0),(-1,0),'Helvetica-Bold',8.6),('FONT',(0,-1),(-1,-1),'Helvetica-Bold',8.6),('BACKGROUND',(0,0),(-1,0),LG),('LINEABOVE',(0,-1),(-1,-1),0.6,NAVY),('ALIGN',(-1,0),(-1,-1),'RIGHT'),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
st.append(t); st.append(Spacer(1,3))
st.append(Paragraph(f"If the affected clients accept the new rates, contribution rises from {m(S['tot_con'])} to {m(S['new_con'])} a year. Where a client pushes back, the same numbers support a conversation about process changes (for example, pre-sorted returns) instead of price.",body))
st.append(Paragraph("How a pilot works",h2))
for b in ["You send one export: orders, billing or carrier invoices for the last 3-12 months. Anonymised client names are fine.",
          "Within 5 working days you get this report on your real data: margin by client, the drivers, and 3 specific fixes with their dollar value.",
          "Flat $400, no retainer. If it is not useful, it is refunded. Optional monthly refresh afterwards."]:
    st.append(Paragraph("&bull;&nbsp; "+b,body)); st.append(Spacer(1,2.5))
st.append(Spacer(1,4))
st.append(Paragraph("<b>Aaikit Haider</b>, Founder, Metric Mind Analytics &nbsp;|&nbsp; aaikithaider@gmail.com &nbsp;|&nbsp; linkedin.com/in/aaikit-haider",body))
st.append(Spacer(1,6))
st.append(Paragraph("Method: contribution = client revenue (pick &amp; pack, storage, returns, kitting, shipping, account fee) minus direct costs (labour at $19/hour from standard task times, packaging, pallet storage at $19.50/month, carrier cost including surcharges, and account-management time). Overheads such as rent and management salaries are not allocated. All figures are from a synthetic dataset; Python code and data are included with this sample.",small))
doc.build(st,onFirstPage=foot,onLaterPages=foot)
