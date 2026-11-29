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
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');

html, body, .stApp, [class*="css"] { font-family: 'Nunito', sans-serif; }
.stApp {
    background: linear-gradient(160deg, #fff7ef 0%, #f6f1ff 55%, #e9f7f5 100%);
    color: #2d2a4a;
}
header[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }
.block-container { max-width: 760px; padding-top: 1.6rem; padding-bottom: 3rem; }

h1, h2, h3, p, li, label, span, div { color: #2d2a4a; }

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(14px); }
    to   { opacity: 1; transform: translateY(0); }
}

.hero {
    background: linear-gradient(135deg, #7c6cf0 0%, #9b8cff 50%, #ff9f7f 120%);
    border-radius: 26px; padding: 30px 28px; margin-bottom: 18px;
    box-shadow: 0 14px 34px rgba(124,108,240,.28);
    animation: fadeUp .6s ease both;
}
.hero, .hero * { color: #ffffff !important; }
.hero .pill {
    display: inline-block; background: rgba(255,255,255,.22);
    border-radius: 99px; padding: 5px 14px; font-size: 13px; font-weight: 700;
    margin: 0 6px 6px 0;
}
.hero h1 { font-size: clamp(28px, 6vw, 44px); font-weight: 900; margin: 10px 0 8px; line-height: 1.1; }
.hero p { font-size: 16px; line-height: 1.55; opacity: .95; margin: 0 0 12px; }

.card {
    background: #ffffff; border-radius: 22px; padding: 22px 24px; margin: 12px 0;
    border: 1px solid #ece7fb; box-shadow: 0 8px 24px rgba(80,60,160,.08);
    animation: fadeUp .5s ease both;
}
.card h3, .card h2 { margin: 4px 0 8px; font-weight: 800; }
.card p { line-height: 1.6; margin: 0 0 6px; }
.badge {
    display: inline-block; border-radius: 99px; padding: 4px 13px; margin-right: 6px;
    font-size: 12px; font-weight: 800; letter-spacing: .3px;
    background: #efeaff; color: #5b49d6 !important;
}
.badge.warm { background: #ffece4; color: #d4582d !important; }
.muted { color: #7b7897 !important; font-size: 14px; }

.q-text { font-size: 19px; font-weight: 800; margin: 14px 0 4px; }

/* Кнопки */
div.stButton > button {
    width: 100%; min-height: 50px; border-radius: 16px; border: none;
    background: linear-gradient(90deg, #7c6cf0, #9b6cf0); color: #ffffff;
    font-weight: 800; font-size: 16px; font-family: 'Nunito', sans-serif;
    box-shadow: 0 8px 18px rgba(124,108,240,.28);
    transition: transform .15s ease, box-shadow .15s ease;
}
div.stButton > button p { color: #ffffff !important; font-weight: 800; }
div.stButton > button:hover {
    transform: translateY(-2px); box-shadow: 0 12px 24px rgba(124,108,240,.38);
    color: #ffffff; border: none;
}
div.stButton > button:disabled { background: #d9d5ea; box-shadow: none; }

/* Варианты ответа */
div[role="radiogroup"] { gap: 8px; }
div[role="radiogroup"] > label {
    width: 100%; background: #ffffff; border: 2px solid #e7e2f7; border-radius: 16px;
    padding: 12px 16px; transition: all .15s ease; cursor: pointer;
}
div[role="radiogroup"] > label:hover { border-color: #9b8cff; background: #faf8ff; transform: translateX(3px); }
div[role="radiogroup"] > label:has(input:checked) { border-color: #7c6cf0; background: #f1eeff; }
div[role="radiogroup"] p { font-size: 16px; font-weight: 600; }

/* Поле ввода */
div[data-baseweb="input"] { border-radius: 14px; background: #ffffff; }
div[data-baseweb="input"] input { color: #2d2a4a; font-weight: 600; }

/* Метрики */
[data-testid="stMetric"] {
    background: #ffffff; border: 1px solid #ece7fb; border-radius: 18px;
    padding: 14px 16px; box-shadow: 0 6px 16px rgba(80,60,160,.07);
}
[data-testid="stMetricLabel"] p { color: #7b7897 !important; font-weight: 700; }
[data-testid="stMetricValue"] { color: #2d2a4a; font-weight: 900; }

.stProgress > div > div > div > div { background: linear-gradient(90deg, #7c6cf0, #ff9f7f); }
div[data-testid="stAlert"] { border-radius: 16px; }
div[data-testid="stDataFrame"] { border-radius: 14px; overflow: hidden; }
pre, code { font-size: 14px !important; }

.img-demo {
    background: #f6f3ff; border-radius: 16px; padding: 18px; text-align: center;
    border: 2px dashed #c9bfff; font-weight: 800; font-size: 18px;
}

@media (max-width: 640px) {
    .block-container { padding-left: .9rem; padding-right: .9rem; padding-top: 1rem; }
    .hero { padding: 22px 18px; border-radius: 20px; }
    .hero p { font-size: 15px; }
    .card { padding: 16px 16px; border-radius: 18px; }
    .q-text { font-size: 17px; }
    div[role="radiogroup"] > label { padding: 11px 12px; }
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
<span class="pill">📊 DATA LAB</span><span class="pill">🎯 {n} миссий</span><span class="pill">🐍 Python × Streamlit</span>
<h1>Спаси систему ✨</h1>
<p>В аналитическом центре сбой: таблицы, графики и уведомления перестали отображаться.
Выбирай правильные функции Streamlit и возвращай систему к жизни!</p>
</div>
""".replace("{n}", str(TOTAL)), unsafe_allow_html=True)


# ====================== ЭКРАН 1: СТАРТ ======================
if not st.session_state.started:
    st.markdown("""
<div class="card">
<span class="badge">Как играть</span>
<h3>Твоя задача</h3>
<p>Пройди все миссии — в каждой нужно выбрать функцию Streamlit или правильно понять пример кода.
После ответа ты увидишь объяснение, пример и результат на экране.</p>
<p class="muted">Каждый участник играет самостоятельно: вводит имя, отвечает на вопросы и получает личный результат.</p>
</div>
""", unsafe_allow_html=True)
    name = st.text_input("Как тебя зовут?", key="name_input", placeholder="Введите имя участника", max_chars=40)
    if st.button("▶ Начать игру", disabled=not name.strip()):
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

    st.markdown(f'<div class="card"><span class="badge warm">Итоговый отчёт</span>'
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

    st.markdown("### 🏅 Таблица участников")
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
    f'<div class="card"><span class="badge">Миссия {idx + 1} / {TOTAL}</span>'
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
    if st.button("Подтвердить ответ", disabled=choice is None):
        ok = choice == q["correct"]
        st.session_state.answers[idx] = {"answer": choice, "correct": ok}
        if ok:
            st.session_state.score += 1
        st.rerun()
else:
    res = st.session_state.answers[idx]
    if res["correct"]:
        st.success("🎉 Модуль восстановлен! Правильный ответ.")
    else:
        st.error(f"Не совсем. Правильный ответ: {q['correct']}")
    st.info(f"💡 {q['why']}")

    example_code, demo = FUNCS[q["fn"]]
    with st.expander("👀 Пример из презентации и результат", expanded=True):
        st.code(example_code, language="python")
        st.caption("Так это выглядит на экране:")
        demo()

    last = idx == TOTAL - 1
    if st.button("🏁 Завершить восстановление" if last else "Следующая миссия →"):
        if last:
            st.session_state.finished = True
        else:
            st.session_state.mission += 1
        st.rerun()

st.markdown('<p class="muted" style="text-align:center;margin-top:28px;">DATA LAB • Учебная игра по теме '
            '«Деректерді, кестелерді және нәтижелерді көрсету»</p>', unsafe_allow_html=True)
