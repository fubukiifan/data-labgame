import html
import random

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="DATA LAB — Спаси систему",
    page_icon="📊",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ====================== СТИЛЬ ======================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700;800&family=Inter:wght@400;500;600;700&display=swap');

:root {
    --bg: #0d1117; --panel: #161b22; --panel2: #1c232d; --line: #3d4650;
    --text: #f0f6fc; --muted: #b1bac4;
    --blue: #79c0ff; --green: #56d364; --orange: #ffa657; --purple: #d2a8ff; --red: #ff7b72;
}
html, body, .stApp { font-family: 'Inter', sans-serif; }
.stApp { background: var(--bg); color: var(--text); }
header[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }
.block-container { max-width: 780px; padding-top: 1.4rem; padding-bottom: 3rem; }

.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp li, .stApp label,
.stApp [data-testid="stMarkdownContainer"] { color: var(--text); }
.stApp h2, .stApp h3 { font-family: 'JetBrains Mono', monospace; font-weight: 800; }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p { color: var(--muted) !important; }

@keyframes fadeUp { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }

/* ---- окно редактора (шапка) ---- */
.hero {
    background: #010409; border: 1px solid var(--line); border-radius: 14px;
    overflow: hidden; margin-bottom: 16px; animation: fadeUp .5s ease both;
    box-shadow: 0 10px 30px rgba(0,0,0,.45);
}
.winbar { background: var(--panel); border-bottom: 1px solid var(--line); padding: 10px 14px; display: flex; align-items: center; gap: 7px; }
.dot { width: 12px; height: 12px; border-radius: 50%; display: inline-block; }
.dot.r { background: #ff5f56; } .dot.y { background: #ffbd2e; } .dot.g { background: #27c93f; }
.fname { margin-left: 10px; font: 600 13px 'JetBrains Mono', monospace; color: var(--muted); }
.hero-body { padding: 22px 24px 20px; }
.hero-body .cmd { font: 500 14px 'JetBrains Mono', monospace; color: var(--green); margin-bottom: 8px; }
.hero-body h1 { font: 800 clamp(26px, 5.5vw, 42px)/1.15 'JetBrains Mono', monospace; color: var(--text); margin: 0 0 10px; }
.hero-body h1 .acc { color: var(--orange); }
.hero-body p { font-size: 16px; line-height: 1.6; color: var(--muted); margin: 0 0 14px; }
.pill {
    display: inline-block; border: 1px solid var(--blue); color: var(--blue);
    border-radius: 6px; padding: 3px 10px; margin: 0 6px 6px 0;
    font: 600 12px 'JetBrains Mono', monospace;
}

/* ---- карточки ---- */
.card {
    background: var(--panel); border: 1px solid var(--line); border-left: 4px solid var(--blue);
    border-radius: 12px; padding: 18px 20px; margin: 12px 0; animation: fadeUp .4s ease both;
}
.card h2, .card h3 { margin: 8px 0 8px; font-size: 22px; color: var(--text); }
.card p { line-height: 1.65; margin: 0 0 6px; color: var(--text); }
.badge {
    display: inline-block; border-radius: 6px; padding: 3px 10px; margin: 0 6px 4px 0;
    font: 700 12px 'JetBrains Mono', monospace;
    background: #0c2d6b; color: #cfe5ff; border: 1px solid #388bfd;
}
.badge.warm { background: #5a2e0a; color: #ffe0c2; border-color: #db6d28; }
.muted { color: var(--muted) !important; font-size: 14px; }
.q-text { font: 700 19px/1.4 'Inter', sans-serif; color: var(--text); margin: 16px 0 6px; }
.q-text::before { content: "> "; color: var(--green); font-family: 'JetBrains Mono', monospace; }

/* ---- результат ответа ---- */
.fb { border-radius: 10px; padding: 14px 16px; margin: 10px 0; font-size: 16px; line-height: 1.55; border: 1px solid; animation: fadeUp .3s ease both; }
.fb b { font-family: 'JetBrains Mono', monospace; }
.fb.ok  { background: #0f2d1a; border-color: #2ea043; color: #d6ffe0; }
.fb.bad { background: #3a1517; border-color: #f85149; color: #ffe1de; }
.fb.tip { background: #0c2340; border-color: #388bfd; color: #dbeaff; }

/* ---- кнопки ---- */
div.stButton > button {
    width: 100%; min-height: 50px; border-radius: 10px; border: 1px solid #2ea043;
    background: #238636; color: #ffffff; font: 700 16px 'JetBrains Mono', monospace;
    transition: transform .12s ease, background .12s ease;
}
div.stButton > button p { color: #ffffff !important; font: 700 15px 'JetBrains Mono', monospace; }
div.stButton > button:hover { background: #2ea043; border-color: #56d364; color: #ffffff; transform: translateY(-1px); }
div.stButton > button:disabled { background: #30363d; border-color: #484f58; opacity: 1; }
div.stButton > button:disabled p { color: #9ea7b0 !important; }

/* ---- варианты ответа ---- */
div[role="radiogroup"] { gap: 8px; }
div[role="radiogroup"] > label {
    width: 100%; background: var(--panel); border: 2px solid var(--line); border-radius: 10px;
    padding: 12px 16px; transition: all .12s ease; cursor: pointer;
}
div[role="radiogroup"] > label:hover { border-color: var(--blue); background: var(--panel2); }
div[role="radiogroup"] > label:has(input:checked) { border-color: var(--green); background: #12261a; }
div[role="radiogroup"] p { color: var(--text) !important; font: 500 15px/1.45 'JetBrains Mono', monospace; }

/* ---- поля ---- */
.stTextInput label p { color: var(--text) !important; font-weight: 600; }
div[data-baseweb="input"], div[data-baseweb="base-input"] { background: #010409 !important; border-radius: 10px; }
div[data-baseweb="input"] { border: 1px solid var(--line); }
div[data-baseweb="input"] input { color: var(--text) !important; -webkit-text-fill-color: var(--text); font-family: 'JetBrains Mono', monospace; background: #010409; }
div[data-baseweb="input"] input::placeholder { color: #8b949e; -webkit-text-fill-color: #8b949e; }

/* ---- метрики ---- */
[data-testid="stMetric"] { background: var(--panel); border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; }
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p { color: var(--muted) !important; font-weight: 600; }
[data-testid="stMetricValue"], [data-testid="stMetricValue"] div { color: var(--text) !important; font-family: 'JetBrains Mono', monospace; font-weight: 800; }

/* ---- прогресс, expander, код ---- */
.stProgress p { color: var(--muted) !important; font-family: 'JetBrains Mono', monospace; font-size: 13px; }
.stProgress > div > div > div > div { background: linear-gradient(90deg, #58a6ff, #56d364); }
[data-testid="stExpander"] { background: var(--panel); border: 1px solid var(--line) !important; border-radius: 12px; }
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary p, [data-testid="stExpander"] summary span { color: var(--text) !important; font-weight: 700; }
[data-testid="stExpander"] summary svg { fill: var(--text); color: var(--text); }
[data-testid="stCode"], [data-testid="stCode"] pre { background: #010409 !important; border-radius: 10px; }
[data-testid="stCode"] { border: 1px solid var(--line); }
[data-testid="stCode"] code { font-family: 'JetBrains Mono', monospace !important; font-size: 14px !important; }
div[data-testid="stAlert"] { border-radius: 10px; }
div[data-testid="stDataFrame"] { border: 1px solid var(--line); border-radius: 10px; overflow: hidden; }
[data-testid="stTable"] table { color: var(--text); }
[data-testid="stTable"] th, [data-testid="stTable"] td { color: var(--text) !important; border-color: var(--line) !important; }

.img-demo {
    background: var(--panel2); border: 2px dashed var(--line); border-radius: 10px;
    padding: 18px; text-align: center; font: 700 18px 'JetBrains Mono', monospace; color: var(--text);
}

@media (max-width: 640px) {
    .block-container { padding-left: .8rem; padding-right: .8rem; padding-top: .8rem; }
    .hero-body { padding: 16px 16px 14px; }
    .hero-body p { font-size: 15px; }
    .card { padding: 14px 15px; }
    .q-text { font-size: 17px; }
    div[role="radiogroup"] > label { padding: 11px 12px; }
    div[role="radiogroup"] p { font-size: 14px; }
}
</style>
""", unsafe_allow_html=True)


# ====================== ДАННЫЕ ИГРЫ ======================
@st.cache_resource
def get_leaderboard():
    """Общая таблица результатов (живёт, пока запущен сервер)."""
    return []


def demo_dataframe():
    df = pd.DataFrame({"Аты": ["Айбек", "Алия", "Данияр"], "Баға": [95, 88, 76]})
    st.dataframe(df, hide_index=True)


def demo_table():
    df = pd.DataFrame({"Аты": ["Айбек", "Алия", "Данияр"], "Баға": [95, 88, 76]}).set_index("Аты")
    st.table(df)


def demo_metric():
    c1, c2 = st.columns(2)
    c1.metric("Дәлдік", "95%")
    c2.metric("Сатылым", "1 250 000 ₸", "+12%")


def _months():
    return pd.DataFrame({"Ай": ["Қаңтар", "Ақпан", "Наурыз"], "Сатылым": [100, 150, 200]}).set_index("Ай")


def demo_line():
    st.line_chart(_months())


def demo_bar():
    st.bar_chart(_months())


def demo_image():
    st.markdown('<div class="img-demo">🖼️ photo.png<br><span class="muted">Өнім суреті</span></div>',
                unsafe_allow_html=True)


def demo_success():
    st.success("Деректер сәтті жүктелді!")


def demo_warning():
    st.warning("Файл таңдалмаған.")


def demo_error():
    st.error("Деректерді жүктеу кезінде қате пайда болды.")


# Для каждой функции: пример кода из презентации + живая демонстрация
FUNCS = {
    "dataframe": ('import pandas as pd\n\ndf = pd.DataFrame({\n    "Аты": ["Айбек", "Алия", "Данияр"],\n    "Баға": [95, 88, 76]\n})\nst.dataframe(df)', demo_dataframe),
    "table": ('st.dataframe(df)  # интерактивті\nst.table(df)      # статикалық', demo_table),
    "metric": ('st.metric("Дәлдік", "95%")\nst.metric("Сатылым", "1 250 000 ₸", "+12%")', demo_metric),
    "line": ('st.line_chart(data.set_index("Ай"))', demo_line),
    "bar": ('st.bar_chart(data.set_index("Ай"))', demo_bar),
    "image": ('st.image("photo.png", caption="Өнім суреті")', demo_image),
    "success": ('st.success("Деректер сәтті жүктелді!")', demo_success),
    "warning": ('st.warning("Файл таңдалмаған.")', demo_warning),
    "error": ('st.error("Деректерді жүктеу кезінде қате пайда болды.")', demo_error),
}

QUESTIONS = [
    {
        "type": "Выбор функции", "name": "Пропавшие данные", "fn": "dataframe",
        "story": "Архив студентов повреждён. Данные восстановлены, но оператору нужно самому сортировать столбцы и искать записи.",
        "question": "Какая функция покажет интерактивную таблицу?",
        "options": ["st.dataframe()", "st.table()", "st.metric()"],
        "correct": "st.dataframe()",
        "why": "st.dataframe() показывает DataFrame как интерактивную таблицу: можно сортировать столбцы, искать и увеличивать её.",
    },
    {
        "type": "Ситуация из практики", "name": "Итоговый отчёт", "fn": "table",
        "story": "Нужно вывести короткую итоговую таблицу в отчёте. Все строки должны быть видны сразу, а результат — зафиксирован.",
        "question": "Какую функцию лучше выбрать?",
        "options": ["st.line_chart()", "st.table()", "st.image()"],
        "correct": "st.table()",
        "why": "st.table() — статическая таблица: всё видно сразу. Она подходит для коротких итоговых таблиц, отчётов и зафиксированных результатов.",
    },
    {
        "type": "Выбор функции", "name": "Главная цифра", "fn": "metric",
        "story": "Руководителю нужно сразу увидеть точность модели — «Дәлдік: 95%» — крупно и понятно.",
        "question": "Какая функция показывает главный числовой показатель?",
        "options": ["st.metric()", "st.warning()", "st.dataframe()"],
        "correct": "st.metric()",
        "why": "st.metric() показывает главное число крупно и понятно. Он удобен на Dashboard и страницах аналитики.",
    },
    {
        "type": "Понимание примера", "name": "Зелёная стрелка", "fn": "metric",
        "story": "В презентации есть такой код:",
        "code": 'st.metric("Сатылым", "1 250 000 ₸", "+12%")',
        "question": "Что означает третий аргумент «+12%»?",
        "options": [
            "Изменение показателя (delta), положительное значение выводится зелёным",
            "Подпись под числом",
            "Название графика",
        ],
        "correct": "Изменение показателя (delta), положительное значение выводится зелёным",
        "why": "Третий аргумент st.metric() — это изменение (delta). Если оно положительное, оно показывается зелёным цветом со стрелкой вверх.",
    },
    {
        "type": "Ситуация из практики", "name": "Динамика продаж", "fn": "line",
        "story": "Нужно показать, как менялась температура (или продажи) во времени — от января к марту.",
        "question": "Какая функция лучше всего покажет изменение показателя во времени?",
        "options": ["st.bar_chart()", "st.line_chart()", "st.image()"],
        "correct": "st.line_chart()",
        "why": "st.line_chart() строит линейный график и показывает изменение показателя во времени.",
    },
    {
        "type": "Выбор функции", "name": "Сравнение показателей", "fn": "bar",
        "story": "Аналитику нужно сравнить показатели по месяцам: какой столбик выше, какой ниже.",
        "question": "Какая функция строит столбчатые графики для сравнения показателей?",
        "options": ["st.line_chart()", "st.bar_chart()", "st.success()"],
        "correct": "st.bar_chart()",
        "why": "st.bar_chart() — столбчатый (бағандық) график. Он сравнивает показатели между собой.",
    },
    {
        "type": "Понимание примера", "name": "Читаем код графика", "fn": "line",
        "story": "Фрагмент из презентации:",
        "code": 'data = pd.DataFrame({\n    "Ай": ["Қаңтар", "Ақпан", "Наурыз"],\n    "Сатылым": [100, 150, 200]\n})\nst.line_chart(data.set_index("Ай"))',
        "question": "Что покажет этот код?",
        "options": [
            "Линейный график роста продаж с января по март",
            "Таблицу с тремя строками",
            "Сообщение об ошибке",
        ],
        "correct": "Линейный график роста продаж с января по март",
        "why": "Продажи растут: 100 → 150 → 200. Месяцы выводятся по оси X, а st.line_chart() рисует линию.",
    },
    {
        "type": "Выбор функции", "name": "Картинка в интерфейсе", "fn": "image",
        "story": "На карточке товара нужно показать фото с подписью «Өнім суреті».",
        "question": "Какая функция отображает изображение?",
        "options": ["st.image()", "st.table()", "st.metric()"],
        "correct": "st.image()",
        "why": "st.image() выводит изображение. Ему передают путь к файлу или URL, а параметр caption задаёт подпись под картинкой.",
    },
    {
        "type": "Понимание примера", "name": "Подпись к фото", "fn": "image",
        "story": "Ещё один пример из презентации:",
        "code": 'st.image("photo.png", caption="Өнім суреті")',
        "question": "Для чего нужен параметр caption?",
        "options": ["Задаёт подпись под картинкой", "Задаёт путь к файлу", "Увеличивает картинку"],
        "correct": "Задаёт подпись под картинкой",
        "why": "caption — это текст под изображением. Путь к файлу или URL передаётся первым аргументом.",
    },
    {
        "type": "Ситуация из практики", "name": "Всё получилось", "fn": "success",
        "story": "Пользователь выбрал файл, и данные успешно загрузились.",
        "question": "Какое сообщение нужно показать?",
        "options": ["st.error()", "st.success()", "st.warning()"],
        "correct": "st.success()",
        "why": "st.success() сообщает об успешно выполненном действии, например: «Деректер сәтті жүктелді!».",
    },
    {
        "type": "Ситуация из практики", "name": "Файл не выбран", "fn": "warning",
        "story": "Пользователь нажал кнопку загрузки, но не выбрал файл. Нужно предупредить его — это не успех и не критическая ошибка.",
        "question": "Какое сообщение подойдёт?",
        "options": ["st.success()", "st.warning()", "st.error()"],
        "correct": "st.warning()",
        "why": "st.warning() — предупреждение, когда нужно обратить внимание пользователя, например: «Файл таңдалмаған».",
    },
    {
        "type": "Ситуация из практики", "name": "Сбой загрузки", "fn": "error",
        "story": "При загрузке данных произошёл сбой, и файл прочитать не удалось.",
        "question": "Какую функцию выбрать для сообщения об ошибке?",
        "options": ["st.warning()", "st.success()", "st.error()"],
        "correct": "st.error()",
        "why": "st.error() используется, когда произошла ошибка: «Деректерді жүктеу кезінде қате пайда болды».",
    },
    {
        "type": "Понимание примера", "name": "Читаем Dashboard", "fn": "metric",
        "story": "Фрагмент кода Dashboard из презентации:",
        "code": 'st.title("Сатылымдар Dashboard")\nst.metric("Жалпы сатылым", "450 000 ₸")\nst.dataframe(df)\nst.line_chart(df.set_index("Ай"))\nst.success("Деректер сәтті жүктелді!")',
        "question": "Какая строка выводит общую сумму продаж крупным числом?",
        "options": [
            'st.metric("Жалпы сатылым", "450 000 ₸")',
            "st.dataframe(df)",
            'st.success("Деректер сәтті жүктелді!")',
        ],
        "correct": 'st.metric("Жалпы сатылым", "450 000 ₸")',
        "why": "st.metric() выделяет главное число. st.dataframe() показывает таблицу, а st.success() — сообщение об успехе.",
    },
    {
        "type": "Верный вывод", "name": "Две таблицы", "fn": "table",
        "story": "Сравним две функции из презентации: st.dataframe(df) и st.table(df).",
        "question": "Какое утверждение верное?",
        "options": [
            "dataframe — интерактивная (сортировка, поиск), table — статическая",
            "dataframe — статическая, table — интерактивная",
            "Обе функции строят графики",
        ],
        "correct": "dataframe — интерактивная (сортировка, поиск), table — статическая",
        "why": "st.dataframe() — интерактивная таблица для больших данных, st.table() — статическая таблица для коротких итогов и отчётов.",
    },
]
TOTAL = len(QUESTIONS)
POINTS = 10


# ====================== СОСТОЯНИЕ ======================
DEFAULTS = {
    "started": False,
    "finished": False,
    "player": "",
    "mission": 0,
    "score": 0,
    "answers": {},
    "options": {},
    "result_saved": False,
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v


def start_game(name):
    rnd = random.Random()
    st.session_state.options = {i: rnd.sample(q["options"], len(q["options"])) for i, q in enumerate(QUESTIONS)}
    st.session_state.player = name.strip()
    st.session_state.mission = 0
    st.session_state.score = 0
    st.session_state.answers = {}
    st.session_state.finished = False
    st.session_state.result_saved = False
    st.session_state.started = True


def reset_game():
    for k in list(st.session_state.keys()):
        if k.startswith("choice_") or k == "name_input":
            del st.session_state[k]
    for k, v in DEFAULTS.items():
        st.session_state[k] = v if not isinstance(v, (dict, list)) else type(v)()


# ====================== ЗАГОЛОВОК ======================
st.markdown("""
<div class="hero">
<div class="winbar"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span><span class="fname">app.py</span></div>
<div class="hero-body">
<div class="cmd">$ streamlit run app.py</div>
<h1>DATA LAB <span class="acc">//</span> Спаси систему</h1>
<p>Сбой в аналитическом центре: таблицы, графики и уведомления не отображаются.
Выбирай правильные функции Streamlit и восстанавливай модули один за другим.</p>
<span class="pill">{n} миссий</span><span class="pill">python</span><span class="pill">streamlit</span><span class="pill">pandas</span>
</div>
</div>
""".replace("{n}", str(TOTAL)), unsafe_allow_html=True)


# ====================== ЭКРАН 1: СТАРТ ======================
if not st.session_state.started:
    st.markdown("""
<div class="card">
<span class="badge">README.md</span>
<h3>Твоя задача</h3>
<p>Пройди все миссии — в каждой нужно выбрать функцию Streamlit или правильно понять пример кода.
После ответа ты увидишь объяснение, пример и результат на экране.</p>
<p class="muted">Каждый участник играет самостоятельно: вводит имя, отвечает на вопросы и получает личный результат.</p>
</div>
""", unsafe_allow_html=True)
    name = st.text_input("Имя участника", key="name_input", placeholder="Введите имя участника", max_chars=40)
    if st.button("▶ run()", disabled=not name.strip()):
        start_game(name)
        st.rerun()
    if not name.strip():
        st.caption("Введи имя, чтобы начать.")
    st.stop()


# ====================== ЭКРАН 3: ИТОГИ ======================
if st.session_state.finished:
    score = st.session_state.score
    pct = round(score / TOTAL * 100)
    points = score * POINTS
    max_points = TOTAL * POINTS

    if pct >= 90:
        title, text, emoji = "Система полностью восстановлена!", "Отличная работа — ты отлично знаешь компоненты Streamlit.", "🏆"
    elif pct >= 60:
        title, text, emoji = "Система работает!", "Хороший результат. Повтори несколько функций, и будет идеально.", "🎉"
    else:
        title, text, emoji = "Система частично восстановлена", "Стоит ещё раз посмотреть презентацию и попробовать снова.", "💪"

    st.markdown(f'<div class="card"><span class="badge warm">final_report.log</span>'
                f'<h2>{emoji} {title}</h2><p>{text}</p></div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    c1.metric("Участник", st.session_state.player)
    c2.metric("Итоговый балл", f"{points} / {max_points}")
    c3, c4 = st.columns(2)
    c3.metric("Правильные ответы", f"{score} из {TOTAL}")
    c4.metric("Результат", f"{pct}%")

    if not st.session_state.result_saved:
        get_leaderboard().append({"Участник": st.session_state.player, "Правильно": score,
                                  "Баллы": points, "Результат": f"{pct}%"})
        st.session_state.result_saved = True
        if pct >= 90:
            st.balloons()

    st.markdown("### Твои ответы")
    report = pd.DataFrame({
        "Миссия": [q["name"] for q in QUESTIONS],
        "Твой ответ": [st.session_state.answers.get(i, {}).get("answer", "—") for i in range(TOTAL)],
        "Итог": ["✅ Верно" if st.session_state.answers.get(i, {}).get("correct") else "❌ Ошибка" for i in range(TOTAL)],
    })
    st.dataframe(report, hide_index=True)

    st.markdown("### 🏅 leaderboard")
    board = pd.DataFrame(get_leaderboard()).sort_values(["Баллы", "Участник"], ascending=[False, True])
    st.dataframe(board, hide_index=True)

    if st.button("➕ Следующий участник"):
        reset_game()
        st.rerun()
    st.stop()


# ====================== ЭКРАН 2: МИССИИ ======================
idx = st.session_state.mission
q = QUESTIONS[idx]

st.progress(idx / TOTAL, text=f"Восстановлено миссий: {idx} из {TOTAL}")
m1, m2 = st.columns(2)
m1.metric("Игрок", st.session_state.player)
m2.metric("Правильных ответов", st.session_state.score)

st.markdown(
    f'<div class="card"><span class="badge">mission_{idx + 1:02d} / {TOTAL:02d}</span>'
    f'<span class="badge warm">{html.escape(q["type"])}</span>'
    f'<h3>{html.escape(q["name"])}</h3><p>{html.escape(q["story"])}</p></div>',
    unsafe_allow_html=True,
)
if q.get("code"):
    st.code(q["code"], language="python")

st.markdown(f'<div class="q-text">{html.escape(q["question"])}</div>', unsafe_allow_html=True)

if idx not in st.session_state.answers:
    choice = st.radio("Выбери ответ:", st.session_state.options[idx], index=None,
                      key=f"choice_{idx}", label_visibility="collapsed")
    if st.button("submit_answer()", disabled=choice is None):
        ok = choice == q["correct"]
        st.session_state.answers[idx] = {"answer": choice, "correct": ok}
        if ok:
            st.session_state.score += 1
        st.rerun()
else:
    res = st.session_state.answers[idx]
    if res["correct"]:
        st.markdown('<div class="fb ok"><b>✔ PASSED</b> — модуль восстановлен, ответ верный.</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="fb bad"><b>✖ FAILED</b> — правильный ответ: <b>{html.escape(q["correct"])}</b></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="fb tip"><b>// Почему:</b> {html.escape(q["why"])}</div>', unsafe_allow_html=True)

    example_code, demo = FUNCS[q["fn"]]
    with st.expander("👀 Пример из презентации и результат", expanded=True):
        st.code(example_code, language="python")
        st.caption("Так это выглядит на экране:")
        demo()

    last = idx == TOTAL - 1
    if st.button("🏁 finish()" if last else "next_mission() →"):
        if last:
            st.session_state.finished = True
        else:
            st.session_state.mission += 1
        st.rerun()

st.markdown('<p class="muted" style="text-align:center;margin-top:28px;">DATA LAB • Учебная игра по теме '
            '«Деректерді, кестелерді және нәтижелерді көрсету»</p>', unsafe_allow_html=True)
