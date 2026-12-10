import streamlit as st
import sqlite3, pandas as pd, io, calendar
from datetime import date
from pathlib import Path
st.set_page_config(page_title='Dusadee Money | Cyber Purple',page_icon='💳',layout='wide')
DB=Path(__file__).with_name('money.db')
def sql(q,args=()):
    with sqlite3.connect(DB) as c:
        c.execute(q,args)
def read(q,args=()):
    with sqlite3.connect(DB) as c: return pd.read_sql_query(q,c,params=args)
sql('CREATE TABLE IF NOT EXISTS tx(id INTEGER PRIMARY KEY, day TEXT, kind TEXT, category TEXT, amount INTEGER CHECK(amount>0), note TEXT)')
sql('CREATE TABLE IF NOT EXISTS goals(id INTEGER PRIMARY KEY, name TEXT, target INTEGER CHECK(target>0), saved INTEGER CHECK(saved>=0))')
sql('CREATE TABLE IF NOT EXISTS budgets(month TEXT, category TEXT, amount INTEGER CHECK(amount>0), PRIMARY KEY(month,category))')
menus=['ภาพรวม','รายรับ–รายจ่าย','วิเคราะห์การเงิน','เป้าหมายการออม','งบประมาณ','หารค่าใช้จ่าย','ปฏิทิน','ส่งออกข้อมูล','ตั้งค่า']
icons=['◈','⇄','▥','◎','▣','÷','▦','↓','⚙']
for k,v in [('page',menus[0]),('compact',False),('dark',True)]:
    if k not in st.session_state: st.session_state[k]=v
with st.sidebar:
    st.markdown('### ◈ DUSADEE MONEY')
    st.caption('CYBER PURPLE / V1.1')
    if st.button('↔ ย่อ / ขยายเมนู',use_container_width=True):
        st.session_state.compact=not st.session_state.compact
    for i,m in enumerate(menus):
        if st.button(icons[i] if st.session_state.compact else f'{icons[i]}  {m}',key=f'nav{i}',help=m,type='primary' if st.session_state.page==m else 'secondary',use_container_width=True): st.session_state.page=m
    st.divider()
    st.toggle('Dark mode',key='dark')
    st.caption('● LOCAL WORKSPACE · Dusadee')
dark=st.session_state.dark
bg,fg,panel,accent,muted,edge,active = ('#110B20','#F5EDFF','#201437','#A78BFA','#C4B5DD','#493568','#6D28D9') if dark else ('#F6F1FF','#281747','#FFFFFF','#6D28D9','#65517E','#D8C8EE','#6D28D9')
card = '#2E2048' if dark else '#FFFFFF'
st.markdown(f'''<style>
.stApp, [data-testid="stHeader"] {{background:{bg};color:{fg}}}
[data-testid="stSidebar"] {{background:{panel};color:{fg};border-right:1px solid {edge}}}
[data-testid="stSidebar"] p, h1,h2,h3,h4,label,p,[data-testid="stMetricLabel"],[data-testid="stMetricValue"] {{color:{fg}}}
[data-testid="stCaptionContainer"] p {{color:{muted}}}
[data-testid="stSidebar"] button, .stButton button, .stDownloadButton button, .stFormSubmitButton button {{transition:transform .2s ease,box-shadow .2s ease;border-radius:10px;border-color:{edge};background:{card};color:{fg}}}
[data-testid="stSidebar"] button:hover {{transform:translateX(3px);box-shadow:0 0 14px {accent}66;border-color:{accent}}}
.stButton button:hover,.stDownloadButton button:hover,.stFormSubmitButton button:hover {{border-color:{accent};box-shadow:0 0 12px {accent}55}}
button[kind="primary"], [data-testid="stSidebar"] button[kind="primary"] {{background:{active};border-color:{accent};color:white;box-shadow:0 0 12px {accent}44}}
button[kind="primary"] p {{color:white !important}}
[data-testid="stMetric"] {{background:{card};padding:18px;border:1px solid {edge};border-radius:14px;box-shadow:0 5px 20px #00000015}}
[data-testid="stMetricValue"] {{color:{accent}}}
[data-testid="stForm"] {{background:{panel};border-color:{edge};border-radius:14px}}
[data-baseweb="input"], [data-baseweb="select"] > div, [data-baseweb="textarea"] {{background:{card};border-color:{edge};color:{fg}}}
[data-baseweb="input"] input,[data-baseweb="textarea"] textarea,[data-baseweb="select"] span {{color:{fg};background:transparent}}
[data-baseweb="popover"] [role="listbox"], [data-baseweb="menu"] {{background:{card};color:{fg}}}
[data-testid="stProgress"] [role="progressbar"] > div {{background:{accent}}}
[data-testid="stDataFrame"] {{border:1px solid {edge};border-radius:10px}}
@media(prefers-reduced-motion:reduce) {{* {{transition:none !important}}}}
</style>''',unsafe_allow_html=True)
page=st.session_state.page
st.title(page); st.caption('DUSADEE MONEY • จัดการเงินอย่างเป็นระบบ')
expense=['อาหาร','เดินทาง','การเรียน','ของใช้','บันเทิง','อื่น ๆ']; income=['เงินค่าขนม','รายได้','ของขวัญ','อื่น ๆ']
df=read('SELECT * FROM tx ORDER BY day DESC,id DESC'); df['บาท']=df.amount/100
month=st.date_input('เลือกเดือน (ใช้เดือนของวันที่เลือก)',date.today(),key='month').strftime('%Y-%m')
md=df[df.day.str.startswith(month)] if len(df) else df
inc=md.loc[md.kind=='รายรับ','บาท'].sum(); out=md.loc[md.kind=='รายจ่าย','บาท'].sum()
def table(d):
    st.dataframe(d[['id','day','kind','category','บาท','note']].rename(columns={'id':'รหัส','day':'วันที่','kind':'ประเภท','category':'หมวด','note':'หมายเหตุ'}),hide_index=True,use_container_width=True)
def cents(x): return round(x*100)
if page=='ภาพรวม':
    a,b,c=st.columns(3); a.metric('รายรับเดือนนี้',f'฿{inc:,.2f}'); b.metric('รายจ่ายเดือนนี้',f'฿{out:,.2f}'); c.metric('สุทธิเดือนนี้',f'฿{inc-out:,.2f}')
    st.metric('ยอดสุทธิสะสมทั้งหมด',f"฿{df.loc[df.kind=='รายรับ','บาท'].sum()-df.loc[df.kind=='รายจ่าย','บาท'].sum():,.2f}")
    st.subheader('รายการล่าสุด'); table(df.head(10))
elif page=='รายรับ–รายจ่าย':
    action=st.radio('จัดการรายการ',['เพิ่ม','แก้ไข','ลบ'],horizontal=True)
    old=None
    if action!='เพิ่ม':
        if df.empty: st.info('ยังไม่มีรายการ'); st.stop()
        ident=st.selectbox('รหัสรายการ',df.id.tolist()); old=df[df.id==ident].iloc[0]
    if action=='ลบ':
        table(df[df.id==ident]); confirm=st.checkbox('ยืนยันการลบ')
        if st.button('ลบรายการ',disabled=not confirm): sql('DELETE FROM tx WHERE id=?',(int(ident),)); st.rerun()
    else:
        kind=st.radio('ประเภท',['รายรับ','รายจ่าย'],index=0 if old is None or old.kind=='รายรับ' else 1,horizontal=True)
        cats=income if kind=='รายรับ' else expense
        with st.form('transaction'):
            day=st.date_input('วันที่',date.today() if old is None else date.fromisoformat(old.day)); cat=st.selectbox('หมวดหมู่',cats,index=cats.index(old.category) if old is not None and old.category in cats else 0); amount=st.number_input('จำนวนเงิน (บาท)',min_value=0.01,max_value=100000000.0,value=1.0 if old is None else float(old['บาท']),step=1.0,format='%.2f'); note=st.text_input('หมายเหตุ',value='' if old is None else old.note,max_chars=200)
            if st.form_submit_button('บันทึก'):
                args=(day.isoformat(),kind,cat,cents(amount),note)
                if old is None: sql('INSERT INTO tx(day,kind,category,amount,note) VALUES(?,?,?,?,?)',args)
                else: sql('UPDATE tx SET day=?,kind=?,category=?,amount=?,note=? WHERE id=?',args+(int(ident),))
                st.rerun()
    table(df)
elif page=='วิเคราะห์การเงิน':
    if md.empty: st.info('ยังไม่มีข้อมูลเดือนนี้')
    else:
        st.subheader('รายรับ–รายจ่ายรายวัน'); st.bar_chart(md.pivot_table(index='day',columns='kind',values='บาท',aggfunc='sum',fill_value=0),color=['#A78BFA','#D946EF'] if md.kind.nunique()==2 else '#A78BFA')
        st.subheader('รายจ่ายตามหมวด'); st.bar_chart(md[md.kind=='รายจ่าย'].groupby('category')['บาท'].sum(),color='#A78BFA')
    if not df.empty:
        st.subheader('สรุปรายเดือน'); st.line_chart(df.assign(month=df.day.str[:7]).pivot_table(index='month',columns='kind',values='บาท',aggfunc='sum',fill_value=0),color=['#A78BFA','#D946EF'] if df.kind.nunique()==2 else '#A78BFA')
elif page=='เป้าหมายการออม':
    st.caption('ยอดออมเป็นตัวติดตามแยก ไม่หักจากยอดสุทธิอัตโนมัติ')
    with st.form('goal'):
        name=st.text_input('ชื่อเป้าหมาย',max_chars=100); target=st.number_input('เป้าหมาย (บาท)',min_value=1.0,step=100.0)
        if st.form_submit_button('สร้างเป้าหมาย'):
            if name.strip(): sql('INSERT INTO goals(name,target,saved) VALUES(?,?,0)',(name.strip(),cents(target))); st.rerun()
            else: st.error('กรอกชื่อเป้าหมาย')
    for g in read('SELECT * FROM goals').itertuples():
        st.subheader(g.name); st.progress(min(1.0,g.saved/g.target),text=f'฿{g.saved/100:,.2f} / ฿{g.target/100:,.2f}')
        with st.form(f'g{g.id}'):
            saved=st.number_input('ยอดออมสะสม (บาท)',min_value=0.0,value=g.saved/100,step=10.0)
            if st.form_submit_button('อัปเดตยอด'): sql('UPDATE goals SET saved=? WHERE id=?',(cents(saved),g.id)); st.rerun()
        if st.checkbox('ยืนยันลบเป้าหมาย',key=f'confirm{g.id}') and st.button('ลบ',key=f'del{g.id}'): sql('DELETE FROM goals WHERE id=?',(g.id,)); st.rerun()
elif page=='งบประมาณ':
    with st.form('budget'):
        cat=st.selectbox('หมวด',expense); limit=st.number_input('งบ (บาท)',min_value=1.0,step=100.0)
        if st.form_submit_button('ตั้ง / แก้ไขงบ'): sql('INSERT OR REPLACE INTO budgets VALUES(?,?,?)',(month,cat,cents(limit))); st.rerun()
    for b in read('SELECT * FROM budgets WHERE month=?',(month,)).itertuples():
        used=md.loc[(md.kind=='รายจ่าย')&(md.category==b.category),'บาท'].sum(); lim=b.amount/100
        st.progress(min(1.0,used/lim),text=f'{b.category}: ฿{used:,.2f} / ฿{lim:,.2f}')
        if used>lim: st.warning('เกินงบที่ตั้งไว้')
elif page=='หารค่าใช้จ่าย':
    total=st.number_input('ยอดรวม (บาท)',min_value=0.0,step=10.0); people=st.number_input('จำนวนคน',min_value=1,max_value=1000,value=2); base,extra=divmod(cents(total),people)
    st.metric('ต่อคน',f'฿{base/100:,.2f}'); st.caption(f'{extra} คนจ่ายเพิ่ม 0.01 บาท เพื่อให้ยอดรวมตรงกัน')
elif page=='ปฏิทิน':
    y,m=map(int,month.split('-')); st.subheader(month)
    for week in calendar.monthcalendar(y,m):
        cols=st.columns(7)
        for col,d in zip(cols,week):
            if d:
                key=f'{month}-{d:02}'; rows=md[md.day==key]; col.markdown(f'**{d}**'); col.caption(f'{len(rows)} รายการ')
    selected=st.date_input('ดูรายการวันที่',date(y,m,1)); table(df[df.day==selected.isoformat()])
elif page=='ส่งออกข้อมูล':
    export=df[['day','kind','category','บาท','note']].copy()
    # Prevent spreadsheet formula injection in user-entered text.
    for col in ['category','note']:
        export[col]=export[col].map(lambda s: "'"+s if isinstance(s,str) and s.lstrip().startswith(('=','+','-','@')) else s)
    st.download_button('ดาวน์โหลด CSV',export.to_csv(index=False).encode('utf-8-sig'),'money.csv','text/csv')
    buf=io.BytesIO()
    with pd.ExcelWriter(buf,engine='openpyxl') as w: export.to_excel(w,index=False,sheet_name='Transactions')
    st.download_button('ดาวน์โหลด Excel',buf.getvalue(),'money.xlsx','application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
else:
    st.info('สลับธีมและย่อชื่อเมนูได้ที่ Sidebar'); st.write('ฐานข้อมูลอยู่ในไฟล์ money.db สำรองไฟล์เมื่อปิดโปรแกรมแล้ว'); st.warning('สำหรับใช้ส่วนตัวบนเครื่องเท่านั้น ไม่มีระบบสมาชิก ห้ามใช้ข้อมูลเงินจริงบนเว็บสาธารณะ')
