"""
╔══════════════════════════════════════════════════════════════╗
║  NAKEEL BOYS HIGH SCHOOL — Academic Management System        ║
║  Version 3.0  |  Nakuru County, Kenya                        ║
║  Built with Kivy for Pydroid 3 (Android)                     ║
║                                                              ║
║  SETUP:                                                      ║
║  1. Install Pydroid 3 from Play Store                        ║
║  2. Pydroid menu → Pip → install: kivy                       ║
║  3. Open this file → tap ▶ Run                               ║
╚══════════════════════════════════════════════════════════════╝
"""

# ════════════════════════════════════════════════════════════════
#  IMPORTS
# ════════════════════════════════════════════════════════════════
import json, os, random, math
from datetime import datetime, date

os.environ.setdefault("KIVY_NO_ENV_CONFIG", "1")

from kivy.app               import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.boxlayout     import BoxLayout
from kivy.uix.gridlayout    import GridLayout
from kivy.uix.floatlayout   import FloatLayout
from kivy.uix.relativelayout import RelativeLayout
from kivy.uix.scrollview    import ScrollView
from kivy.uix.label         import Label
from kivy.uix.button        import Button
from kivy.uix.textinput     import TextInput
from kivy.uix.popup         import Popup
from kivy.uix.widget        import Widget
from kivy.uix.spinner       import Spinner
from kivy.uix.progressbar   import ProgressBar
from kivy.graphics          import (Color, Rectangle, RoundedRectangle,
                                    Line, Ellipse, Triangle)
from kivy.core.window       import Window
from kivy.metrics           import dp, sp
from kivy.clock             import Clock
from kivy.animation         import Animation
from kivy.properties        import NumericProperty, StringProperty

# ════════════════════════════════════════════════════════════════
#  COLOUR SYSTEM  (flat modern palette)
# ════════════════════════════════════════════════════════════════
# Backgrounds
C_BG0    = (0.051, 0.063, 0.090, 1)   # deepest bg
C_BG1    = (0.071, 0.090, 0.125, 1)   # panel bg
C_BG2    = (0.094, 0.118, 0.161, 1)   # card bg
C_BG3    = (0.110, 0.141, 0.196, 1)   # elevated card

# Accent colours
C_GOLD   = (0.918, 0.753, 0.318, 1)
C_GOLDD  = (0.686, 0.537, 0.180, 1)
C_BLUE   = (0.231, 0.510, 0.965, 1)
C_CYAN   = (0.118, 0.745, 0.867, 1)
C_GREEN  = (0.133, 0.784, 0.369, 1)
C_RED    = (0.937, 0.267, 0.267, 1)
C_PURPLE = (0.631, 0.376, 0.976, 1)
C_AMBER  = (0.961, 0.620, 0.039, 1)
C_TEAL   = (0.000, 0.749, 0.647, 1)
C_PINK   = (0.957, 0.263, 0.620, 1)
C_SILVER = (0.753, 0.753, 0.753, 1)
C_BRONZE = (0.804, 0.498, 0.196, 1)

# Text
C_TXT    = (0.918, 0.882, 0.824, 1)
C_TXT2   = (0.545, 0.608, 0.718, 1)
C_TXT3   = (0.361, 0.420, 0.514, 1)
C_BORDER = (0.145, 0.196, 0.275, 1)

Window.clearcolor = C_BG0

# ════════════════════════════════════════════════════════════════
#  SCHOOL CONSTANTS
# ════════════════════════════════════════════════════════════════
SCHOOL_NAME   = "Gituamba Secondary School"
SCHOOL_SHORT  = "NBHS"
SCHOOL_MOTTO  = "Elimu ni Nguvu — Education is Power"
SCHOOL_TOWN   = "Nakuru, Kenya"
SCHOOL_YEAR   = "2025"
SCHOOL_TERM   = "Term 2"
SCHOOL_EMAIL  = "info@nakeel.sc.ke"
SCHOOL_PHONE  = "051-221-0001"
SCHOOL_BOX    = "P.O. Box 1234-20100, Nakuru"

SUBJECTS = [
    "Mathematics", "English", "Kiswahili",
    "Biology", "Chemistry", "Physics",
    "History & Government", "Geography", "CRE",
    "Computer Studies",
]

FORMS   = ["Form 1", "Form 2", "Form 3", "Form 4"]
STREAMS = ["East", "West", "North", "South"]
HOUSES  = ["Moi House", "Kenyatta House", "Kibaki House", "Uhuru House"]
DORMS   = ["Block A", "Block B", "Block C", "Block D"]

# ── KCSE Grade scale ──────────────────────────────────────────────────────────
GRADE_SCALE = [
    # (letter, min%, max%, colour, description, points)
    ("A",   80, 100, C_GREEN,              "Excellent",      12),
    ("A-",  75,  79, (0.40, 0.87, 0.09,1), "Very Good",      11),
    ("B+",  70,  74, (0.68, 0.92, 0.00,1), "Good",           10),
    ("B",   65,  69, (1.00, 0.84, 0.00,1), "Good",            9),
    ("B-",  60,  64, C_AMBER,              "Satisfactory",    8),
    ("C+",  55,  59, (1.00, 0.55, 0.00,1), "Average",         7),
    ("C",   50,  54, (1.00, 0.43, 0.00,1), "Average",         6),
    ("C-",  45,  49, (0.95, 0.30, 0.10,1), "Below Average",   5),
    ("D+",  40,  44, C_RED,               "Weak",             4),
    ("D",   35,  39, (0.80, 0.10, 0.10,1), "Weak",            3),
    ("D-",  30,  34, (0.70, 0.08, 0.08,1), "Very Weak",       2),
    ("E",    0,  29, (0.55, 0.05, 0.05,1), "Fail",            1),
]

TEACHERS = [
    {"name":"Mr. Kamau Wanjiku",    "subject":"Mathematics",         "qual":"B.Ed Mathematics",     "exp":"14 yrs","phone":"0712-345-678","email":"k.wanjiku@nakeel.sc.ke"},
    {"name":"Mrs. Atieno Ochieng",  "subject":"English",             "qual":"B.A English",           "exp":"9 yrs", "phone":"0723-456-789","email":"a.ochieng@nakeel.sc.ke"},
    {"name":"Mr. Muthoni Gitonga",  "subject":"Kiswahili",           "qual":"B.A Kiswahili",         "exp":"11 yrs","phone":"0734-567-890","email":"m.gitonga@nakeel.sc.ke"},
    {"name":"Dr. Kipchoge Ruto",    "subject":"Biology",             "qual":"Ph.D Biology",          "exp":"16 yrs","phone":"0745-678-901","email":"k.ruto@nakeel.sc.ke"},
    {"name":"Mrs. Wambua Musyoka",  "subject":"Chemistry",           "qual":"M.Sc Chemistry",        "exp":"8 yrs", "phone":"0756-789-012","email":"w.musyoka@nakeel.sc.ke"},
    {"name":"Mr. Odhiambo Otieno",  "subject":"Physics",             "qual":"B.Sc Physics",          "exp":"12 yrs","phone":"0767-890-123","email":"o.otieno@nakeel.sc.ke"},
    {"name":"Ms. Chebet Kosgei",    "subject":"History & Government","qual":"B.A History",           "exp":"7 yrs", "phone":"0778-901-234","email":"c.kosgei@nakeel.sc.ke"},
    {"name":"Mr. Ngugi Karanja",    "subject":"Geography",           "qual":"B.Sc Geography",        "exp":"10 yrs","phone":"0789-012-345","email":"n.karanja@nakeel.sc.ke"},
    {"name":"Rev. Mutua Nzeki",     "subject":"CRE",                 "qual":"B.Th Theology",         "exp":"6 yrs", "phone":"0790-123-456","email":"m.nzeki@nakeel.sc.ke"},
    {"name":"Mr. Njoroge Kimani",   "subject":"Computer Studies",    "qual":"B.Sc Computer Sci.",    "exp":"5 yrs", "phone":"0701-234-567","email":"n.kimani@nakeel.sc.ke"},
]

ADMIN_STAFF = [
    ("🎓 Principal",       "Mr. Mwangi Kariuki M.Ed", "0722-100-001"),
    ("📘 Deputy Principal","Mrs. Atieno Owuor B.Ed",  "0722-100-002"),
    ("💰 Bursar",          "Mr. Kiprop Chelimo CPA",  "0722-100-003"),
    ("🏥 Matron",          "Mrs. Wangari Muthee RN",  "0722-100-004"),
    ("📚 Librarian",       "Ms. Akinyi Oloo BLIS",    "0722-100-005"),
    ("🔧 Caretaker",       "Mr. Omondi Ochieng",      "0722-100-006"),
]

KENYAN_NAMES = [
    "Brian Otieno","Kevin Kamau","Dennis Mwangi","Felix Odhiambo","Moses Kipchoge",
    "Samuel Wanjiku","John Mutua","David Karanja","Peter Ngugi","James Omondi",
    "Emmanuel Chebet","George Ruto","Michael Achieng","Patrick Gitonga","Charles Musyoka",
    "Anthony Kosgei","Stephen Njoroge","Daniel Kimani","Robert Otieno","Joseph Wambua",
    "Francis Muthomi","Vincent Kiprotich","Eric Owino","Alex Maina","Boniface Njenga",
    "Caleb Simiyu","Duncan Kiplangat","Edwin Muriuki","Frank Ouma","Gerald Mburu",
    "Harold Kipkemoi","Isaac Muriithi","Joel Oduya","Kenneth Njeru","Lawrence Okello",
    "Martin Chesang","Nathan Rotich","Oscar Waweru","Paul Odinga","Quentin Mbugua",
]

NOTICES_DEFAULT = [
    {"date":"12 Jun 2025","title":"Inter-House Athletics","body":"All students must assemble at the main field on Saturday 14 June at 7:00 AM. Full sports kit is mandatory. House captains to take roll call.","priority":"high"},
    {"date":"10 Jun 2025","title":"End of Term Exams Schedule","body":"Form 4 exams begin 23 June. Form 3 begins 25 June. Form 2 & 1 begin 27 June. Study leave starts 20 June 2025.","priority":"high"},
    {"date":"08 Jun 2025","title":"School Fees Reminder","body":"All outstanding fees for Term 2 must be cleared by 30 June 2025. Contact the bursar for approved payment plans. Mpesa Paybill: 522533.","priority":"medium"},
    {"date":"05 Jun 2025","title":"National Science Fair","body":"Congratulations to Dennis Mwangi (F4W) and Moses Kipchoge (F3N) for qualifying for the Kenya National Science & Technology Fair.","priority":"low"},
    {"date":"03 Jun 2025","title":"Library New Arrivals","body":"The school library has received 240 new KCSE revision books and reference materials. Students may borrow up to 3 books per week with a valid student ID.","priority":"low"},
]

EVENTS_DEFAULT = [
    {"date":"14 Jun","event":"Inter-House Athletics Day","cat":"sport"},
    {"date":"20 Jun","event":"Form 4 Study Leave Begins","cat":"academic"},
    {"date":"23 Jun","event":"End of Term Exams Start","cat":"academic"},
    {"date":"25 Jul","event":"Term 2 Closes","cat":"admin"},
    {"date":"04 Aug","event":"Term 3 Opens","cat":"admin"},
    {"date":"15 Aug","event":"KCSE Registration Deadline","cat":"academic"},
    {"date":"05 Sep","event":"Parents & Guardians Day","cat":"admin"},
    {"date":"20 Oct","event":"Mock Examinations Begin","cat":"academic"},
    {"date":"08 Nov","event":"KCSE Practicals Begin","cat":"academic"},
    {"date":"04 Dec","event":"Prize Giving Day","cat":"social"},
]

SAMPLE_STUDENTS = [
    {"id":1,"name":"Brian Otieno",    "form":"Form 4","stream":"East", "adm":"NBHS/2022/001","house":"Moi House",      "dorm":"Block A","attendance":94,"fee_paid":45000,"fee_balance":0,
     "marks":{"Mathematics":87,"English":79,"Kiswahili":82,"Biology":74,"Chemistry":68,"Physics":71,"History & Government":85,"Geography":90,"CRE":88,"Computer Studies":92}},
    {"id":2,"name":"Kevin Kamau",     "form":"Form 4","stream":"East", "adm":"NBHS/2022/002","house":"Kenyatta House", "dorm":"Block B","attendance":87,"fee_paid":30000,"fee_balance":15000,
     "marks":{"Mathematics":55,"English":62,"Kiswahili":70,"Biology":58,"Chemistry":50,"Physics":48,"History & Government":65,"Geography":60,"CRE":74,"Computer Studies":63}},
    {"id":3,"name":"Dennis Mwangi",   "form":"Form 4","stream":"West", "adm":"NBHS/2022/003","house":"Moi House",      "dorm":"Block A","attendance":99,"fee_paid":45000,"fee_balance":0,
     "marks":{"Mathematics":95,"English":88,"Kiswahili":91,"Biology":93,"Chemistry":89,"Physics":94,"History & Government":80,"Geography":78,"CRE":72,"Computer Studies":96}},
    {"id":4,"name":"Felix Odhiambo",  "form":"Form 3","stream":"North","adm":"NBHS/2023/004","house":"Kibaki House",   "dorm":"Block C","attendance":72,"fee_paid":20000,"fee_balance":25000,
     "marks":{"Mathematics":42,"English":55,"Kiswahili":60,"Biology":38,"Chemistry":35,"Physics":40,"History & Government":52,"Geography":49,"CRE":65,"Computer Studies":58}},
    {"id":5,"name":"Moses Kipchoge",  "form":"Form 3","stream":"North","adm":"NBHS/2023/005","house":"Kenyatta House", "dorm":"Block B","attendance":96,"fee_paid":45000,"fee_balance":0,
     "marks":{"Mathematics":78,"English":72,"Kiswahili":80,"Biology":76,"Chemistry":70,"Physics":74,"History & Government":69,"Geography":75,"CRE":83,"Computer Studies":81}},
    {"id":6,"name":"Samuel Wanjiku",  "form":"Form 2","stream":"South","adm":"NBHS/2024/006","house":"Kibaki House",   "dorm":"Block C","attendance":91,"fee_paid":40000,"fee_balance":5000,
     "marks":{"Mathematics":66,"English":70,"Kiswahili":74,"Biology":68,"Chemistry":62,"Physics":65,"History & Government":72,"Geography":78,"CRE":80,"Computer Studies":75}},
]

DATA_FILE = "nakeel_v3.json"

# ════════════════════════════════════════════════════════════════
#  DOMAIN HELPERS
# ════════════════════════════════════════════════════════════════
def get_grade(mark):
    for g, lo, hi, col, desc, pts in GRADE_SCALE:
        if lo <= mark <= hi:
            return g, col, desc, pts
    return "E", (0.55,0.05,0.05,1), "Fail", 1

def calc_avg(marks):
    if not marks: return 0
    return round(sum(marks.values()) / len(marks))

def calc_points(marks):
    return sum(get_grade(m)[3] for m in marks.values())

def mean_grade(marks):
    if not marks: return "—", C_TXT3
    mean = calc_points(marks) / len(marks)
    thresholds = [(11,("A",C_GREEN)),(10,("A-",(0.40,0.87,0.09,1))),
                  (9,("B+",(0.68,0.92,0.00,1))),(8,("B",(1.00,0.84,0.00,1))),
                  (7,("B-",C_AMBER)),(6,("C+",C_AMBER)),(5,("C",C_RED)),
                  (4,("C-",C_RED)),(3,("D+",C_RED)),(2,("D",C_RED)),(1,("D-",C_RED))]
    for threshold, result in thresholds:
        if mean >= threshold: return result
    return "E", (0.55,0.05,0.05,1)

def get_remarks(avg):
    if avg >= 80: return "Outstanding — Keep it up!"
    if avg >= 75: return "Very Good Performance"
    if avg >= 70: return "Good Performance"
    if avg >= 65: return "Above Average"
    if avg >= 60: return "Satisfactory"
    if avg >= 50: return "Pass — Needs Improvement"
    if avg >= 40: return "Below Pass — Seek Help"
    return "Fail — Urgent Intervention Needed"

def attendance_color(pct):
    if pct >= 90: return C_GREEN
    if pct >= 75: return C_AMBER
    return C_RED

def fee_color(balance):
    return C_GREEN if balance == 0 else (C_AMBER if balance < 20000 else C_RED)

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE) as f:
                return json.load(f)
        except Exception:
            pass
    return {
        "students": [dict(s) for s in SAMPLE_STUDENTS],
        "next_id": 7,
        "notices": [dict(n) for n in NOTICES_DEFAULT],
        "events": [dict(e) for e in EVENTS_DEFAULT],
        "settings": {"school_name": SCHOOL_NAME, "term": SCHOOL_TERM, "year": SCHOOL_YEAR},
    }

def save_data(data):
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        print("Save error:", e)

# ════════════════════════════════════════════════════════════════
#  LOW-LEVEL UI PRIMITIVES
# ════════════════════════════════════════════════════════════════
def paint_bg(widget, color, radius=dp(0)):
    with widget.canvas.before:
        Color(*color)
        if radius:
            widget._bg_inst = RoundedRectangle(pos=widget.pos, size=widget.size, radius=[radius])
        else:
            widget._bg_inst = Rectangle(pos=widget.pos, size=widget.size)
    def _upd(inst, val, attr):
        setattr(inst._bg_inst, attr, val)
    widget.bind(pos=lambda i,v: _upd(i,v,"pos"), size=lambda i,v: _upd(i,v,"size"))

def paint_border(widget, color, width=dp(1.5), radius=dp(8)):
    with widget.canvas.after:
        Color(*color)
        widget._bd_inst = Line(rounded_rectangle=(widget.x, widget.y, widget.width,
                                                   widget.height, radius), width=width)
    def _upd(inst, *_):
        inst._bd_inst.rounded_rectangle = (inst.x, inst.y, inst.width, inst.height, radius)
    widget.bind(pos=_upd, size=_upd)

def mk_label(text, size=sp(12), color=C_TXT, bold=False,
             halign="left", height=dp(24), sh_x=1, markup=False, italic=False):
    l = Label(text=text, font_size=size, color=color, bold=bold, italic=italic,
              halign=halign, valign="middle", markup=markup,
              size_hint=(sh_x, None), height=height)
    l.bind(size=lambda i, v: setattr(i, "text_size", v))
    return l

def mk_btn(text, cb, bg=C_GOLD, fg=C_BG0, height=dp(46),
           width=None, radius=dp(10), bold=True, size=sp(12)):
    b = Button(text=text, font_size=size, bold=bold,
                background_color=(0,0,0,0), color=fg,
                size_hint=(1 if width is None else None, None), height=height)
    if width: b.width = width
    paint_bg(b, bg, radius)
    b.bind(on_press=cb)
    # subtle press effect
    def on_down(inst, *_):
        Animation(height=height*0.94, duration=0.05).start(inst)
    def on_up(inst, *_):
        Animation(height=height, duration=0.1).start(inst)
    b.bind(on_press=on_down, on_release=on_up)
    return b

def mk_sep(color=C_BORDER, height=dp(1)):
    w = Widget(size_hint=(1, None), height=height)
    with w.canvas:
        Color(*color)
        w._r = Rectangle(pos=w.pos, size=w.size)
    w.bind(pos=lambda i,v: setattr(i._r,"pos",v),
           size=lambda i,v: setattr(i._r,"size",v))
    return w

def mk_input(hint="", text="", height=dp(46), number=False, multiline=False):
    inp = TextInput(
        hint_text=hint, text=text,
        font_size=sp(13), size_hint=(1, None), height=height,
        background_color=(0,0,0,0), foreground_color=C_TXT,
        cursor_color=C_GOLD, hint_text_color=C_TXT3,
        multiline=multiline,
        input_filter="int" if number else None,
        padding=[dp(12), dp(10)],
    )
    paint_bg(inp, C_BG2, dp(10))
    paint_border(inp, C_BORDER, dp(1), dp(10))
    return inp

def mk_spinner(values, text=None, height=dp(46)):
    sp_ = Spinner(
        text=text or (values[0] if values else ""),
        values=values, font_size=sp(12),
        background_color=(0,0,0,0), color=C_TXT,
        size_hint=(1, None), height=height,
    )
    paint_bg(sp_, C_BG2, dp(10))
    return sp_

def make_scroll(widgets, px=dp(12), py=dp(10), spacing=dp(8)):
    sv = ScrollView(size_hint=(1,1), do_scroll_x=False,
                    scroll_type=["bars","content"], bar_width=dp(3),
                    bar_color=[*C_GOLD[:3], 0.6], bar_inactive_color=[*C_BORDER[:3], 0.4])
    inner = BoxLayout(orientation="vertical", size_hint=(1,None),
                      padding=[px, py], spacing=spacing)
    inner.bind(minimum_height=inner.setter("height"))
    for w in widgets:
        inner.add_widget(w)
    sv.add_widget(inner)
    return sv

# ════════════════════════════════════════════════════════════════
#  COMPOSITE UI COMPONENTS
# ════════════════════════════════════════════════════════════════
def section_title(text, sub=None):
    root = BoxLayout(orientation="vertical", size_hint=(1,None),
                     height=dp(44) if sub else dp(34))
    row = BoxLayout(size_hint=(1,None), height=dp(24), spacing=dp(8))
    row.add_widget(mk_label(text, size=sp(13), color=C_GOLD, bold=True,
                            height=dp(24), sh_x=None))
    row.children[0].size_hint_x = None
    row.children[0].width = len(text)*sp(8) + dp(20)
    line = Widget(size_hint=(1,1))
    with line.canvas:
        Color(*C_BORDER)
        line._r = Rectangle(pos=(line.x, line.y+dp(12)), size=(line.width, dp(1)))
    line.bind(pos=lambda i,v: setattr(i._r,"pos",(v[0],v[1]+dp(12))),
              size=lambda i,v: setattr(i._r,"size",(v[0],dp(1))))
    row.add_widget(line)
    root.add_widget(row)
    if sub:
        root.add_widget(mk_label(sub, size=sp(9), color=C_TXT3,
                                 height=dp(16)))
    return root

def stat_card(icon, value, label, accent=C_BLUE, height=dp(82)):
    root = BoxLayout(orientation="vertical", size_hint=(1,None),
                     height=height, padding=[dp(10), dp(8)], spacing=dp(2))
    paint_bg(root, C_BG2, dp(12))
    # left accent bar
    with root.canvas.after:
        Color(*accent)
        root._bar = RoundedRectangle(pos=(root.x, root.y+dp(10)),
                                     size=(dp(3), height-dp(20)), radius=[dp(2)])
    root.bind(pos=lambda i,v: setattr(i._bar,"pos",(v[0],v[1]+dp(10))),
              size=lambda i,v: setattr(i._bar,"size",(dp(3),i.height-dp(20))))
    root.add_widget(mk_label(icon, size=sp(22), height=dp(28),
                             halign="center"))
    root.add_widget(mk_label(str(value), size=sp(17), color=accent,
                             bold=True, height=dp(24), halign="center"))
    root.add_widget(mk_label(label, size=sp(9), color=C_TXT3,
                             height=dp(14), halign="center"))
    return root

def bar_chart_row(label_text, value, max_val=100):
    g, col, _, _ = get_grade(int(value)) if isinstance(value,(int,float)) else (None,C_GOLD,None,None)
    row = BoxLayout(size_hint=(1,None), height=dp(32), spacing=dp(6))
    lbl_w = mk_label(str(label_text)[:13], size=sp(10), color=C_TXT2,
                     height=dp(32), sh_x=None)
    lbl_w.size_hint_x = None; lbl_w.width = dp(110)
    row.add_widget(lbl_w)
    area = FloatLayout(size_hint=(1,1))
    bg = Widget(size_hint=(1,None), height=dp(10), pos_hint={"center_y":0.5})
    with bg.canvas:
        Color(*C_BG3)
        bg._r = RoundedRectangle(pos=bg.pos, size=bg.size, radius=[dp(5)])
    bg.bind(pos=lambda i,v: setattr(i._r,"pos",v),
            size=lambda i,v: setattr(i._r,"size",v))
    area.add_widget(bg)
    pct = max(0.02, min(1.0, value/max_val))
    fill = Widget(size_hint=(pct,None), height=dp(10), pos_hint={"x":0,"center_y":0.5})
    with fill.canvas:
        Color(*(col or C_GOLD))
        fill._r = RoundedRectangle(pos=fill.pos, size=fill.size, radius=[dp(5)])
    fill.bind(pos=lambda i,v: setattr(i._r,"pos",v),
              size=lambda i,v: setattr(i._r,"size",v))
    area.add_widget(fill)
    row.add_widget(area)
    val_lbl = mk_label(f"{value}%", size=sp(10), color=col or C_GOLD_LT,
                       bold=True, halign="right", height=dp(32), sh_x=None)
    val_lbl.size_hint_x = None; val_lbl.width = dp(40)
    row.add_widget(val_lbl)
    return row

C_GOLD_LT = C_GOLD  # alias

def badge(text, color, width=dp(42), height=dp(24)):
    l = mk_label(text, size=sp(10), color=color, bold=True,
                 halign="center", height=height, sh_x=None)
    l.width = width
    paint_bg(l, (*color[:3], 0.15), dp(6))
    return l

def pill_btn(text, cb, active=False):
    bg = C_GOLD if active else C_BG2
    fg = C_BG0 if active else C_TXT2
    b = mk_btn(text, cb, bg=bg, fg=fg, height=dp(34), radius=dp(17), bold=active, size=sp(11))
    return b

def icon_stat_row(icon, label, value, color=C_TXT):
    row = BoxLayout(size_hint=(1,None), height=dp(30), spacing=dp(10))
    row.add_widget(mk_label(icon, size=sp(14), height=dp(30), sh_x=None))
    row.children[0].size_hint_x=None; row.children[0].width=dp(26)
    row.add_widget(mk_label(label, size=sp(11), color=C_TXT2, height=dp(30), sh_x=None))
    row.children[0].size_hint_x=None; row.children[0].width=dp(130)
    row.add_widget(mk_label(str(value), size=sp(11), color=color, bold=True,
                            halign="right", height=dp(30)))
    return row

# ════════════════════════════════════════════════════════════════
#  POPUP HELPERS
# ════════════════════════════════════════════════════════════════
def popup_ok(title, msg, color=C_GREEN):
    content = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(12))
    paint_bg(content, C_BG1)
    icon = "✅" if color==C_GREEN else ("❌" if color==C_RED else "ℹ")
    content.add_widget(mk_label(f"{icon}  {msg}", size=sp(12), color=C_TXT,
                                halign="center", height=dp(70)))
    ref = [None]
    b = mk_btn("  OK  ", lambda _: ref[0].dismiss(), bg=color, height=dp(44))
    b.size_hint_x=None; b.width=dp(120)
    row=BoxLayout(size_hint=(1,None),height=dp(44))
    row.add_widget(Widget()); row.add_widget(b); row.add_widget(Widget())
    content.add_widget(row)
    p = Popup(title=title, content=content, size_hint=(0.86,None), height=dp(200),
              background_color=C_BG1, title_color=C_GOLD, title_size=sp(14),
              separator_color=C_BORDER)
    ref[0]=p; p.open()

def popup_confirm(title, msg, on_yes):
    content = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(12))
    paint_bg(content, C_BG1)
    content.add_widget(mk_label(msg, size=sp(12), color=C_TXT,
                                halign="center", height=dp(56)))
    ref=[None]
    btn_row=BoxLayout(size_hint=(1,None), height=dp(46), spacing=dp(10))
    btn_row.add_widget(mk_btn("✅ Yes, Confirm", lambda _: (ref[0].dismiss(), on_yes()),
                              bg=C_GREEN))
    btn_row.add_widget(mk_btn("✕ Cancel", lambda _: ref[0].dismiss(),
                              bg=C_BG3, fg=C_TXT2))
    content.add_widget(btn_row)
    p=Popup(title=title, content=content, size_hint=(0.88,None), height=dp(210),
            background_color=C_BG1, title_color=C_GOLD, title_size=sp(14),
            separator_color=C_BORDER)
    ref[0]=p; p.open()

# ════════════════════════════════════════════════════════════════
#  HEADER  (top app bar)
# ════════════════════════════════════════════════════════════════
class AppHeader(BoxLayout):
    def __init__(self, **kw):
        kw.update(dict(orientation="horizontal", size_hint=(1,None),
                       height=dp(60), padding=[dp(14),dp(8)], spacing=dp(10)))
        super().__init__(**kw)
        paint_bg(self, C_BG1)
        with self.canvas.after:
            Color(*C_BORDER)
            self._line = Rectangle(pos=(self.x,self.y), size=(self.width, dp(1)))
        self.bind(pos=self._r, size=self._r)

        # Logo circle
        logo = Widget(size_hint=(None,None), size=(dp(40),dp(40)))
        with logo.canvas:
            Color(*C_GOLD)
            Ellipse(pos=(logo.x,logo.y), size=(dp(40),dp(40)))
            Color(*C_BG0)
        logo_lbl = mk_label("N", size=sp(18), color=C_BG0, bold=True,
                             halign="center", height=dp(40), sh_x=None)
        logo_lbl.size_hint_x=None; logo_lbl.width=dp(40)
        self.add_widget(logo_lbl)

        # School name block
        name_col=BoxLayout(orientation="vertical", size_hint=(1,1))
        name_col.add_widget(mk_label(SCHOOL_NAME, size=sp(13), color=C_GOLD,
                                     bold=True, height=dp(22)))
        name_col.add_widget(mk_label(f"{SCHOOL_TOWN}  ·  {SCHOOL_TERM} {SCHOOL_YEAR}",
                                     size=sp(9), color=C_TXT3, height=dp(16)))
        self.add_widget(name_col)

        # Date
        self.add_widget(mk_label(datetime.now().strftime("%d %b\n%Y"), size=sp(9),
                                 color=C_TXT3, halign="right", height=dp(44),
                                 sh_x=None))
        self.children[0].size_hint_x=None; self.children[0].width=dp(52)

    def _r(self,*_):
        self._line.pos=(self.x,self.y); self._line.size=(self.width,dp(1))

# ════════════════════════════════════════════════════════════════
#  NAVIGATION BAR  (bottom tab bar)
# ════════════════════════════════════════════════════════════════
NAV_ITEMS=[
    ("🏠","Home",     "dashboard"),
    ("👨","Students", "students"),
    ("✏","Marks",    "marks"),
    ("📊","Reports",  "reports"),
    ("🏆","Rankings", "rankings"),
    ("📋","Notices",  "notices"),
    ("👩‍🏫","Staff",    "teachers"),
    ("ℹ","About",    "about"),
]

class NavBar(BoxLayout):
    def __init__(self, sm, **kw):
        kw.update(dict(orientation="horizontal", size_hint=(1,None), height=dp(58)))
        super().__init__(**kw)
        self.sm=sm
        paint_bg(self, C_BG1)
        with self.canvas.before:
            Color(*C_BORDER)
            self._top=Rectangle(pos=(self.x,self.y+self.height-dp(1)),
                                size=(self.width,dp(1)))
        self.bind(pos=self._r, size=self._r)
        self._btns={}
        for icon,label,scr in NAV_ITEMS:
            b=Button(text=f"{icon}\n{label}", font_size=sp(8),
                     background_color=(0,0,0,0), color=C_TXT3,
                     halign="center", bold=False)
            b._scr=scr
            b.bind(on_press=self._nav)
            self.add_widget(b)
            self._btns[scr]=b
        self._hl("dashboard")

    def _r(self,*_):
        self._top.pos=(self.x,self.y+self.height-dp(1))
        self._top.size=(self.width,dp(1))

    def _nav(self,b):
        self.sm.current=b._scr
        self._hl(b._scr)

    def _hl(self,active):
        for scr,b in self._btns.items():
            if scr==active:
                b.color=C_GOLD; b.bold=True
            else:
                b.color=C_TXT3; b.bold=False

# ════════════════════════════════════════════════════════════════
#  BASE SCREEN
# ════════════════════════════════════════════════════════════════
class Base(Screen):
    def __init__(self, app_ref, **kw):
        super().__init__(**kw)
        self.A=app_ref
        paint_bg(self, C_BG0)

    # convenience shortcuts
    @property
    def students(self): return self.A.data["students"]

    def go(self, scr):
        self.A.sm.current=scr
        self.A.nav._hl(scr)

    def ranked_students(self):
        return sorted(self.students,
                      key=lambda s: calc_avg(s["marks"]), reverse=True)

# ════════════════════════════════════════════════════════════════
#  SCREEN 1 ─ DASHBOARD
# ════════════════════════════════════════════════════════════════
class DashboardScreen(Base):
    def __init__(self,**kw):
        super().__init__(**kw)
        self._root=BoxLayout(orientation="vertical")
        self.add_widget(self._root)

    def on_pre_enter(self):
        self._root.clear_widgets()
        students=self.students
        total=len(students)
        avgs=[calc_avg(s["marks"]) for s in students]
        pass_c=sum(1 for a in avgs if a>=50)
        school_avg=round(sum(avgs)/total) if total else 0
        ranked=self.ranked_students()
        ww=[]

        # ── Welcome banner ────────────────────────────────────────────────────
        banner=BoxLayout(size_hint=(1,None), height=dp(72),
                         padding=[dp(14),dp(10)], spacing=dp(10))
        paint_bg(banner, C_BG2, dp(12))
        paint_border(banner, (*C_GOLD[:3],0.4), dp(1.5), dp(12))
        banner.add_widget(mk_label("🏫", size=sp(30), height=dp(52), sh_x=None))
        banner.children[0].size_hint_x=None; banner.children[0].width=dp(44)
        txt_col=BoxLayout(orientation="vertical")
        txt_col.add_widget(mk_label("Welcome Back!", size=sp(14), color=C_GOLD,
                                    bold=True, height=dp(24)))
        txt_col.add_widget(mk_label(f"{SCHOOL_NAME}  ·  {SCHOOL_TERM} {SCHOOL_YEAR}",
                                    size=sp(10), color=C_TXT3, height=dp(18)))
        banner.add_widget(txt_col)
        ww.append(banner)

        # ── Quick-action grid ─────────────────────────────────────────────────
        ww.append(section_title("⚡ Quick Actions"))
        qa=GridLayout(cols=3, size_hint=(1,None), height=dp(96), spacing=dp(8))
        actions=[
            ("➕\nEnroll",  "students", C_BLUE),
            ("✏\nMarks",   "marks",    C_GREEN),
            ("📊\nReport",  "reports",  C_AMBER),
            ("🏆\nRanks",   "rankings", C_GOLD),
            ("📋\nNotices", "notices",  C_PURPLE),
            ("👩‍🏫\nStaff",   "teachers", C_CYAN),
        ]
        for label,scr,col in actions:
            b=Button(text=label, font_size=sp(10), bold=True,
                     background_color=(0,0,0,0), color=col,
                     halign="center", size_hint=(1,1))
            paint_bg(b, (*col[:3],0.12), dp(10))
            paint_border(b, (*col[:3],0.30), dp(1), dp(10))
            b._scr=scr
            b.bind(on_press=lambda inst: self.go(inst._scr))
            qa.add_widget(b)
        ww.append(qa)

        # ── Stat cards ────────────────────────────────────────────────────────
        ww.append(section_title("📊 School Statistics"))
        g1=GridLayout(cols=2, size_hint=(1,None), height=dp(82), spacing=dp(8))
        g1.add_widget(stat_card("👨", total, "Total Students", C_BLUE))
        g1.add_widget(stat_card("✅", f"{round(pass_c/total*100) if total else 0}%",
                                "Pass Rate", C_GREEN))
        ww.append(g1)
        g2=GridLayout(cols=2, size_hint=(1,None), height=dp(82), spacing=dp(8))
        g2.add_widget(stat_card("📈", f"{school_avg}%", "School Average", C_AMBER))
        g2.add_widget(stat_card("👩‍🏫", len(TEACHERS), "Teaching Staff", C_PURPLE))
        ww.append(g2)

        # ── Top-student highlight ─────────────────────────────────────────────
        if ranked:
            top=ranked[0]; ta=calc_avg(top["marks"])
            tg,tc,_,_=get_grade(ta) if ta else ("—",C_TXT3,"","")
            card=BoxLayout(size_hint=(1,None), height=dp(66),
                           padding=[dp(12),dp(8)], spacing=dp(12))
            paint_bg(card, (*C_GOLD[:3],0.08), dp(12))
            paint_border(card, (*C_GOLD[:3],0.45), dp(1.5), dp(12))
            card.add_widget(mk_label("🥇", size=sp(30), height=dp(50), sh_x=None))
            card.children[0].size_hint_x=None; card.children[0].width=dp(44)
            ic=BoxLayout(orientation="vertical")
            ic.add_widget(mk_label(f"Top: {top['name']}", size=sp(13),
                                   color=C_GOLD, bold=True, height=dp(22)))
            ic.add_widget(mk_label(
                f"{top['form']} {top['stream']}  ·  Avg {ta}%  ·  Grade {tg}",
                size=sp(10), color=C_TXT3, height=dp(18)))
            card.add_widget(ic)
            ww.append(card)

        # ── Podium ────────────────────────────────────────────────────────────
        if len(ranked)>=3:
            ww.append(section_title("🏆 Top 3 Students"))
            pod=GridLayout(cols=3, size_hint=(1,None), height=dp(92), spacing=dp(8))
            for i,(medal,mc) in enumerate(zip(["🥇","🥈","🥉"],
                                              [C_GOLD,C_SILVER,C_BRONZE])):
                s=ranked[i]; a=calc_avg(s["marks"])
                g,c,_,_=get_grade(a) if a else ("—",C_TXT3,"","")
                cell=BoxLayout(orientation="vertical", padding=dp(6), spacing=dp(2))
                paint_bg(cell, (*mc[:3],0.08), dp(10))
                paint_border(cell, (*mc[:3],0.30), dp(1), dp(10))
                cell.add_widget(mk_label(medal, size=sp(20),
                                         halign="center", height=dp(26)))
                cell.add_widget(mk_label(s["name"].split()[0], size=sp(10),
                                         color=mc, bold=True, halign="center",
                                         height=dp(18)))
                cell.add_widget(mk_label(f"{a}% · {g}", size=sp(9),
                                         color=C_TXT3, halign="center", height=dp(14)))
                pod.add_widget(cell)
            ww.append(pod)

        # ── Subject averages ──────────────────────────────────────────────────
        ww.append(section_title("📚 Subject Averages"))
        for subj in SUBJECTS:
            vals=[s["marks"].get(subj,0) for s in students if s["marks"].get(subj) is not None]
            a=round(sum(vals)/len(vals)) if vals else 0
            ww.append(bar_chart_row(subj, a))

        # ── Fee collection ────────────────────────────────────────────────────
        if students:
            ww.append(section_title("💰 Fee Collection Summary"))
            total_exp=len(students)*45000
            total_paid=sum(s.get("fee_paid",0) for s in students)
            total_bal=total_exp-total_paid
            pct=round(total_paid/total_exp*100) if total_exp else 0
            g3=GridLayout(cols=3, size_hint=(1,None), height=dp(82), spacing=dp(8))
            g3.add_widget(stat_card("💰", f"KES {total_paid//1000}K",
                                    "Collected", C_GREEN))
            g3.add_widget(stat_card("❗", f"KES {total_bal//1000}K",
                                    "Outstanding", C_RED))
            g3.add_widget(stat_card("📊", f"{pct}%", "Collection Rate", C_TEAL))
            ww.append(g3)

        # ── Upcoming events ───────────────────────────────────────────────────
        ww.append(section_title("📅 Upcoming Events"))
        ev_colors={"sport":C_GREEN,"academic":C_BLUE,"admin":C_AMBER,"social":C_PURPLE}
        for ev in self.A.data.get("events",[])[:6]:
            col=ev_colors.get(ev.get("cat","admin"),C_TEAL)
            row=BoxLayout(size_hint=(1,None), height=dp(40),
                          padding=[dp(10),dp(4)], spacing=dp(10))
            paint_bg(row, C_BG2, dp(8))
            d=mk_label(ev["date"], size=sp(10), color=col, bold=True,
                       height=dp(32), sh_x=None)
            d.size_hint_x=None; d.width=dp(52)
            row.add_widget(d)
            row.add_widget(mk_sep((*col[:3],0.4), dp(2)))
            row.add_widget(mk_label(ev["event"], size=sp(11), color=C_TXT, height=dp(32)))
            ww.append(row)

        self._root.add_widget(make_scroll(ww))

# ════════════════════════════════════════════════════════════════
#  SCREEN 2 ─ STUDENTS
# ════════════════════════════════════════════════════════════════
class StudentsScreen(Base):
    def __init__(self,**kw):
        super().__init__(**kw)
        self._root=BoxLayout(orientation="vertical")
        self.add_widget(self._root)
        self._filter_form="All"

    def on_pre_enter(self):
        self._root.clear_widgets()
        self._build()

    def _build(self):
        ww=[]

        # ── Enroll card ───────────────────────────────────────────────────────
        ww.append(section_title("➕ Enroll New Student"))
        enroll_card=BoxLayout(orientation="vertical", size_hint=(1,None),
                              height=dp(210), padding=dp(12), spacing=dp(8))
        paint_bg(enroll_card, C_BG2, dp(12))

        self._name_inp=mk_input("Full Name (e.g. Brian Otieno)")
        enroll_card.add_widget(self._name_inp)

        r1=BoxLayout(size_hint=(1,None), height=dp(46), spacing=dp(8))
        self._form_sp=mk_spinner(FORMS,"Form 1")
        self._stream_sp=mk_spinner(STREAMS,"East")
        r1.add_widget(self._form_sp); r1.add_widget(self._stream_sp)
        enroll_card.add_widget(r1)

        r2=BoxLayout(size_hint=(1,None), height=dp(46), spacing=dp(8))
        self._house_sp=mk_spinner(HOUSES,"Moi House")
        self._dorm_sp=mk_spinner(DORMS,"Block A")
        r2.add_widget(self._house_sp); r2.add_widget(self._dorm_sp)
        enroll_card.add_widget(r2)

        r3=BoxLayout(size_hint=(1,None), height=dp(46), spacing=dp(8))
        r3.add_widget(mk_btn("✅ Enroll", self._enroll))
        r3.add_widget(mk_btn("🎲 Random Sample", self._add_sample,
                             bg=C_BG3, fg=C_TXT2))
        enroll_card.add_widget(r3)
        ww.append(enroll_card)

        # ── Filter tabs ───────────────────────────────────────────────────────
        ww.append(section_title("📋 Student Register",
                                f"{len(self.students)} students enrolled"))
        tab_row=BoxLayout(size_hint=(1,None), height=dp(38), spacing=dp(6))
        for f in ["All"]+FORMS:
            tab_row.add_widget(pill_btn(f, lambda _,ff=f: self._set_filter(ff),
                                        active=self._filter_form==f))
        ww.append(tab_row)

        # ── Student cards ─────────────────────────────────────────────────────
        ranked_map={s["id"]:i+1 for i,s in enumerate(self.ranked_students())}
        filtered=[s for s in self.students
                  if self._filter_form=="All" or s.get("form")==self._filter_form]
        for s in filtered:
            ww.append(self._student_card(s, ranked_map.get(s["id"],"—")))

        if not filtered:
            empty=BoxLayout(size_hint=(1,None), height=dp(80))
            paint_bg(empty, C_BG2, dp(10))
            empty.add_widget(mk_label("No students found.", color=C_TXT3,
                                      halign="center", height=dp(80)))
            ww.append(empty)

        self._root.add_widget(make_scroll(ww))

    def _student_card(self, s, rank):
        avg=calc_avg(s["marks"])
        g,col,_,_=get_grade(avg) if avg>0 else ("—",C_TXT3,"","")
        att=s.get("attendance",0)
        att_col=attendance_color(att)
        bal=s.get("fee_balance",0)
        fee_col_=fee_color(bal)

        root=BoxLayout(orientation="vertical", size_hint=(1,None),
                       height=dp(118), padding=[dp(12),dp(10)], spacing=dp(6))
        paint_bg(root, C_BG2, dp(12))
        paint_border(root, (*col[:3],0.20), dp(1), dp(12))

        # row 1: name + rank + grade
        top=BoxLayout(size_hint=(1,None), height=dp(26), spacing=dp(6))
        top.add_widget(mk_label(s["name"], size=sp(14), color=C_TXT,
                                bold=True, height=dp(26)))
        top.add_widget(mk_label(f"#{rank}", size=sp(10), color=C_GOLD,
                                halign="right", height=dp(26), sh_x=None))
        top.children[0].size_hint_x=None; top.children[0].width=dp(34)
        top.add_widget(badge(g, col))
        root.add_widget(top)

        # row 2: meta info
        meta=f"{s['form']} {s['stream']}  ·  {s.get('adm','—')}  ·  🏠 {s.get('house','—')}"
        root.add_widget(mk_label(meta, size=sp(9), color=C_TXT3, height=dp(16)))

        # row 3: indicators
        ind=BoxLayout(size_hint=(1,None), height=dp(20), spacing=dp(14))
        ind.add_widget(mk_label(f"📈 Avg: {avg}%", size=sp(9), color=col,
                                bold=True, height=dp(20), sh_x=None))
        ind.children[0].size_hint_x=None; ind.children[0].width=dp(80)
        ind.add_widget(mk_label(f"🗓 Att: {att}%", size=sp(9), color=att_col,
                                height=dp(20), sh_x=None))
        ind.children[0].size_hint_x=None; ind.children[0].width=dp(74)
        ind.add_widget(mk_label(f"💰 Bal: {f'KES {bal:,}' if bal else 'Paid ✓'}",
                                size=sp(9), color=fee_col_,
                                height=dp(20)))
        root.add_widget(ind)

        # row 4: action buttons
        btns=BoxLayout(size_hint=(1,None), height=dp(36), spacing=dp(6))
        sid=s["id"]
        actions=[
            ("✏ Marks",   lambda _,i=sid: self._go_marks(i),    C_BG3, C_CYAN),
            ("📊 Report",  lambda _,i=sid: self._go_report(i),   C_GOLD,C_BG0),
            ("📝 Edit",    lambda _,i=sid: self._edit_popup(i),  C_BG3, C_AMBER),
            ("💰 Fees",    lambda _,i=sid: self._fees_popup(i),  C_BG3, C_GREEN),
            ("🗑",         lambda _,i=sid: self._del_confirm(i), C_BG3, C_RED),
        ]
        for txt,cb,bg_c,fg_c in actions:
            b=mk_btn(txt, cb, bg=bg_c, fg=fg_c, height=dp(34), radius=dp(8),
                     size=sp(10), bold=False)
            btns.add_widget(b)
        root.add_widget(btns)
        return root

    def _set_filter(self,f):
        self._filter_form=f
        self._root.clear_widgets()
        self._build()

    def _enroll(self,_):
        name=self._name_inp.text.strip()
        if not name:
            popup_ok("Error","Enter student's full name.", C_RED); return
        nid=self.A.data["next_id"]
        self.A.data["next_id"]=nid+1
        adm=f"NBHS/{datetime.now().year}/{str(nid).zfill(3)}"
        self.A.data["students"].append({
            "id":nid,"name":name,
            "form":self._form_sp.text,"stream":self._stream_sp.text,
            "adm":adm,"house":self._house_sp.text,"dorm":self._dorm_sp.text,
            "marks":{},"attendance":100,"fee_paid":0,"fee_balance":45000,
        })
        save_data(self.A.data)
        self._name_inp.text=""
        popup_ok("Enrolled ✅",f"{name}\nAdm: {adm}")
        self.on_pre_enter()

    def _add_sample(self,_):
        used={s["name"] for s in self.students}
        pool=[n for n in KENYAN_NAMES if n not in used]
        name=random.choice(pool) if pool else f"Student {self.A.data['next_id']}"
        nid=self.A.data["next_id"]; self.A.data["next_id"]=nid+1
        marks={subj:random.randint(40,97) for subj in SUBJECTS}
        paid=random.choice([0,15000,30000,45000])
        self.A.data["students"].append({
            "id":nid,"name":name,
            "form":random.choice(FORMS),"stream":random.choice(STREAMS),
            "adm":f"NBHS/{datetime.now().year}/{str(nid).zfill(3)}",
            "house":random.choice(HOUSES),"dorm":random.choice(DORMS),
            "marks":marks,"attendance":random.randint(72,100),
            "fee_paid":paid,"fee_balance":45000-paid,
        })
        save_data(self.A.data)
        popup_ok("Added ✅",f"{name} added with sample data!")
        self.on_pre_enter()

    def _go_marks(self,sid):
        self.A.pending_marks_id=sid; self.go("marks")

    def _go_report(self,sid):
        self.A.pending_report_id=sid; self.go("reports")

    def _del_confirm(self,sid):
        s=next((x for x in self.students if x["id"]==sid),None)
        if not s: return
        popup_confirm("Delete Student",
                      f"Delete {s['name']}?\nThis cannot be undone.",
                      lambda: self._do_delete(sid))

    def _do_delete(self,sid):
        self.A.data["students"]=[s for s in self.students if s["id"]!=sid]
        save_data(self.A.data); self.on_pre_enter()

    def _edit_popup(self,sid):
        s=next((x for x in self.students if x["id"]==sid),None)
        if not s: return
        content=BoxLayout(orientation="vertical",padding=dp(14),spacing=dp(8))
        paint_bg(content,C_BG1)
        n_inp=mk_input("Name",s["name"])
        att_inp=mk_input("Attendance %",str(s.get("attendance",100)),number=True)
        h_sp=mk_spinner(HOUSES,s.get("house",HOUSES[0]))
        d_sp=mk_spinner(DORMS,s.get("dorm",DORMS[0]))
        for lbl_txt,widget in [("👤 Name:",n_inp),("🗓 Attendance %:",att_inp),
                                ("🏠 House:",h_sp),("🛏 Dorm:",d_sp)]:
            content.add_widget(mk_label(lbl_txt,size=sp(10),color=C_TXT3,height=dp(18)))
            content.add_widget(widget)
        ref=[None]
        def save_edit(_):
            nm=n_inp.text.strip()
            if nm: s["name"]=nm
            try: s["attendance"]=max(0,min(100,int(att_inp.text)))
            except: pass
            s["house"]=h_sp.text; s["dorm"]=d_sp.text
            save_data(self.A.data); ref[0].dismiss()
            popup_ok("Saved ✅","Student details updated.")
            self.on_pre_enter()
        content.add_widget(mk_btn("💾 Save Changes",save_edit))
        p=Popup(title=f"Edit — {s['name']}",content=content,
                size_hint=(0.92,None),height=dp(420),
                background_color=C_BG1,title_color=C_GOLD,
                title_size=sp(13),separator_color=C_BORDER)
        ref[0]=p; p.open()

    def _fees_popup(self,sid):
        s=next((x for x in self.students if x["id"]==sid),None)
        if not s: return
        paid=s.get("fee_paid",0); bal=s.get("fee_balance",45000)
        pct=round(paid/45000*100) if paid else 0
        content=BoxLayout(orientation="vertical",padding=dp(14),spacing=dp(8))
        paint_bg(content,C_BG1)
        content.add_widget(mk_label(s["name"],size=sp(14),color=C_GOLD,
                                    bold=True,height=dp(24)))
        content.add_widget(mk_label(f"Term Fees: KES 45,000",size=sp(11),
                                    color=C_TXT3,height=dp(20)))
        # progress bar
        pb_row=BoxLayout(size_hint=(1,None),height=dp(14))
        pb_bg=Widget(size_hint=(1,1))
        with pb_bg.canvas:
            Color(*C_BG3); RoundedRectangle(pos=pb_bg.pos,size=pb_bg.size,radius=[dp(7)])
        pb_row.add_widget(pb_bg)
        content.add_widget(pb_row)
        content.add_widget(mk_label(
            f"Paid: KES {paid:,}  ({pct}%)  |  Balance: KES {bal:,}",
            size=sp(11),color=C_GREEN if bal==0 else C_AMBER,bold=True,height=dp(22)))
        amt_inp=mk_input("Payment amount (KES)",number=True)
        content.add_widget(mk_label("Record Payment:",size=sp(10),color=C_TXT3,height=dp(18)))
        content.add_widget(amt_inp)
        ref=[None]
        def pay(_):
            try:
                amt=int(amt_inp.text)
                if amt<=0: raise ValueError
                s["fee_paid"]=min(45000,paid+amt)
                s["fee_balance"]=max(0,45000-s["fee_paid"])
                save_data(self.A.data); ref[0].dismiss()
                popup_ok("Payment Recorded ✅",
                         f"KES {amt:,} recorded.\nBalance: KES {s['fee_balance']:,}")
                self.on_pre_enter()
            except: popup_ok("Error","Enter a valid positive amount.",C_RED)
        btn_row=BoxLayout(size_hint=(1,None),height=dp(46),spacing=dp(8))
        btn_row.add_widget(mk_btn("💰 Record Payment",pay,bg=C_GREEN))
        btn_row.add_widget(mk_btn("🗑 Clear Balance",
                                  lambda _: self._clear_fees(s,ref),
                                  bg=C_BG3,fg=C_TXT2))
        content.add_widget(btn_row)
        p=Popup(title="Fee Management",content=content,
                size_hint=(0.90,None),height=dp(400),
                background_color=C_BG1,title_color=C_GOLD,
                title_size=sp(13),separator_color=C_BORDER)
        ref[0]=p; p.open()

    def _clear_fees(self,s,ref):
        ref[0].dismiss()
        popup_confirm("Clear Balance",
                      f"Mark {s['name']}\nas fully paid (KES 45,000)?",
                      lambda: (s.update({"fee_paid":45000,"fee_balance":0}),
                               save_data(self.A.data),
                               popup_ok("Done ✅","Fees cleared as fully paid."),
                               self.on_pre_enter()))

# ════════════════════════════════════════════════════════════════
#  SCREEN 3 ─ MARKS ENTRY
# ════════════════════════════════════════════════════════════════
class MarksScreen(Base):
    def __init__(self,**kw):
        super().__init__(**kw)
        self._root=BoxLayout(orientation="vertical")
        self.add_widget(self._root)
        self._sel_id=None
        self._inputs={}

    def on_pre_enter(self):
        self._root.clear_widgets()
        if getattr(self.A,"pending_marks_id",None):
            self._sel_id=self.A.pending_marks_id
            self.A.pending_marks_id=None
        self._build()

    def _build(self):
        students=self.students; ww=[]
        ww.append(section_title("✏ Enter / Edit Subject Marks"))

        names=[f"{s['name']}  ({s['form']} {s['stream']})" for s in students]
        cur=""
        if self._sel_id:
            st=next((s for s in students if s["id"]==self._sel_id),None)
            if st: cur=f"{st['name']}  ({st['form']} {st['stream']})"
        if not cur and names: cur=names[0]

        self._spin=mk_spinner(names,cur)
        self._spin.bind(text=self._pick_student)
        ww.append(self._spin)

        if not self._sel_id and students:
            self._sel_id=students[0]["id"]

        sel=next((s for s in students if s["id"]==self._sel_id),None)
        self._inputs={}

        if sel:
            # student info mini-card
            avg=calc_avg(sel["marks"]); g,col,_,_=get_grade(avg) if avg else ("—",C_TXT3,"","")
            info=BoxLayout(size_hint=(1,None),height=dp(44),
                           padding=[dp(10),dp(6)],spacing=dp(8))
            paint_bg(info,C_BG2,dp(10))
            info.add_widget(mk_label(f"📋 {sel['name']}",size=sp(12),color=C_GOLD,
                                     bold=True,height=dp(32)))
            info.add_widget(mk_label(f"Avg: {avg}%  ·  {g}",size=sp(11),
                                     color=col,bold=True,halign="right",height=dp(32),sh_x=None))
            info.children[0].size_hint_x=None; info.children[0].width=dp(100)
            ww.append(info)

            # term selector
            ww.append(mk_separator_label("📅 Select Exam Term:"))
            self._term_sp=mk_spinner(["Term 1","Term 2","Term 3","Mock Exam","KCSE Mock"],
                                     SCHOOL_TERM)
            ww.append(self._term_sp)
            ww.append(section_title("📚 Subject Marks (0 – 100)"))

            for subj in SUBJECTS:
                existing=sel["marks"].get(subj,"")
                row=BoxLayout(size_hint=(1,None),height=dp(52),spacing=dp(8))

                # subject label
                s_lbl=mk_label(subj,size=sp(11),color=C_TXT2,height=dp(52),sh_x=None)
                s_lbl.size_hint_x=None; s_lbl.width=dp(128)
                row.add_widget(s_lbl)

                inp=mk_input("",str(existing) if existing!="" else "",
                             height=dp(44),number=True)
                self._inputs[subj]=inp

                # live grade badge
                g_lbl=mk_label("",size=sp(11),color=C_TXT3,bold=True,
                               halign="center",height=dp(44),sh_x=None)
                g_lbl.size_hint_x=None; g_lbl.width=dp(40)
                if existing!="":
                    gv,gc,_,_=get_grade(int(existing))
                    g_lbl.text=gv; g_lbl.color=gc
                inp._gl=g_lbl
                inp.bind(text=lambda i,v,gl=g_lbl: self._live_grade(v,gl))
                row.add_widget(inp); row.add_widget(g_lbl)
                ww.append(row)

            # action row
            ww.append(mk_sep())
            ar=BoxLayout(size_hint=(1,None),height=dp(46),spacing=dp(8))
            ar.add_widget(mk_btn("💾 Save All Marks",self._save,bg=C_GOLD,fg=C_BG0))
            ar.add_widget(mk_btn("🎲 Auto-Fill",self._autofill,bg=C_BG3,fg=C_CYAN))
            ar.add_widget(mk_btn("🗑 Clear",self._clear_confirm,bg=C_BG3,fg=C_RED))
            ww.append(ar)

            # quick summary if marks exist
            if sel["marks"]:
                ww.append(section_title("📊 Current Summary"))
                g4=GridLayout(cols=3,size_hint=(1,None),height=dp(82),spacing=dp(8))
                pts=calc_pts_display(sel["marks"])
                mg,mgc=mean_grade(sel["marks"])
                pass_c=sum(1 for m in sel["marks"].values() if m>=50)
                g4.add_widget(stat_card("📈",f"{avg}%","Average",col))
                g4.add_widget(stat_card("⭐",f"{pts}pts","Total Points",C_AMBER))
                g4.add_widget(stat_card("📊",mg,"Mean Grade",mgc))
                ww.append(g4)
        else:
            ww.append(mk_label("No students enrolled yet. Go to Students → Enroll.",
                               color=C_TXT3,halign="center",height=dp(80)))

        self._root.add_widget(make_scroll(ww))

    def _live_grade(self,val,gl):
        try:
            n=int(val)
            if 0<=n<=100:
                g,c,_,_=get_grade(n); gl.text=g; gl.color=c
            else: gl.text="!"; gl.color=C_RED
        except: gl.text=""

    def _pick_student(self,spin,text):
        for s in self.students:
            if f"{s['name']}  ({s['form']} {s['stream']})"==text:
                self._sel_id=s["id"]; break
        self.on_pre_enter()

    def _save(self,_):
        sel=next((s for s in self.students if s["id"]==self._sel_id),None)
        if not sel: return
        for subj,inp in self._inputs.items():
            v=inp.text.strip()
            if v:
                try:
                    n=int(v)
                    if 0<=n<=100: sel["marks"][subj]=n
                    else: popup_ok("Error",f"{subj}: mark must be 0–100",C_RED); return
                except: popup_ok("Error",f"Invalid value for {subj}",C_RED); return
        save_data(self.A.data)
        popup_ok("Saved ✅",f"All marks saved for\n{sel['name']}!")

    def _autofill(self,_):
        for inp in self._inputs.values():
            inp.text=str(random.randint(45,97))

    def _clear_confirm(self,_):
        sel=next((s for s in self.students if s["id"]==self._sel_id),None)
        if not sel: return
        popup_confirm("Clear Marks",f"Clear ALL marks for\n{sel['name']}?",
                      lambda: self._do_clear(sel))

    def _do_clear(self,sel):
        sel["marks"]={}; save_data(self.A.data); self.on_pre_enter()


def mk_separator_label(text):
    return mk_label(text, size=sp(10), color=C_TXT3, height=dp(22))

def calc_pts_display(marks):
    return sum(get_grade(m)[3] for m in marks.values())

# ════════════════════════════════════════════════════════════════
#  SCREEN 4 ─ REPORT CARDS
# ════════════════════════════════════════════════════════════════
class ReportsScreen(Base):
    def __init__(self,**kw):
        super().__init__(**kw)
        self._root=BoxLayout(orientation="vertical")
        self.add_widget(self._root)
        self._sel_id=None

    def on_pre_enter(self):
        self._root.clear_widgets()
        if getattr(self.A,"pending_report_id",None):
            self._sel_id=self.A.pending_report_id
            self.A.pending_report_id=None
        if self._sel_id: self._show_report()
        else: self._show_list()

    def _show_list(self):
        ranked=self.ranked_students()
        ww=[section_title("📊 Report Cards",
                          "Tap a student to view their full report")]
        medals=["🥇","🥈","🥉"]
        for i,s in enumerate(ranked):
            avg=calc_avg(s["marks"])
            g,col,_,_=get_grade(avg) if avg>0 else ("—",C_TXT3,"","")
            row=BoxLayout(size_hint=(1,None),height=dp(56),
                          padding=[dp(12),dp(6)],spacing=dp(10))
            paint_bg(row,C_BG2,dp(10))
            paint_border(row,(*col[:3],0.18),dp(1),dp(10))
            # medal/rank
            rank_lbl=mk_label(medals[i] if i<3 else f"#{i+1}",
                              size=sp(18) if i<3 else sp(11),
                              color=[C_GOLD,C_SILVER,C_BRONZE][i] if i<3 else C_TXT3,
                              height=dp(44),sh_x=None)
            rank_lbl.size_hint_x=None; rank_lbl.width=dp(36)
            row.add_widget(rank_lbl)
            info=BoxLayout(orientation="vertical",size_hint=(1,1))
            info.add_widget(mk_label(s["name"],size=sp(13),color=C_TXT,
                                     bold=True,height=dp(24)))
            info.add_widget(mk_label(f"{s['form']} {s['stream']}  ·  {s.get('adm','—')}",
                                     size=sp(9),color=C_TXT3,height=dp(16)))
            row.add_widget(info)
            score=BoxLayout(orientation="vertical",size_hint=(None,1),width=dp(68))
            score.add_widget(mk_label(f"{avg}%",size=sp(17),color=col,
                                      bold=True,halign="right",height=dp(26)))
            score.add_widget(mk_label(g,size=sp(10),color=col,
                                      halign="right",height=dp(16)))
            row.add_widget(score)
            b=Button(size_hint=(1,1),background_color=(0,0,0,0))
            b._sid=s["id"]
            b.bind(on_press=lambda inst: self._select(inst._sid))
            row.add_widget(b)
            # make the button overlay invisible but functional
            ww.append(row)
            btn_w=mk_btn("View →",lambda _,sid=s["id"]: self._select(sid),
                         bg=(*col[:3],0.15),fg=col,height=dp(30),radius=dp(8),
                         size=sp(10),bold=False)
            ww.append(btn_w)

        self._root.add_widget(make_scroll(ww))

    def _select(self,sid):
        self._sel_id=sid
        self._root.clear_widgets()
        self._show_report()

    def _show_report(self):
        students=self.students
        ranked=self.ranked_students()
        sel=next((s for s in students if s["id"]==self._sel_id),None)
        if not sel: self._sel_id=None; self._show_list(); return

        avg=calc_avg(sel["marks"])
        g,col,remarks,_=get_grade(avg) if avg>0 else ("—",C_TXT3,"Pending","")
        pos=next((i+1 for i,s in enumerate(ranked) if s["id"]==sel["id"]),"—")
        pts=calc_pts_display(sel["marks"])
        mg,mgc=mean_grade(sel["marks"])
        pass_c=sum(1 for m in sel["marks"].values() if m>=50)
        fail_c=len(sel["marks"])-pass_c

        ww=[]
        ww.append(mk_btn("← Back to List",
                         lambda _: self._go_back(),
                         bg=C_BG3,fg=C_TXT2,height=dp(38),radius=dp(8)))

        # ── Report header ─────────────────────────────────────────────────────
        hdr=BoxLayout(orientation="vertical",size_hint=(1,None),
                      height=dp(120),padding=[dp(14),dp(10)],spacing=dp(4))
        paint_bg(hdr,C_BG2,dp(12))
        paint_border(hdr,(*C_GOLD[:3],0.40),dp(1.5),dp(12))
        hdr.add_widget(mk_label("🏫  NAKEEL BOYS HIGH SCHOOL",size=sp(15),
                                color=C_GOLD,bold=True,halign="center",height=dp(26)))
        hdr.add_widget(mk_label("P.O. Box 1234-20100, Nakuru  ·  051-221-0001  ·  info@nakeel.sc.ke",
                                size=sp(8),color=C_TXT3,halign="center",height=dp(14)))
        hdr.add_widget(mk_sep((*C_BORDER[:3],0.5)))
        hdr.add_widget(mk_label(f"ACADEMIC REPORT CARD  —  {SCHOOL_TERM} {SCHOOL_YEAR}",
                                size=sp(10),color=C_TXT2,halign="center",height=dp(18)))
        hdr.add_widget(mk_label(
            f"Name: {sel['name']}   |   Adm: {sel.get('adm','—')}   |   {sel['form']} {sel['stream']}",
            size=sp(9),color=C_TXT3,halign="center",height=dp(16)))
        hdr.add_widget(mk_label(
            f"House: {sel.get('house','—')}   |   Dorm: {sel.get('dorm','—')}   |   Att: {sel.get('attendance',0)}%",
            size=sp(9),color=C_TXT3,halign="center",height=dp(16)))
        ww.append(hdr)

        # ── Summary ───────────────────────────────────────────────────────────
        r1=GridLayout(cols=3,size_hint=(1,None),height=dp(82),spacing=dp(8))
        r1.add_widget(stat_card("📈",f"{avg}%","Overall Avg",col))
        r1.add_widget(stat_card("🎓",g,"Grade",col))
        r1.add_widget(stat_card("🏆",f"#{pos}/{len(students)}","Position",C_GOLD))
        ww.append(r1)
        r2=GridLayout(cols=3,size_hint=(1,None),height=dp(82),spacing=dp(8))
        r2.add_widget(stat_card("⭐",f"{pts}pts","Total Points",C_AMBER))
        r2.add_widget(stat_card("📊",mg,"Mean Grade",mgc))
        r2.add_widget(stat_card("🗓",f"{sel.get('attendance',0)}%","Attendance",
                                attendance_color(sel.get("attendance",0))))
        ww.append(r2)
        r3=GridLayout(cols=2,size_hint=(1,None),height=dp(68),spacing=dp(8))
        r3.add_widget(stat_card("✅",pass_c,"Subjects Passed",C_GREEN,height=dp(68)))
        r3.add_widget(stat_card("❌",fail_c,"Subjects Failed",C_RED,height=dp(68)))
        ww.append(r3)

        # ── Bar chart ─────────────────────────────────────────────────────────
        ww.append(section_title("📊 Subject Performance Graph"))
        for subj,mark in sel["marks"].items():
            _,c,_,_=get_grade(mark)
            ww.append(bar_chart_row(subj,mark))

        # ── Detailed table ────────────────────────────────────────────────────
        ww.append(section_title("📋 Detailed Results Table"))
        tbl_hdr=BoxLayout(size_hint=(1,None),height=dp(30),
                          padding=[dp(6),0],spacing=dp(4))
        paint_bg(tbl_hdr,C_BG3,dp(6))
        for h,w_ in [("Subject",dp(120)),("Teacher",dp(90)),("Mark",dp(48)),("Grade",dp(44)),("Status",dp(54))]:
            l=mk_label(h,size=sp(9),color=C_GOLD,bold=True,halign="center",
                       height=dp(30),sh_x=None)
            l.size_hint_x=None; l.width=w_
            tbl_hdr.add_widget(l)
        ww.append(tbl_hdr)

        for subj,mark in sel["marks"].items():
            g2,col2,_,_=get_grade(mark)
            teacher=next((t["name"].split()[-1] for t in TEACHERS
                         if t["subject"]==subj),"—")
            status="✅ Pass" if mark>=50 else "❌ Fail"
            s_col=C_GREEN if mark>=50 else C_RED
            row=BoxLayout(size_hint=(1,None),height=dp(36),
                          padding=[dp(6),dp(2)],spacing=dp(4))
            paint_bg(row,C_BG2 if list(sel["marks"].keys()).index(subj)%2==0 else C_BG1,dp(0))
            for txt,w_,co in [
                (subj[:14],dp(120),C_TXT),
                (teacher[:12],dp(90),C_TXT3),
                (f"{mark}%",dp(48),col2),
                (g2,dp(44),col2),
                (status,dp(54),s_col),
            ]:
                l=mk_label(txt,size=sp(9),color=co,bold=(co!=C_TXT3),
                           halign="center",height=dp(32),sh_x=None)
                l.size_hint_x=None; l.width=w_
                row.add_widget(l)
            ww.append(row)
        ww.append(mk_sep())

        # ── Teacher comment ───────────────────────────────────────────────────
        ww.append(section_title("✍ Class Teacher's Comment"))
        comment_map=[
            (80,"Outstanding performance this term! {name} consistently demonstrates exceptional academic dedication and intellectual curiosity. A model student whose work ethic and results are commendable. Highly recommended to maintain this trajectory."),
            (70,"Very good performance displayed by {name} this term. Shows strong understanding across most subjects. With continued focus and deliberate practice, excellence is within reach. Keep up the excellent work."),
            (60,"{name} has performed satisfactorily this term. There is evident potential that needs to be fully unlocked. We encourage more consistent study habits, active classroom participation, and revision of weaker subjects."),
            (50,"{name} has shown some improvement but still requires significant effort. We recommend dedicated revision sessions, seeking help from subject teachers, and a structured study timetable."),
            (0,"{name} requires urgent academic intervention this term. We strongly recommend immediate extra coaching, daily supervised revision, and close parental involvement to turn results around next term."),
        ]
        comment=""
        for threshold,template in comment_map:
            if avg>=threshold:
                comment=template.format(name=sel["name"].split()[0]); break

        c_lbl=Label(text=comment,font_size=sp(11),color=C_TXT2,
                    halign="left",valign="top",size_hint=(1,None),
                    text_size=(Window.width-dp(28),None))
        c_lbl.bind(texture_size=lambda i,v: setattr(i,"height",v[1]+dp(12)))
        ww.append(c_lbl)

        # ── Principal's remarks ───────────────────────────────────────────────
        ww.append(section_title("📜 Principal's Remarks"))
        principal_remark = (
            "This student has demonstrated the qualities we pride ourselves on at Nakeel Boys. Keep striving for excellence."
            if avg >= 70 else
            "We believe in this student's potential. Greater effort and discipline will yield better results next term."
        )
        pr_lbl=Label(text=principal_remark,font_size=sp(11),color=C_TXT3,
                     halign="left",valign="top",size_hint=(1,None),
                     text_size=(Window.width-dp(28),None))
        pr_lbl.bind(texture_size=lambda i,v: setattr(i,"height",v[1]+dp(10)))
        ww.append(pr_lbl)

        # ── Next term info ────────────────────────────────────────────────────
        ww.append(section_title("📅 Next Term Information"))
        next_info=[
            ("📅 Next Term Opens","4th August 2025"),
            ("🕖 Reporting Time","7:00 AM"),
            ("💰 Fees Payable","KES 45,000"),
            ("⚠ Note","Full fees by end of Week 1"),
        ]
        for lbl_txt,val in next_info:
            ww.append(icon_stat_row("",lbl_txt,val,C_GOLD_LT))

        # ── Signature block ───────────────────────────────────────────────────
        ww.append(mk_sep())
        sig=GridLayout(cols=3,size_hint=(1,None),height=dp(64),spacing=dp(12))
        for sig_name in ["Class Teacher","Deputy Principal","Parent / Guardian"]:
            col_b=BoxLayout(orientation="vertical",spacing=dp(4))
            col_b.add_widget(mk_sep(C_TXT3))
            col_b.add_widget(mk_label("Date: ___________",size=sp(8),
                                      color=C_TXT3,height=dp(16)))
            col_b.add_widget(mk_label(sig_name,size=sp(9),color=C_TXT3,
                                      halign="center",height=dp(20)))
            sig.add_widget(col_b)
        ww.append(sig)

        # Share button
        ww.append(mk_btn("📤 Share / Print Report",
                         lambda _: popup_ok("Share Report",
                                            "To share:\n• Screenshot this report\n• Send via WhatsApp or Email\n• Print via your phone's print option",
                                            C_BLUE),
                         bg=C_BLUE,fg=C_TXT))

        self._root.add_widget(make_scroll(ww))

    def _go_back(self):
        self._sel_id=None
        self._root.clear_widgets()
        self._show_list()

# ════════════════════════════════════════════════════════════════
#  SCREEN 5 ─ RANKINGS
# ════════════════════════════════════════════════════════════════
class RankingsScreen(Base):
    def __init__(self,**kw):
        super().__init__(**kw)
        self._root=BoxLayout(orientation="vertical")
        self.add_widget(self._root)
        self._filter="All"

    def on_pre_enter(self):
        self._root.clear_widgets()
        self._build()

    def _build(self):
        students=self.students
        if self._filter!="All":
            pool=[s for s in students if s.get("form")==self._filter]
        else:
            pool=students
        ranked=sorted(pool,key=lambda s: calc_avg(s["marks"]),reverse=True)

        ww=[section_title("🏆 Rankings & Positions",
                          f"Sorted by overall average — {SCHOOL_TERM} {SCHOOL_YEAR}")]

        # Filter tabs
        tabs=BoxLayout(size_hint=(1,None),height=dp(38),spacing=dp(6))
        for f in ["All"]+FORMS:
            tabs.add_widget(pill_btn(f,lambda _,ff=f: self._set_filter(ff),
                                     active=self._filter==f))
        ww.append(tabs)

        # Stats for filtered
        total=len(ranked)
        passing=sum(1 for s in ranked if calc_avg(s["marks"])>=50)
        g_s=GridLayout(cols=3,size_hint=(1,None),height=dp(82),spacing=dp(8))
        g_s.add_widget(stat_card("👨",total,"In Class",C_BLUE))
        g_s.add_widget(stat_card("✅",passing,"Passing",C_GREEN))
        g_s.add_widget(stat_card("❌",total-passing,"Failing",C_RED))
        ww.append(g_s)

        medals=["🥇","🥈","🥉"]; mc=[C_GOLD,C_SILVER,C_BRONZE]
        for i,s in enumerate(ranked):
            avg=calc_avg(s["marks"])
            g,col,_,_=get_grade(avg) if avg>0 else ("—",C_TXT3,"","")
            pts=calc_pts_display(s["marks"])
            mg,mgc=mean_grade(s["marks"])
            m_col=mc[i] if i<3 else C_TXT3
            medal=medals[i] if i<3 else f"#{i+1}"

            card=BoxLayout(size_hint=(1,None),height=dp(78),
                           padding=[dp(10),dp(8)],spacing=dp(8))
            paint_bg(card,C_BG2,dp(12))
            if i<3:
                paint_border(card,(*m_col[:3],0.35),dp(1.5),dp(12))

            # Medal/rank col
            rank_col=BoxLayout(orientation="vertical",size_hint=(None,1),width=dp(42))
            rank_col.add_widget(mk_label(medal,size=sp(20) if i<3 else sp(11),
                                         color=m_col,halign="center",height=dp(30)))
            rank_col.add_widget(mk_label(f"{pts}pts",size=sp(8),color=C_TXT3,
                                         halign="center",height=dp(18)))
            card.add_widget(rank_col)

            # Info col
            info=BoxLayout(orientation="vertical",size_hint=(1,1),spacing=dp(2))
            info.add_widget(mk_label(s["name"],size=sp(13),color=C_TXT,
                                     bold=True,height=dp(22)))
            info.add_widget(mk_label(f"{s['form']} {s['stream']}  ·  {s.get('adm','—')}",
                                     size=sp(9),color=C_TXT3,height=dp(16)))
            info.add_widget(mk_label(get_remarks(avg) if avg else "No marks",
                                     size=sp(9),color=col,height=dp(14)))
            card.add_widget(info)

            # Score col
            score=BoxLayout(orientation="vertical",size_hint=(None,1),width=dp(66))
            score.add_widget(mk_label(f"{avg}%",size=sp(18),color=col,
                                      bold=True,halign="center",height=dp(28)))
            score.add_widget(mk_label(g,size=sp(11),color=col,
                                      halign="center",height=dp(18)))
            score.add_widget(mk_label(mg,size=sp(9),color=mgc,
                                      halign="center",height=dp(14)))
            card.add_widget(score)
            ww.append(card)

        # Subject pass rates
        if students:
            ww.append(section_title("📚 Subject Pass Rates"))
            for subj in SUBJECTS:
                marks=[s["marks"].get(subj,0) for s in students
                       if s["marks"].get(subj) is not None]
                if marks:
                    pr=round(sum(1 for m in marks if m>=50)/len(marks)*100)
                    ww.append(bar_chart_row(subj,pr))

        self._root.add_widget(make_scroll(ww))

    def _set_filter(self,f):
        self._filter=f
        self._root.clear_widgets()
        self._build()

# ════════════════════════════════════════════════════════════════
#  SCREEN 6 ─ NOTICES
# ════════════════════════════════════════════════════════════════
class NoticesScreen(Base):
    def __init__(self,**kw):
        super().__init__(**kw)
        self._root=BoxLayout(orientation="vertical")
        self.add_widget(self._root)

    def on_pre_enter(self):
        self._root.clear_widgets()
        self._build()

    def _build(self):
        ww=[section_title("📋 Notices & Announcements")]
        ww.append(mk_btn("➕ Post New Notice",self._post_popup,
                         bg=C_PURPLE,fg=C_TXT))

        pcol={"high":C_RED,"medium":C_AMBER,"low":C_GREEN}
        pico={"high":"🔴","medium":"🟡","low":"🟢"}

        for notice in self.A.data.get("notices",[]):
            pc=pcol.get(notice.get("priority","low"),C_TEAL)
            pi=pico.get(notice.get("priority","low"),"🔵")
            c=BoxLayout(orientation="vertical",size_hint=(1,None),
                        padding=[dp(12),dp(10)],spacing=dp(6))
            paint_bg(c,C_BG2,dp(12))
            paint_border(c,(*pc[:3],0.25),dp(1),dp(12))

            top=BoxLayout(size_hint=(1,None),height=dp(24),spacing=dp(8))
            top.add_widget(mk_label(f"{pi} {notice['title']}",size=sp(13),
                                    color=C_TXT,bold=True,height=dp(24)))
            top.add_widget(mk_label(notice.get("date",""),size=sp(9),
                                    color=C_TXT3,halign="right",height=dp(24),sh_x=None))
            top.children[0].size_hint_x=None; top.children[0].width=dp(80)
            c.add_widget(top)

            bl=Label(text=notice["body"],font_size=sp(11),color=C_TXT2,
                     halign="left",valign="top",size_hint=(1,None),
                     text_size=(Window.width-dp(44),None))
            bl.bind(texture_size=lambda i,v: setattr(i,"height",v[1]+dp(4)))
            c.add_widget(bl)
            c.add_widget(mk_label(f"Priority: {notice.get('priority','low').upper()}",
                                  size=sp(9),color=pc,height=dp(16)))
            c.bind(minimum_height=c.setter("height"))
            ww.append(c)

        # Calendar
        ww.append(section_title("📅 School Calendar & Events"))
        ww.append(mk_btn("➕ Add Event",self._add_event_popup,
                         bg=C_BG3,fg=C_CYAN,height=dp(38),radius=dp(8)))
        ev_col={"sport":C_GREEN,"academic":C_BLUE,"admin":C_AMBER,"social":C_PURPLE}
        for ev in self.A.data.get("events",[]):
            col=ev_col.get(ev.get("cat","admin"),C_TEAL)
            row=BoxLayout(size_hint=(1,None),height=dp(42),
                          padding=[dp(10),dp(4)],spacing=dp(10))
            paint_bg(row,C_BG2,dp(8))
            d=mk_label(ev["date"],size=sp(10),color=col,bold=True,
                       height=dp(34),sh_x=None)
            d.size_hint_x=None; d.width=dp(52)
            row.add_widget(d)
            sep_v=Widget(size_hint=(None,1),width=dp(2))
            with sep_v.canvas:
                Color(*col[:3],0.4)
                sep_v._r=Rectangle(pos=sep_v.pos,size=sep_v.size)
            sep_v.bind(pos=lambda i,v: setattr(i._r,"pos",v),
                       size=lambda i,v: setattr(i._r,"size",v))
            row.add_widget(sep_v)
            row.add_widget(mk_label(ev["event"],size=sp(11),color=C_TXT,height=dp(34)))
            cat_lbl=mk_label(ev.get("cat","").upper(),size=sp(8),color=col,
                             halign="right",height=dp(34),sh_x=None)
            cat_lbl.size_hint_x=None; cat_lbl.width=dp(60)
            row.add_widget(cat_lbl)
            ww.append(row)

        self._root.add_widget(make_scroll(ww))

    def _post_popup(self,_):
        content=BoxLayout(orientation="vertical",padding=dp(14),spacing=dp(8))
        paint_bg(content,C_BG1)
        t_inp=mk_input("Notice Title e.g. 'Sports Day'")
        b_inp=mk_input("Notice body / details...",multiline=True,height=dp(90))
        p_sp=mk_spinner(["high","medium","low"],"medium")
        for lbl_,w_ in [("📢 Title:",t_inp),("📝 Body:",b_inp),("⚠ Priority:",p_sp)]:
            content.add_widget(mk_label(lbl_,size=sp(10),color=C_TXT3,height=dp(20)))
            content.add_widget(w_)
        ref=[None]
        def post(_):
            t=t_inp.text.strip(); b=b_inp.text.strip()
            if not t or not b:
                popup_ok("Error","Please fill both title and body.",C_RED); return
            self.A.data.setdefault("notices",[]).insert(0,{
                "date":datetime.now().strftime("%d %b %Y"),
                "title":t,"body":b,"priority":p_sp.text,
            })
            save_data(self.A.data); ref[0].dismiss()
            popup_ok("Posted ✅","Notice posted successfully!")
            self.on_pre_enter()
        content.add_widget(mk_btn("📋 Post Notice",post,bg=C_PURPLE))
        p=Popup(title="Post New Notice",content=content,
                size_hint=(0.92,None),height=dp(420),
                background_color=C_BG1,title_color=C_GOLD,
                title_size=sp(13),separator_color=C_BORDER)
        ref[0]=p; p.open()

    def _add_event_popup(self,_):
        content=BoxLayout(orientation="vertical",padding=dp(14),spacing=dp(8))
        paint_bg(content,C_BG1)
        d_inp=mk_input("Date e.g. '15 Jul'")
        e_inp=mk_input("Event name")
        c_sp=mk_spinner(["academic","sport","admin","social"],"academic")
        for lbl_,w_ in [("📅 Date:",d_inp),("📌 Event:",e_inp),("🏷 Category:",c_sp)]:
            content.add_widget(mk_label(lbl_,size=sp(10),color=C_TXT3,height=dp(20)))
            content.add_widget(w_)
        ref=[None]
        def add(_):
            d=d_inp.text.strip(); e=e_inp.text.strip()
            if not d or not e:
                popup_ok("Error","Fill date and event name.",C_RED); return
            self.A.data.setdefault("events",[]).append(
                {"date":d,"event":e,"cat":c_sp.text})
            save_data(self.A.data); ref[0].dismiss()
            popup_ok("Added ✅","Event added to calendar!")
            self.on_pre_enter()
        content.add_widget(mk_btn("📅 Add Event",add,bg=C_CYAN,fg=C_BG0))
        p=Popup(title="Add Calendar Event",content=content,
                size_hint=(0.90,None),height=dp(340),
                background_color=C_BG1,title_color=C_GOLD,
                title_size=sp(13),separator_color=C_BORDER)
        ref[0]=p; p.open()

# ════════════════════════════════════════════════════════════════
#  SCREEN 7 ─ TEACHERS
# ════════════════════════════════════════════════════════════════
class TeachersScreen(Base):
    def __init__(self,**kw):
        super().__init__(**kw)
        self._root=BoxLayout(orientation="vertical")
        self.add_widget(self._root)

    def on_pre_enter(self):
        self._root.clear_widgets()
        self._build()

    def _build(self):
        ww=[section_title("👩‍🏫 Teaching Staff Directory",
                          f"{len(TEACHERS)} subject teachers")]

        for t in TEACHERS:
            icon="👨" if t["name"].startswith(("Mr","Dr")) else "👩"
            c=BoxLayout(size_hint=(1,None),height=dp(96),
                        padding=[dp(12),dp(8)],spacing=dp(10))
            paint_bg(c,C_BG2,dp(12))

            # Avatar circle
            av=Widget(size_hint=(None,None),size=(dp(46),dp(46)))
            with av.canvas:
                Color(*C_BLUE[:3],0.20)
                Ellipse(pos=(av.x,av.y),size=(dp(46),dp(46)))
            av_lbl=mk_label(icon,size=sp(24),halign="center",
                            height=dp(46),sh_x=None)
            av_lbl.size_hint_x=None; av_lbl.width=dp(46)

            info=BoxLayout(orientation="vertical",size_hint=(1,1),spacing=dp(2))
            info.add_widget(mk_label(t["name"],size=sp(13),color=C_TXT,
                                     bold=True,height=dp(22)))
            info.add_widget(mk_label(f"📚 {t['subject']}",size=sp(10),
                                     color=C_GOLD,height=dp(16)))
            info.add_widget(mk_label(f"🎓 {t['qual']}  ·  ⏱ {t['exp']}",
                                     size=sp(9),color=C_TXT3,height=dp(14)))
            info.add_widget(mk_label(f"📞 {t['phone']}  ·  ✉ {t['email']}",
                                     size=sp(8),color=C_CYAN,height=dp(14)))
            c.add_widget(av_lbl)
            c.add_widget(info)

            # Action buttons
            acts=BoxLayout(orientation="vertical",size_hint=(None,1),
                           width=dp(76),spacing=dp(4))
            acts.add_widget(mk_btn("📊 Stats",
                                   lambda _,tt=t: self._teacher_stats(tt),
                                   bg=C_BG3,fg=C_CYAN,height=dp(32),
                                   radius=dp(8),size=sp(10),bold=False))
            acts.add_widget(mk_btn("📞 Contact",
                                   lambda _,tt=t: popup_ok("Contact",
                                       f"Name: {tt['name']}\nPhone: {tt['phone']}\nEmail: {tt['email']}",
                                       C_CYAN),
                                   bg=C_BG3,fg=C_GREEN,height=dp(32),
                                   radius=dp(8),size=sp(10),bold=False))
            c.add_widget(acts)
            ww.append(c)

        # ── Admin contacts ────────────────────────────────────────────────────
        ww.append(section_title("🏛 Administration Contacts"))
        for role,name,phone in ADMIN_STAFF:
            row=BoxLayout(size_hint=(1,None),height=dp(46),
                          padding=[dp(10),dp(6)],spacing=dp(8))
            paint_bg(row,C_BG2,dp(8))
            row.add_widget(mk_label(role,size=sp(10),color=C_GOLD,
                                    height=dp(34),sh_x=None))
            row.children[0].size_hint_x=None; row.children[0].width=dp(110)
            row.add_widget(mk_label(name,size=sp(11),color=C_TXT,
                                    bold=True,height=dp(34)))
            row.add_widget(mk_label(phone,size=sp(10),color=C_CYAN,
                                    halign="right",height=dp(34),sh_x=None))
            row.children[0].size_hint_x=None; row.children[0].width=dp(90)
            ww.append(row)

        # ── School timetable notice ───────────────────────────────────────────
        ww.append(section_title("🕐 School Day Schedule"))
        schedule=[
            ("06:00","Morning Preps & Assembly"),("07:00","Lesson 1 & 2"),
            ("08:40","Lesson 3 & 4"),("10:20","Short Break (20 min)"),
            ("10:40","Lesson 5 & 6"),("12:20","Lunch Break (40 min)"),
            ("13:00","Lesson 7 & 8"),("14:40","Games / Club Activities"),
            ("16:00","Evening Preps"),("20:00","Lights Out"),
        ]
        for time_,act in schedule:
            row=BoxLayout(size_hint=(1,None),height=dp(36),
                          padding=[dp(8),dp(4)],spacing=dp(10))
            paint_bg(row,C_BG2 if schedule.index((time_,act))%2==0 else C_BG1,dp(6))
            t_lbl=mk_label(time_,size=sp(10),color=C_GOLD,bold=True,
                           height=dp(28),sh_x=None)
            t_lbl.size_hint_x=None; t_lbl.width=dp(50)
            row.add_widget(t_lbl)
            row.add_widget(mk_label(act,size=sp(11),color=C_TXT,height=dp(28)))
            ww.append(row)

        self._root.add_widget(make_scroll(ww))

    def _teacher_stats(self,teacher):
        students=self.students; subj=teacher["subject"]
        marks=[s["marks"].get(subj) for s in students if s["marks"].get(subj) is not None]
        content=BoxLayout(orientation="vertical",padding=dp(14),spacing=dp(8))
        paint_bg(content,C_BG1)
        content.add_widget(mk_label(teacher["name"],size=sp(14),color=C_GOLD,
                                    bold=True,height=dp(24)))
        content.add_widget(mk_label(f"Subject: {subj}",size=sp(11),color=C_TXT3,height=dp(20)))
        if marks:
            avg=round(sum(marks)/len(marks))
            passing=sum(1 for m in marks if m>=50)
            g,col,_,_=get_grade(avg)
            for label,val,color in [
                ("Students Taught",len(marks),C_TXT),
                ("Class Average",f"{avg}%",col),
                ("Pass Rate",f"{round(passing/len(marks)*100)}%",C_GREEN),
                ("Highest Mark",f"{max(marks)}%",C_GREEN),
                ("Lowest Mark",f"{min(marks)}%",C_RED),
                ("Mean Grade",g,col),
            ]:
                row=BoxLayout(size_hint=(1,None),height=dp(30))
                row.add_widget(mk_label(label+":",size=sp(11),color=C_TXT3,
                                        height=dp(30),sh_x=None))
                row.children[0].size_hint_x=None; row.children[0].width=dp(140)
                row.add_widget(mk_label(str(val),size=sp(12),color=color,
                                        bold=True,height=dp(30)))
                content.add_widget(row)
        else:
            content.add_widget(mk_label("No marks recorded for this subject.",
                                        color=C_TXT3,halign="center",height=dp(50)))
        ref=[None]
        content.add_widget(mk_btn("Close",lambda _: ref[0].dismiss(),
                                  bg=C_BG3,fg=C_TXT2))
        p=Popup(title=f"Stats: {teacher['subject']}",content=content,
                size_hint=(0.88,None),height=dp(380),
                background_color=C_BG1,title_color=C_GOLD,
                title_size=sp(13),separator_color=C_BORDER)
        ref[0]=p; p.open()

# ════════════════════════════════════════════════════════════════
#  SCREEN 8 ─ ABOUT
# ════════════════════════════════════════════════════════════════
class AboutScreen(Base):
    def __init__(self,**kw):
        super().__init__(**kw)
        self._root=BoxLayout(orientation="vertical")
        self.add_widget(self._root)

    def on_pre_enter(self):
        self._root.clear_widgets()
        self._build()

    def _build(self):
        ww=[]

        # Hero block
        hero=BoxLayout(orientation="vertical",size_hint=(1,None),
                       height=dp(130),padding=[dp(16),dp(12)],spacing=dp(6))
        paint_bg(hero,C_BG2,dp(14))
        paint_border(hero,(*C_GOLD[:3],0.45),dp(1.5),dp(14))
        hero.add_widget(mk_label("🏫",size=sp(36),halign="center",height=dp(44)))
        hero.add_widget(mk_label(SCHOOL_NAME.upper(),size=sp(15),color=C_GOLD,
                                 bold=True,halign="center",height=dp(26)))
        hero.add_widget(mk_label("Nakuru County, Kenya  ·  Est. 1984",
                                 size=sp(10),color=C_TXT3,halign="center",height=dp(18)))
        hero.add_widget(mk_label(f'"{SCHOOL_MOTTO}"',size=sp(9),color=C_TXT2,
                                 halign="center",height=dp(16)))
        ww.append(hero)

        # Info grid
        ww.append(section_title("🏛 School Information"))
        info_items=[
            ("📍 Location","Nakuru Town, Nakuru County"),
            ("🗺 Address",SCHOOL_BOX),
            ("📞 Phone",SCHOOL_PHONE),
            ("✉ Email",SCHOOL_EMAIL),
            ("🌐 Website","www.nakeel.sc.ke"),
            ("🎓 Principal","Mr. Mwangi Kariuki M.Ed"),
            ("📘 Deputy","Mrs. Atieno Owuor B.Ed"),
            ("🏫 Type","National Boys High School"),
            ("📋 Motto","Elimu ni Nguvu"),
            ("🛏 Capacity","1,200 Students (Boarding)"),
            ("✅ Accreditation","KNEC / TSC Certified"),
            ("📅 Founded","1984"),
        ]
        for i,(lbl_,val) in enumerate(info_items):
            row=BoxLayout(size_hint=(1,None),height=dp(38),
                          padding=[dp(10),dp(4)],spacing=dp(8))
            paint_bg(row,C_BG2 if i%2==0 else C_BG1,dp(6))
            l=mk_label(lbl_,size=sp(10),color=C_GOLD,height=dp(30),sh_x=None)
            l.size_hint_x=None; l.width=dp(118)
            row.add_widget(l)
            row.add_widget(mk_label(val,size=sp(11),color=C_TXT,
                                    bold=True,height=dp(30)))
            ww.append(row)

        # Achievement stats
        ww.append(section_title("🏆 School Achievements"))
        ach=GridLayout(cols=3,size_hint=(1,None),height=dp(168),spacing=dp(8))
        for icon,val,lbl_,col in [
            ("🎓","3,800+","Alumni",      C_GOLD),
            ("🏆","47",    "KCSE A's",   C_GREEN),
            ("📚","10",    "Subjects",    C_BLUE),
            ("⭐","96%",   "Pass 2024",   C_AMBER),
            ("🥇","Top 10","National Rank",C_PURPLE),
            ("🛏","Board", "Facility",    C_TEAL),
        ]:
            ach.add_widget(stat_card(icon,val,lbl_,col,height=dp(76)))
        ww.append(ach)

        # Mission / Vision / Values
        for title,body in [
            ("🎯 Our Mission",
             "Nakeel Boys High School is dedicated to providing a holistic and academically "
             "excellent education that cultivates young men of character, integrity, and purpose. "
             "We nurture scholars, leaders, and patriots who will serve Kenya and the world with distinction."),
            ("👁 Our Vision",
             "To be the premier national boys boarding school in Kenya — renowned for academic excellence, "
             "moral uprightness, sporting prowess, and the consistent production of transformative leaders "
             "who shape Kenya's future."),
            ("📜 Core Values",
             "Excellence  ·  Integrity  ·  Discipline  ·  Respect  ·  Patriotism  ·  "
             "Hard Work  ·  Innovation  ·  Service to Community"),
        ]:
            ww.append(section_title(title))
            b_lbl=Label(text=body,font_size=sp(11),color=C_TXT2,
                        halign="left",valign="top",size_hint=(1,None),
                        text_size=(Window.width-dp(28),None))
            b_lbl.bind(texture_size=lambda i,v: setattr(i,"height",v[1]+dp(12)))
            ww.append(b_lbl)

        # Quick links
        ww.append(section_title("🔗 Quick Links"))
        links=[
            ("📋 View KCSE Grade Scale","gradescale",C_BLUE),
            ("🏆 Go to Rankings","rankings",C_GOLD),
            ("👩‍🏫 View All Teachers","teachers",C_CYAN),
        ]
        for lbl_,scr,col in links:
            ww.append(mk_btn(lbl_,lambda _,s=scr: self.go(s),
                             bg=(*col[:3],0.15),fg=col,height=dp(42),
                             radius=dp(10),bold=False,size=sp(12)))

        self._root.add_widget(make_scroll(ww))

# ════════════════════════════════════════════════════════════════
#  SCREEN 9 ─ GRADE SCALE
# ════════════════════════════════════════════════════════════════
class GradeScaleScreen(Base):
    def __init__(self,**kw):
        super().__init__(**kw)
        self._root=BoxLayout(orientation="vertical")
        self.add_widget(self._root)

    def on_pre_enter(self):
        self._root.clear_widgets()
        self._build()

    def _build(self):
        ww=[section_title("📋 KCSE Grading System","Kenya National Examinations Council")]
        ww.append(mk_btn("← Back",lambda _: self.go("about"),
                         bg=C_BG3,fg=C_TXT2,height=dp(36),radius=dp(8)))

        # Table header
        cols_=[("Grade",dp(52)),("Range",dp(70)),("Points",dp(60)),("Level",dp(80)),("Class",None)]
        hdr=BoxLayout(size_hint=(1,None),height=dp(32),
                      padding=[dp(6),dp(2)],spacing=dp(4))
        paint_bg(hdr,C_BG3,dp(8))
        for h,w_ in cols_:
            l=mk_label(h,size=sp(9),color=C_GOLD,bold=True,halign="center",
                       height=dp(28))
            if w_: l.size_hint_x=None; l.width=w_
            hdr.add_widget(l)
        ww.append(hdr)

        for i,(g,lo,hi,col,desc,pts) in enumerate(GRADE_SCALE):
            row=BoxLayout(size_hint=(1,None),height=dp(42),
                          padding=[dp(6),dp(2)],spacing=dp(4))
            paint_bg(row,(*col[:3],0.07),dp(6))
            data=[
                (g,dp(52),col,True),
                (f"{lo}–{hi}%",dp(70),C_TXT,False),
                (str(pts),dp(60),C_AMBER,True),
                (desc,dp(80),C_TXT2,False),
                (["Outstanding","Very Good","Good","Good","Satisfactory",
                  "Average","Average","Below Avg","Weak","Weak","Very Weak","Fail"][i],None,C_TXT3,False),
            ]
            for txt,w_,co,bd in data:
                l=mk_label(txt,size=sp(10),color=co,bold=bd,
                           halign="center",height=dp(38))
                if w_: l.size_hint_x=None; l.width=w_
                row.add_widget(l)
            ww.append(row)
            if i<len(GRADE_SCALE)-1:
                ww.append(mk_sep((*C_BORDER[:3],0.4)))

        ww.append(section_title("📌 KCSE Policy — Kenya"))
        policy=("The Kenya Certificate of Secondary Education (KCSE) is administered by KNEC. "
                "Subjects are graded A (80–100) to E (0–29). Mean grade is computed from total "
                "subject points divided by number of subjects. University entry requires C+ or above. "
                "Cluster weights determine degree programme eligibility at Kenyan universities (JAB/KUCCPS).")
        p_lbl=Label(text=policy,font_size=sp(11),color=C_TXT2,
                    halign="left",valign="top",size_hint=(1,None),
                    text_size=(Window.width-dp(28),None))
        p_lbl.bind(texture_size=lambda i,v: setattr(i,"height",v[1]+dp(12)))
        ww.append(p_lbl)

        ww.append(section_title("🎯 University Cluster Points"))
        clusters=[
            ("Medicine / Surgery","Medicine",C_GREEN,"B+ (10 pts avg)"),
            ("Engineering","Eng & Tech",C_BLUE,"B (9 pts avg)"),
            ("Law","Humanities",C_PURPLE,"B (9 pts avg)"),
            ("Education","Education",C_AMBER,"C+ (7 pts avg)"),
            ("Agriculture","Agriculture",C_TEAL,"C (6 pts avg)"),
        ]
        for course,cluster,col,req in clusters:
            row=BoxLayout(size_hint=(1,None),height=dp(40),
                          padding=[dp(10),dp(4)],spacing=dp(8))
            paint_bg(row,C_BG2,dp(8))
            row.add_widget(mk_label(course,size=sp(11),color=C_TXT,
                                    bold=True,height=dp(32)))
            row.add_widget(mk_label(req,size=sp(10),color=col,
                                    halign="right",height=dp(32),sh_x=None))
            row.children[0].size_hint_x=None; row.children[0].width=dp(100)
            ww.append(row)

        self._root.add_widget(make_scroll(ww))

# ════════════════════════════════════════════════════════════════
#  SPLASH / LOGIN SCREEN
# ════════════════════════════════════════════════════════════════
class SplashScreen(Screen):
    def __init__(self,app_ref,**kw):
        super().__init__(**kw)
        self.A=app_ref
        paint_bg(self,C_BG0)
        layout=BoxLayout(orientation="vertical",
                         padding=[dp(32),dp(60)],spacing=dp(20))
        layout.add_widget(Widget(size_hint=(1,1)))
        layout.add_widget(mk_label("🏫",size=sp(64),halign="center",height=dp(72)))
        layout.add_widget(mk_label(SCHOOL_SHORT,size=sp(42),color=C_GOLD,
                                   bold=True,halign="center",height=dp(52)))
        layout.add_widget(mk_label(SCHOOL_NAME,size=sp(14),color=C_TXT2,
                                   halign="center",height=dp(24)))
        layout.add_widget(mk_label(SCHOOL_TOWN,size=sp(10),color=C_TXT3,
                                   halign="center",height=dp(20)))
        layout.add_widget(mk_label(f'"{SCHOOL_MOTTO}"',size=sp(9),color=C_TXT3,
                                   italic=True,halign="center",height=dp(20)))
        layout.add_widget(Widget(size_hint=(1,None),height=dp(32)))
        login_btn=mk_btn("🚀 Enter System",self._enter,
                         bg=C_GOLD,fg=C_BG0,height=dp(54),radius=dp(14))
        layout.add_widget(login_btn)
        layout.add_widget(mk_label(f"Academic Year {SCHOOL_YEAR}  ·  {SCHOOL_TERM}",
                                   size=sp(9),color=C_TXT3,halign="center",height=dp(20)))
        layout.add_widget(Widget(size_hint=(1,1)))
        self.add_widget(layout)

    def _enter(self,_):
        self.A.outer_sm.current="main"

# ════════════════════════════════════════════════════════════════
#  MAIN APP
# ════════════════════════════════════════════════════════════════
class NakeelApp(App):
    def build(self):
        self.title=SCHOOL_NAME
        self.data=load_data()
        self.pending_marks_id=None
        self.pending_report_id=None

        # Outer screen manager: splash → main
        self.outer_sm=ScreenManager(transition=FadeTransition(duration=0.25))
        outer=self.outer_sm
        splash=SplashScreen(app_ref=self, name="splash")
        outer.add_widget(splash)

        # Main layout (header + inner screens + nav)
        main_scr=Screen(name="main")
        main_layout=BoxLayout(orientation="vertical")
        main_layout.add_widget(AppHeader())

        # Inner screen manager
        self.sm=ScreenManager(transition=FadeTransition(duration=0.12))
        inner_screens=[
            DashboardScreen (app_ref=self, name="dashboard"),
            StudentsScreen  (app_ref=self, name="students"),
            MarksScreen     (app_ref=self, name="marks"),
            ReportsScreen   (app_ref=self, name="reports"),
            RankingsScreen  (app_ref=self, name="rankings"),
            NoticesScreen   (app_ref=self, name="notices"),
            TeachersScreen  (app_ref=self, name="teachers"),
            AboutScreen     (app_ref=self, name="about"),
            GradeScaleScreen(app_ref=self, name="gradescale"),
        ]
        for scr in inner_screens:
            self.sm.add_widget(scr)
        main_layout.add_widget(self.sm)

        self.nav=NavBar(self.sm)
        main_layout.add_widget(self.nav)

        main_scr.add_widget(main_layout)
        outer.add_widget(main_scr)
        return outer

    def on_stop(self):
        save_data(self.data)

# ════════════════════════════════════════════════════════════════
if __name__=="__main__":
    NakeelApp().run()
