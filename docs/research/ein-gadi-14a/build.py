# -*- coding: utf-8 -*-
"""Builds the Ein Gadi 14A survey (index.html + Excel). Comparison deals come from ../geva-4/build.py."""
import json, statistics as st, sys, os
sys.dont_write_bytecode=True
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','geva-4'))
from build import RES, NEW, ASK
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
# name, rooms, sqm, balcony/garden, floor, ask (yad2 project 2722, updated 23.12.2026)
UN=[('4 חדרים, 95 מ״ר',4,95,'מרפסת 12',1,3980000),('4 חדרים, 95 מ״ר',4,95,'מרפסת 12',5,4270000),('4 חדרים, 103 מ״ר',4,103,'מרפסת 12',1,4300000),
('4 חדרים, 101 מ״ר',4,101,'מרפסת 12',2,4444983),('4 חדרים, 102 מ״ר',4,102,'מרפסת 12',2,4733000),('5 חדרים, 139 מ״ר',5,139,'מרפסת 24',4,5894000),
('דירת גן 4 חדרים, 100 מ״ר',4,100,'גינה 100',1,5018000),('דופלקס 5 חדרים, 154 מ״ר',5,154,'מרפסת 85',6,7780000)]
S={}
for r in (4,5):
    a=[x[4]/x[3] for x in NEW if x[2]==r];q=st.quantiles(a,n=4,method='inclusive');S[r]=dict(n=len(a),q1=q[0],med=st.median(a),q3=q[2])
R=[]
for n,r,m,b,fl,pr in UN[:6]:
    s=S[r];R.append(dict(n=n,b=b,fl=fl,p=pr,m=m,lo=round(s['q1']*m,-4),mid=round(s['med']*m,-4),hi=round(s['q3']*m,-4),gap=round((pr/(s['med']*m)-1)*100)))
if __name__=='__main__':
    print(S);[print(x,round(x['p']/x['m'])) for x in R]
    t=open('template.html',encoding='utf-8').read()
    open('index.html','w',encoding='utf-8').write(t.replace('/*DATA*/',json.dumps(dict(R=R,S=S,new=[x for x in NEW if x[2]>3],ask=ASK),ensure_ascii=False,separators=(',',':'))))
    wb=Workbook()
    def sheet(ws,head,rows,w,money):
        ws.sheet_view.rightToLeft=True;ws.append(head)
        for c in ws[1]:c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='0C1D40');c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
        for x in rows:ws.append(x)
        for i,v in enumerate(w):ws.column_dimensions['ABCDEFGHIJKL'[i]].width=v
        for row in ws.iter_rows(min_row=2):
            for c in row:
                if c.column_letter in money:c.number_format='#,##0'
                if isinstance(c.value,str) and c.value.startswith('http'):c.hyperlink=c.value;c.value='מקור';c.font=Font(color='1F4E9E',underline='single')
        ws.freeze_panes='B2'
    w=wb.active;w.title='מחירון עין גדי 14א'
    N=[x for x in NEW if x[2]>3];rng={r:[i for i,x in enumerate(N,2) if x[2]==r] for r in (4,5)}
    ref=lambda r:f"'עסקאות קבלן'!F{rng[r][0]}:F{rng[r][-1]}"
    rows=[]
    for i,(n,r,m,b,fl,pr) in enumerate(UN,2):
        sp=i<=7
        rows.append([n,fl,m,b,pr,f'=E{i}/C{i}']+([f'=ROUND(QUARTILE({ref(r)},1)*C{i},-4)',f'=ROUND(MEDIAN({ref(r)})*C{i},-4)',f'=ROUND(QUARTILE({ref(r)},3)*C{i},-4)',f'=E{i}/(MEDIAN({ref(r)})*C{i})-1'] if sp else ['','','','']))
    sheet(w,['דירה','קומה','מ״ר','מרפסת או גינה, מ״ר','מחיר מבוקש','₪ למ״ר','שווי לפי רבעון תחתון','שווי לפי חציון','שווי לפי רבעון עליון','פער מהחציון'],rows,[28,8,8,18,15,12,18,16,18,12],'EFGHI')
    for i in range(2,8):w[f'J{i}'].number_format='0%'
    w.append([])
    for n in ['השווי מחושב מעסקאות קבלן רשומות בסביבה, לפי מספר חדרים. זו הערכת שוק ולא שומה, ללא התאמה לקומה, למרפסת או לכיוון.','לדירת הגן ולדופלקס אין מספיק עסקאות לחישוב כזה.','מחירים: yad2, עודכן 23.12.2026. כולל מע״מ, ללא הצמדה.']:w.append([n])
    s=wb.create_sheet('עסקאות קבלן')
    sheet(s,['כתובת','תאריך','חדרים','מ״ר','מחיר ₪','₪ למ״ר','הערה','מקור'],[[x[0],x[1],x[2],x[3],x[4],f'=E{i}/D{i}',x[6],x[5]] for i,x in enumerate(N,2)],[24,13,9,9,14,12,34,10],'EF')
    s=wb.create_sheet('מתחרים')
    A=[x for x in ASK if x[0]!='עין גדי 14א']
    sheet(s,['פרויקט','חדרים','מ״ר','מחיר מבוקש החל מ-','₪ למ״ר','סוג','מקור'],[[x[0],x[1],x[2],x[3],f'=D{i}/C{i}',x[5],x[4]] for i,x in enumerate(A,2)],[22,9,9,20,12,14,10],'DE')
    s=wb.create_sheet('יד שנייה כמעט חדשה')
    sheet(s,['כתובת','תאריך','חדרים','מ״ר','מחיר ₪','₪ למ״ר','הערה','מקור'],[[x[0],x[1],x[2],x[3],x[4],f'=E{i}/D{i}',x[6],x[5]] for i,x in enumerate(RES,2)],[24,13,9,9,14,12,34,10],'EF')
    wb.save('עין גדי 14א - נתוני השוואה.xlsx')
