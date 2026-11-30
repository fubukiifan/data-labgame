import html
import random

import pandas as pd
import streamlit as st

st.set_page_config(page_title="DATA RACE — Спаси систему", page_icon="🏎️",
                   layout="centered", initial_sidebar_state="collapsed")

# ====================== СТИЛЬ ======================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700;800&family=Inter:wght@400;600;700&display=swap');
:root { --bg:#070b14; --panel:#101826; --line:#2a3a52; --text:#eaf2ff; --muted:#9fb0c8;
        --cyan:#22e6ff; --pink:#ff3df2; --green:#39ff88; --red:#ff4d5e; --yellow:#ffd23f; }
html, body, .stApp { font-family:'Inter',sans-serif; }
.stApp { background: radial-gradient(circle at 50% -10%, #14234a 0%, var(--bg) 55%); color:var(--text); }
header[data-testid="stHeader"] { background:transparent; }
#MainMenu, footer { visibility:hidden; }
.block-container { max-width:720px; padding-top:1rem; padding-bottom:3rem; }
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp li,.stApp label,.stApp [data-testid="stMarkdownContainer"] { color:var(--text); }
[data-testid="stHorizontalBlock"] { flex-wrap:nowrap !important; gap:.5rem !important; }
[data-testid="stColumn"] { min-width:0 !important; flex:1 1 0 !important; }
@keyframes fadeUp { from {opacity:0; transform:translateY(8px);} to {opacity:1; transform:none;} }
@keyframes roll { from {background-position:0 0;} to {background-position:0 40px;} }
@keyframes slide { from {left:var(--from);} to {left:var(--to);} }
@keyframes drive { from {transform:translate(-50%,0);} to {transform:translate(-50%,-235px);} }
@keyframes hit { 0%{transform:translate(-50%,0);} 60%{transform:translate(-50%,-165px);}
  70%{transform:translate(-44%,-165px);} 80%{transform:translate(-56%,-165px);} 100%{transform:translate(-50%,-165px);} }
@keyframes flash { from {opacity:.55;} to {opacity:0;} }
@keyframes glow { 0%,100% {box-shadow:0 0 10px var(--cyan);} 50% {box-shadow:0 0 22px var(--cyan);} }

.hud { display:flex; justify-content:space-between; align-items:center; gap:6px; flex-wrap:wrap;
  background:var(--panel); border:1px solid var(--cyan); border-radius:12px; padding:9px 14px;
  font:700 13px 'JetBrains Mono',monospace; box-shadow:0 0 16px rgba(34,230,255,.25); }
.hud .t { color:var(--cyan); font-size:15px; } .hud .s { color:var(--yellow); }
.hud .m { color:var(--muted); font-weight:500; }
.track { position:relative; height:310px; margin:10px 0 6px; overflow:hidden; border-radius:14px;
  background:linear-gradient(#0a0f1d,#111a30); border:2px solid var(--pink); box-shadow:0 0 22px rgba(255,61,242,.35); }
.track .ln { position:absolute; top:0; bottom:0; width:4px; margin-left:-2px;
  background:repeating-linear-gradient(to bottom, var(--cyan) 0 20px, transparent 20px 40px);
  animation:roll .5s linear infinite; opacity:.7; }
.track.stop .ln { animation-play-state:paused; }
.gates { position:absolute; top:0; left:0; right:0; display:flex; height:92px; }
.gate { flex:1; margin:6px 5px; border-radius:10px; padding:4px; text-align:center; display:flex; flex-direction:column;
  justify-content:center; align-items:center; background:rgba(16,24,38,.92); border:2px solid var(--cyan);
  font:600 12px/1.25 'JetBrains Mono',monospace; word-break:break-word; box-shadow:0 0 12px rgba(34,230,255,.45); }
.gate b { font-size:20px; color:var(--yellow); }
.gate.good { border-color:var(--green); background:rgba(20,80,45,.9); box-shadow:0 0 16px var(--green); }
.gate.bad { border-color:var(--red); background:rgba(90,20,30,.9); box-shadow:0 0 16px var(--red); }
.gate.dim { border-color:#44506a; opacity:.6; box-shadow:none; }
.car { position:absolute; bottom:10px; width:50px; height:74px; left:var(--to); transform:translateX(-50%); will-change:transform,left; }
.cb { position:absolute; inset:6px 8px 12px; border-radius:15px 15px 9px 9px; background:linear-gradient(90deg,#0a7cff,#22e6ff 50%,#0a7cff);
  box-shadow:0 0 16px var(--cyan), inset 0 -6px 8px rgba(0,0,0,.35); }
.cb i { position:absolute; display:block; }
.ws { left:5px; right:5px; top:15px; height:14px; border-radius:7px 7px 3px 3px; background:linear-gradient(#07101c,#16365a); }
.rw { left:6px; right:6px; bottom:7px; height:9px; border-radius:3px 3px 6px 6px; background:#07101c; }
.sp { left:50%; width:5px; margin-left:-2.5px; top:30px; bottom:18px; background:var(--pink); border-radius:3px; box-shadow:0 0 6px var(--pink); }
.hl { top:2px; width:7px; height:5px; border-radius:3px; background:var(--yellow); box-shadow:0 -6px 14px 3px rgba(255,210,63,.85); }
.hl.a { left:3px; } .hl.b { right:3px; }
.wh { position:absolute; width:7px; height:17px; border-radius:3px; background:#05080f; border:1px solid #3a4a66; }
.wh.l { left:2px; } .wh.r { right:2px; } .wh.f { top:12px; } .wh.k { bottom:14px; }
.fl { position:absolute; left:50%; bottom:-2px; width:12px; height:16px; margin-left:-6px; border-radius:50% 50% 60% 60%;
  background:linear-gradient(#ffd23f,#ff3df2,transparent); animation:flick .12s infinite alternate; }
@keyframes flick { from {transform:scaleY(.7);} to {transform:scaleY(1.2);} }
.car.bad .cb { background:linear-gradient(90deg,#b3122a,#ff6b6b 50%,#b3122a); box-shadow:0 0 18px var(--red); }
.car.bad .fl { display:none; }
.car.bad::after { content:"💥"; position:absolute; top:-24px; left:50%; transform:translateX(-50%); font-size:30px; }
.car.move { animation:slide .35s ease; }
.car.ok { animation:drive 1s ease-in forwards; }
.car.bad { animation:hit .9s ease-in forwards; }
.flash { position:absolute; inset:0; pointer-events:none; animation:flash 1.1s ease forwards; }
.flash.g { background:var(--green); } .flash.r { background:var(--red); }
.prog { position:relative; height:12px; background:#1a2440; border-radius:8px; margin:4px 0 10px; }
.prog > div { height:100%; border-radius:8px; background:linear-gradient(90deg,var(--cyan),var(--green)); transition:width .4s; }
.prog span { position:absolute; right:-2px; top:-9px; font-size:18px; }

.card { background:var(--panel); border:1px solid var(--line); border-left:4px solid var(--pink);
  border-radius:12px; padding:14px 18px; margin:8px 0; animation:fadeUp .4s ease both; }
.card p { line-height:1.6; margin:0 0 6px; }
.tag { display:inline-block; font:700 12px 'JetBrains Mono',monospace; color:var(--cyan);
  border:1px solid var(--cyan); border-radius:6px; padding:2px 9px; margin-bottom:6px; }
.q { font:700 18px/1.4 'Inter',sans-serif; margin:4px 0; }
.q::before { content:"> "; color:var(--green); font-family:'JetBrains Mono',monospace; }
.fb { border-radius:10px; padding:12px 15px; margin:8px 0; border:1px solid; line-height:1.55; animation:fadeUp .3s ease both; }
.fb.ok { background:#0e2b1b; border-color:#2ea043; color:#d6ffe0; }
.fb.no { background:#3a1517; border-color:#f85149; color:#ffe1de; }
.big { text-align:center; font:800 clamp(24px,6vw,38px)/1.2 'JetBrains Mono',monospace; color:var(--green);
  text-shadow:0 0 18px rgba(57,255,136,.6); margin:14px 0 4px; animation:fadeUp .5s ease both; }
.big.red { color:var(--red); text-shadow:0 0 18px rgba(255,77,94,.6); }
.box { border:3px double var(--green); border-radius:14px; padding:18px; text-align:center;
  font:700 18px/1.8 'JetBrains Mono',monospace; background:rgba(10,30,20,.7); margin:10px 0; }
.box.red { border-color:var(--red); background:rgba(40,10,14,.7); }

div.stButton > button { width:100%; min-height:58px; border-radius:14px; border:2px solid var(--cyan); touch-action:manipulation;
  background:linear-gradient(180deg,#16304f,#0b1424); color:var(--text); font:800 18px 'JetBrains Mono',monospace;
  box-shadow:0 4px 0 #061018, 0 0 14px rgba(34,230,255,.35); transition:transform .08s, box-shadow .08s, background .12s; }
div.stButton > button:active { transform:translateY(3px); box-shadow:0 1px 0 #061018, 0 0 8px rgba(34,230,255,.5); }
.st-key-btn_gas button { min-height:68px; border-color:var(--green); background:linear-gradient(180deg,#19c35e,#0b6b34);
  box-shadow:0 4px 0 #05361a, 0 0 20px rgba(57,255,136,.55); }
.st-key-btn_gas button p { font-size:19px !important; }
.st-key-btn_left button, .st-key-btn_right button { min-height:68px; border-color:var(--pink);
  background:linear-gradient(180deg,#3a1650,#170a26); box-shadow:0 4px 0 #0c0415, 0 0 16px rgba(255,61,242,.45); }
.st-key-btn_center button { min-height:44px; border-color:var(--yellow); box-shadow:0 3px 0 #2a2008, 0 0 10px rgba(255,210,63,.35); }
.st-key-btn_center button p { font-size:13px !important; }
@media (prefers-reduced-motion:reduce) { *, *::before, *::after { animation-duration:.01ms !important; animation-iteration-count:1 !important; } }
div.stButton > button p { color:var(--text) !important; font:800 16px 'JetBrains Mono',monospace; }
div.stButton > button:hover { background:#12304a; border-color:var(--green); transform:translateY(-1px); }
div.stButton > button[kind="primary"] { background:linear-gradient(180deg,#19c35e,#0b6b34); border-color:var(--green); box-shadow:0 4px 0 #05361a, 0 0 18px rgba(57,255,136,.45); }
div.stButton > button {
    width: 100% !important;
    min-width: 0 !important;
}
[data-testid="stMetric"] { background:var(--panel); border:1px solid var(--line); border-radius:12px; padding:10px 12px; }
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p { color:var(--muted) !important; }
[data-testid="stMetricValue"], [data-testid="stMetricValue"] div { color:var(--text) !important; font-family:'JetBrains Mono',monospace; font-weight:800; }
[data-testid="stCode"], [data-testid="stCode"] pre { background:#010409 !important; border-radius:10px; }
[data-testid="stTable"] th, [data-testid="stTable"] td { color:var(--text) !important; border-color:var(--line) !important; }
@media (max-width:640px) {
  .block-container { padding-left:.7rem; padding-right:.7rem; }
  .track { height:290px; } .gate { font-size:11px; margin:6px 3px; } .hud { font-size:12px; padding:8px 10px; }
  .q { font-size:16px; }
  @keyframes drive { from {transform:translate(-50%,0);} to {transform:translate(-50%,-215px);} }
}
</style>
""", unsafe_allow_html=True)

# ====================== ВОПРОСЫ ======================
# (вопрос, код или None, правильный ответ, [неправильные], объяснение)
LEVELS = [
    ("LEVEL 1 — BASIC", [
        ("Какая функция создаёт интерактивную таблицу?", None, "st.dataframe()", ["st.table()", "st.metric()"],
         "st.dataframe() показывает DataFrame как интерактивную таблицу: можно сортировать столбцы и искать."),
        ("Какая функция выводит статическую таблицу, где все строки видны сразу?", None, "st.table()",
         ["st.dataframe()", "st.line_chart()"],
         "st.table() — статическая таблица для коротких итогов и отчётов."),
        ("Какая функция показывает главный числовой показатель крупно?", None, "st.metric()",
         ["st.warning()", "st.table()"],
         "st.metric() выделяет ключевое число и удобен для Dashboard."),
        ("Какая функция выводит изображение с подписью (caption)?", None, "st.image()",
         ["st.metric()", "st.table()"],
         "st.image() принимает путь или URL, а параметр caption задаёт подпись."),
        ("Данные успешно загружены. Какое сообщение показать?", None, "st.success()",
         ["st.error()", "st.warning()"],
         "st.success() сообщает об успешно выполненном действии."),
        ("Пользователь не выбрал файл. Какое сообщение подойдёт?", None, "st.warning()",
         ["st.success()", "st.error()"],
         "st.warning() — предупреждение: это не успех и не критический сбой."),
        ("При чтении файла произошёл сбой. Какую функцию выбрать?", None, "st.error()",
         ["st.warning()", "st.success()"],
         "st.error() используется, когда произошла ошибка."),
    ]),
    ("LEVEL 2 — DATA", [
        ("Что делает data.set_index(\"Ай\") перед st.line_chart()?", None,
         "Делает столбец «Ай» индексом: он станет осью X",
         ["Удаляет столбец «Ай» из таблицы", "Сортирует таблицу по алфавиту"],
         "set_index() превращает столбец в индекс, и график использует его как подписи оси X."),
        ("Какая функция показывает изменение показателя во времени линией?", None, "st.line_chart()",
         ["st.metric()", "st.image()"],
         "st.line_chart() строит линейный график — удобно для динамики."),
        ("Какая функция строит столбчатый график для сравнения значений?", None, "st.bar_chart()",
         ["st.warning()", "st.table()"],
         "st.bar_chart() рисует столбцы: сразу видно, какой выше, а какой ниже."),
        ("Как создать DataFrame из словаря?", None, 'pd.DataFrame({"a": [1, 2]})',
         ['st.DataFrame({"a": [1, 2]})', 'pd.table({"a": [1, 2]})'],
         "DataFrame создаётся через pd.DataFrame(). Ключи словаря становятся названиями столбцов."),
        ("Что означает третий аргумент в st.metric(\"Сатылым\", \"450 000 ₸\", \"+12%\")?", None,
         "Изменение показателя (delta): положительное значение зелёное",
         ["Подпись под числом", "Название графика"],
         "Третий аргумент — delta. Положительное изменение показывается зелёным со стрелкой вверх."),
        ("Что вернёт df[\"Баға\"].mean()?", None, "Среднее значение столбца «Баға»",
         ["Количество строк в таблице", "Первую строку таблицы"],
         "mean() считает среднее арифметическое значений столбца."),
    ]),
    ("LEVEL 3 — FINAL RACE", [
        ('df = pd.DataFrame({"x": [1, 2, 3]})\nst.write(df["x"].sum())', None, "6",
         ["3", "[1, 2, 3]"],
         "sum() складывает значения столбца: 1 + 2 + 3 = 6."),
        ('df = pd.DataFrame({"Баға": [95, 88, 76]})\nst.metric("Максимум", df["Баға"].max())', None,
         "Метрика «Максимум» со значением 95",
         ["Метрика «Максимум» со значением 76", "Таблица из трёх строк"],
         "max() возвращает наибольшее значение — 95, а st.metric() показывает его крупно."),
        ('data = pd.DataFrame({\n    "Ай": ["Қаңтар", "Ақпан"],\n    "Сатылым": [100, 150]\n})\nst.line_chart(data.set_index("Ай"))', None,
         "Линия из двух точек: месяцы по оси X, продажи по оси Y",
         ["Таблица с двумя строками", "Сообщение об ошибке"],
         "После set_index(\"Ай\") остаётся один столбец «Сатылым», и line_chart рисует по нему линию."),
        ('df = pd.DataFrame({"x": [1, 2, 3]})\nif len(df) == 0:\n    st.error("Пусто")\nelse:\n    st.success("Готово")', None,
         "Зелёное сообщение «Готово»",
         ["Красное сообщение «Пусто»", "Жёлтое предупреждение"],
         "В df три строки, len(df) = 3, условие ложно — срабатывает else и st.success()."),
        ('df = pd.DataFrame({"a": [1, 2], "b": [10, 20]})\ndf["sum"] = df["a"] + df["b"]\nst.dataframe(df)', None,
         "Таблица с тремя столбцами, в «sum» значения 11 и 22",
         ["Таблица с двумя столбцами, как была", "Столбец «sum» со значениями 10 и 20"],
         "Новый столбец «sum» считается построчно: 1 + 10 = 11, 2 + 20 = 22."),
        ('df = pd.DataFrame({"x": [5, 1, 3]})\nst.table(df.sort_values("x").head(2))', None,
         "Статическая таблица со значениями 1 и 3",
         ["Статическая таблица со значениями 5 и 1", "Интерактивная таблица со значениями 1 и 3"],
         "sort_values() сортирует по возрастанию (1, 3, 5), head(2) берёт два первых, а st.table() — статическая."),
    ]),
]
LEVEL_NAMES = [n for n, _ in LEVELS]
TOTAL = sum(len(qs) for _, qs in LEVELS)
CAR = ('<div class="cb"><i class="ws"></i><i class="sp"></i><i class="rw"></i><i class="hl a"></i><i class="hl b"></i></div>'
       '<span class="wh l f"></span><span class="wh r f"></span><span class="wh l k"></span><span class="wh r k"></span>'
       '<span class="fl"></span>')
LANE_X = ["16.67%", "50%", "83.33%"]
LETTERS = "ABC"

# ====================== СОСТОЯНИЕ ======================
DEFAULTS = dict(screen="intro", level=0, qi=0, lives=3, score=0, correct=0, wrong=0, streak=0,
                lane=1, prev_lane=1, answered=False, picked=None, cleared=0, queues=[], per_level=[0, 0, 0])
ss = st.session_state
for k, v in DEFAULTS.items():
    if k not in ss:
        ss[k] = v


def build_queues():
    prev, queues = -1, []
    for _, qs in LEVELS:
        lst = []
        for q, code, good, bad, why in random.sample(qs, len(qs)):
            if not q.rstrip().endswith("?"):  # вопросы-фрагменты кода
                code, q = q, "Что покажет этот код?"
            opts = [good] + bad
            while True:
                random.shuffle(opts)
                if opts.index(good) != prev:  # правильный ответ не стоит под одной буквой подряд
                    break
            prev = opts.index(good)
            lst.append(dict(q=q, code=code, opts=opts, ans=prev, why=why))
        queues.append(lst)
    return queues


def cur():
    return ss.queues[ss.level][ss.qi]


def start():
    for k, v in DEFAULTS.items():
        ss[k] = list(v) if isinstance(v, list) else v
    ss.queues = build_queues()
    ss.screen = "play"


def move(d):
    ss.prev_lane = ss.lane
    ss.lane = max(0, min(2, ss.lane + d))


def center():
    ss.prev_lane = ss.lane
    ss.lane = 1


def gas():
    ss.prev_lane = ss.lane
    ss.picked = ss.lane
    ss.answered = True
    if ss.lane == cur()["ans"]:
        ss.score += 100
        ss.correct += 1
        ss.streak += 1
        ss.per_level[ss.level] += 1
    else:
        ss.wrong += 1
        ss.lives -= 1
        ss.streak = 0


def reset_lane():
    ss.lane = ss.prev_lane = 1
    ss.answered = False
    ss.picked = None


def nxt():
    if ss.lives <= 0:
        ss.screen = "lose"
    elif ss.qi + 1 >= len(ss.queues[ss.level]):
        ss.score += 50
        ss.cleared += 1
        ss.screen = "win" if ss.level == len(LEVELS) - 1 else "module"
    else:
        ss.qi += 1
        reset_lane()


def next_level():
    ss.level += 1
    ss.qi = 0
    reset_lane()
    ss.screen = "play"


def accuracy():
    n = ss.correct + ss.wrong
    return round(100 * ss.correct / n) if n else 0


def stats():
    c1, c2, c3 = st.columns(3)
    c1.metric("Верно", ss.correct)
    c2.metric("Ошибки", ss.wrong)
    c3.metric("Точность", f"{accuracy()}%")
    c4, c5 = st.columns(2)
    c4.metric("Score", ss.score)
    c5.metric("Уровни", f"{ss.cleared}/{len(LEVELS)}")
    rows = [{"Уровень": LEVEL_NAMES[i], "Верно": ss.per_level[i], "Всего": len(LEVELS[i][1])} for i in range(len(LEVELS))]
    st.table(pd.DataFrame(rows).set_index("Уровень"))


# ====================== ЭКРАНЫ ======================
def hud():
    hearts = "❤️" * ss.lives + "🖤" * (3 - ss.lives)
    speed = 80 + ss.level * 40 + ss.streak * 10
    st.markdown(
        f'<div class="hud"><span class="t">🏎️ DATA RACE</span><span class="m">{LEVEL_NAMES[ss.level]}</span>'
        f'<span class="s">SCORE: {ss.score}</span><span>{hearts}</span><span class="m">⚡ {speed} км/ч</span></div>',
        unsafe_allow_html=True)


def track(q):
    gates = ""
    for i, opt in enumerate(q["opts"]):
        cls, icon = "", f"<b>{LETTERS[i]}</b>"
        if ss.answered:
            if i == q["ans"]:
                cls, icon = " good", "<b>✅</b>"
            elif i == ss.picked:
                cls, icon = " bad", "<b>💥</b>"
            else:
                cls, icon = " dim", "<b>🚧</b>"
        gates += f'<div class="gate{cls}">{icon}<span>{html.escape(opt)}</span></div>'
    if ss.answered:
        ok = ss.picked == q["ans"]
        car_cls = "car ok" if ok else "car bad"
        flash = f'<div class="flash {"g" if ok else "r"}"></div>'
    else:
        car_cls = "car move" if ss.prev_lane != ss.lane else "car"
        flash = ""
    stop = " stop" if ss.answered and ss.picked != q["ans"] else ""
    st.markdown(
        f'<div class="track{stop}"><div class="ln" style="left:33.33%"></div><div class="ln" style="left:66.66%"></div>'
        f'<div class="gates">{gates}</div>'
        f'<div class="{car_cls}" style="--from:{LANE_X[ss.prev_lane]};--to:{LANE_X[ss.lane]}">{CAR}</div>{flash}</div>',
        unsafe_allow_html=True)
    n = len(ss.queues[ss.level])
    pct = int(100 * (ss.qi + (1 if ss.answered else 0)) / n)
    st.markdown(f'<div class="prog"><div style="width:{pct}%"></div><span>🏁</span></div>', unsafe_allow_html=True)


def screen_intro():
    st.markdown(
        '<div class="big" style="color:var(--cyan);text-shadow:0 0 18px rgba(34,230,255,.6)">DATA RACE</div>'
        '<div class="big" style="font-size:20px;color:var(--pink)">СПАСИ СИСТЕМУ</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="card"><span class="tag">СЮЖЕТ</span>'
        '<p>Аналитический центр <b>DATA LAB</b> вышел из строя. Система автоматически заблокировала главный сервер.</p>'
        '<p>Единственный способ восстановить систему — пройти трассу <b>DATA RACE</b> и восстановить все модули.</p></div>'
        '<div class="card"><span class="tag">КАК ИГРАТЬ</span>'
        '<p>⬅️ ➡️ — выбери дорожку с правильным ответом, ⬆️ — газ! Неверная дорожка — авария и минус ❤️.</p>'
        f'<p class="muted">3 уровня · {TOTAL} вопросов · 3 жизни · +100 очков за верный ответ</p></div>',
        unsafe_allow_html=True)
    st.button("🚀 СТАРТ", type="primary", on_click=start, key="start")


def screen_play():
    q = cur()
    hud()
    track(q)

    n = len(ss.queues[ss.level])

    st.markdown(
        f'<div class="card"><span class="tag">ВОПРОС {ss.qi + 1}/{n}</span>'
        f'<div class="q">{html.escape(q["q"])}</div></div>',
        unsafe_allow_html=True
    )

    code_src = q.get("code")

    if code_src:
        st.code(code_src, language="python")

    if not ss.answered:
        c1, c2, c3 = st.columns(3, gap="small")

        with c1:
            st.button(
                "◀",
                on_click=move,
                args=(-1,),
                key="btn_left",
                use_container_width=True
            )

        with c2:
            st.button(
                "▲ ГАЗ",
                type="primary",
                on_click=gas,
                key="btn_gas",
                use_container_width=True
            )

        with c3:
            st.button(
                "▶",
                on_click=move,
                args=(1,),
                key="btn_right",
                use_container_width=True
            )

        d1, d2, d3 = st.columns(3, gap="small")

        with d2:
            st.button(
                "▼ В центр",
                on_click=center,
                key="btn_center",
                use_container_width=True
            )

        st.caption(f"Выбрана дорожка: {LETTERS[ss.lane]}")

    else:
        ok = ss.picked == q["ans"]

        if ok:
            st.markdown(
                f'<div class="fb ok"><b>✅ ВЕРНО! +100</b><br>'
                f'{html.escape(q["why"])}</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f'<div class="fb no"><b>💥 АВАРИЯ! −1 ❤️</b><br>'
                f'Правильный ответ: '
                f'<b>{LETTERS[q["ans"]]} — {html.escape(q["opts"][q["ans"]])}</b><br>'
                f'{html.escape(q["why"])}</div>',
                unsafe_allow_html=True
            )

        if ss.lives <= 0:
            label = "☠️ ДАЛЬШЕ"
        elif ss.qi + 1 >= n:
            label = "🏁 К ФИНИШУ УРОВНЯ"
        else:
            label = "➡️ СЛЕДУЮЩИЙ УЧАСТОК"

        st.button(
            label,
            type="primary",
            on_click=nxt,
            key="btn_next"
        )
def screen_module():
    st.markdown(f'<div class="big">MODULE RESTORED</div><p style="text-align:center" class="muted">'
                f'{LEVEL_NAMES[ss.level]} пройден · бонус +50</p>', unsafe_allow_html=True)
    st.balloons()
    stats()
    st.button("➡️ СЛЕДУЮЩИЙ УРОВЕНЬ", type="primary", on_click=next_level, key="nl")


def screen_win():
    st.balloons()
    st.markdown(
        '<div class="box">SYSTEM RESTORED<br>DATA RACE COMPLETE<br><br>'
        + f'SCORE: {ss.score}<br>ACCURACY: {accuracy()}%</div>', unsafe_allow_html=True)
    stats()
    st.button("🔁 Играть заново", type="primary", on_click=start, key="again")


def screen_lose():
    st.markdown(
        f'<div class="big red">SYSTEM FAILURE</div><div class="box red">ЖИЗНИ ЗАКОНЧИЛИСЬ<br>'
        f'SCORE: {ss.score}<br>ACCURACY: {accuracy()}%</div>', unsafe_allow_html=True)
    stats()
    st.button("🔁 Играть заново", type="primary", on_click=start, key="again")


{"intro": screen_intro, "play": screen_play, "module": screen_module,
 "win": screen_win, "lose": screen_lose}[ss.screen]()
