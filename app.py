import streamlit as st
import pandas as pd
import time

st.set_page_config(
    page_title="DATA LAB — Спаси систему",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- STYLE ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Inter:wght@400;500;600;700;800&display=swap');
    .stApp {
        background: radial-gradient(circle at 15% 0%, #13283a 0%, #080d16 42%, #05080e 100%);
        color: #e8f1f8;
    }
    h1, h2, h3, p, label, div { font-family: 'Inter', sans-serif; }
    .hero {
        padding: 28px 30px;
        border: 1px solid #24506a;
        border-radius: 18px;
        background: linear-gradient(120deg, rgba(12,31,46,.96), rgba(10,16,29,.94));
        box-shadow: 0 0 35px rgba(0,190,255,.08);
        margin-bottom: 18px;
    }
    .eyebrow {
        color: #55d8ff; font-family: 'Share Tech Mono', monospace;
        letter-spacing: 3px; font-size: 12px;
    }
    .hero h1 {
        font-size: clamp(30px, 5vw, 54px); margin: 8px 0;
        color: #f3fbff; font-weight: 800;
    }
    .hero p { color: #a9bdca; font-size: 16px; max-width: 850px; }
    .panel {
        background: rgba(13,23,36,.92); border: 1px solid #20384b;
        border-radius: 15px; padding: 18px 20px; margin: 10px 0;
    }
    .tag {
        display: inline-block; border: 1px solid #25617b; color: #70ddff;
        background: #0d2636; border-radius: 99px; padding: 5px 11px;
        font: 12px 'Share Tech Mono', monospace; margin-right: 6px;
    }
    .mission {
        font: 13px 'Share Tech Mono', monospace; color: #5cdbff;
        letter-spacing: 2px; text-transform: uppercase;
    }
    .terminal {
        background: #03080d; border: 1px solid #1c5264; border-radius: 12px;
        padding: 16px; color: #83f2bf; font: 14px 'Share Tech Mono', monospace;
        line-height: 1.8;
    }
    .small-muted { color: #91a6b5; font-size: 13px; }
    div.stButton > button {
        border-radius: 10px; border: 1px solid #277b99;
        background: linear-gradient(90deg, #0c526c, #087b8f);
        color: white; font-weight: 700; min-height: 44px;
    }
    div.stButton > button:hover { border-color: #70e4ff; color: white; }
    [data-testid="stMetric"] {
        background: #0c1926; border: 1px solid #1d4055;
        padding: 13px 16px; border-radius: 12px;
    }
    .stProgress > div > div > div > div { background: #36c8ed; }
    footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

MISSIONS = [
    {
        "name": "Пропавшие данные",
        "code": "MISSION 01 / DATABASE RECOVERY",
        "story": "Архив сотрудников повреждён. Данные удалось восстановить, но оператору нужно самостоятельно искать записи и сортировать оценки.",
        "task": "Какой компонент позволит показать интерактивную таблицу?",
        "options": ["st.table()", "st.dataframe()", "st.metric()"],
        "correct": "st.dataframe()",
        "why": "st.dataframe() показывает интерактивную таблицу: её можно сортировать, искать в ней данные и прокручивать.",
        "preview": "table",
    },
    {
        "name": "Неизвестная статистика",
        "code": "MISSION 02 / ANALYTICS RESTORE",
        "story": "Система продаж работает, но график исчез. Нужно увидеть, как показатель менялся от января к марту.",
        "task": "Какой компонент лучше всего покажет изменение показателя во времени в виде линии?",
        "options": ["st.bar_chart()", "st.line_chart()", "st.image()"],
        "correct": "st.line_chart()",
        "why": "st.line_chart() отображает изменение показателей во времени с помощью линейного графика.",
        "preview": "line",
    },
    {
        "name": "Критическое уведомление",
        "code": "MISSION 03 / ALERT SYSTEM",
        "story": "Пользователь нажал кнопку загрузки, но не выбрал файл. Система должна предупредить его, не сообщая об успешной загрузке и не показывая критическую ошибку.",
        "task": "Какое сообщение нужно вывести?",
        "options": ["st.success()", "st.warning()", "st.error()"],
        "correct": "st.warning()",
        "why": "st.warning() используется для предупреждения пользователя. st.success() сообщает об успехе, а st.error() — об ошибке.",
        "preview": "alert",
    },
    {
        "name": "Финальная сборка Dashboard",
        "code": "MISSION 04 / DASHBOARD REBUILD",
        "story": "Система почти восстановлена. Руководителю нужно сразу увидеть общую сумму продаж, таблицу по месяцам и сообщение об успешной загрузке.",
        "task": "Какой компонент покажет общую сумму крупным числовым показателем?",
        "options": ["st.metric()", "st.dataframe()", "st.success()"],
        "correct": "st.metric()",
        "why": "st.metric() выделяет главное числовое значение, например общую сумму продаж, количество пользователей или точность.",
        "preview": "metric",
    },
]

def reset_game():
    # Начинается отдельная попытка нового участника.
    for key in ["started", "mission", "score", "answers", "finished", "player"]:
        st.session_state.pop(key, None)

if "leaderboard" not in st.session_state:
    st.session_state.leaderboard = []

defaults = {
    "started": False,
    "mission": 0,
    "score": 0,
    "answers": {},
    "finished": False,
    "player": "",
    "result_saved": False,
    "leaderboard": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------- HEADER ----------
st.markdown("""
<div class="hero">
  <div class="eyebrow">◉ CENTRAL CONTROL // LIVE INCIDENT</div>
  <h1>DATA LAB <span style="color:#4bdcff">—</span> СПАСИ СИСТЕМУ</h1>
  <p>Авария в аналитическом центре. Четыре подсистемы отключены.
  Каждый участник самостоятельно восстанавливает отображение данных, графики и уведомления,
  используя компоненты Streamlit.</p>
  <span class="tag">4 МИССИИ</span><span class="tag">КОМАНДНАЯ ИГРА</span><span class="tag">PYTHON × STREAMLIT</span>
</div>
""", unsafe_allow_html=True)

if not st.session_state.started:
    left, right = st.columns([1.25, 1])
    with left:
        st.markdown('<div class="panel"><div class="mission">INCOMING TRANSMISSION</div><h3>Сообщение от центрального сервера</h3><p>«Внимание! Обнаружен сбой в модуле визуализации. Таблицы недоступны, аналитика не отображается, система уведомлений работает некорректно. До полной остановки осталось несколько минут. Нужна ваша помощь».</p><div class="terminal">> SYSTEM STATUS: CRITICAL<br>> DATA MODULE: OFFLINE<br>> CHART MODULE: OFFLINE<br>> ALERT MODULE: UNSTABLE<br>> OPERATOR REQUIRED: YOU</div></div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel"><div class="mission">MISSION BRIEFING</div><h3>Ваша задача</h3><p>Пройдите 4 миссии. В каждой нужно выбрать компонент Streamlit, который решит проблему. После ответа система покажет результат и короткое объяснение.</p><p class="small-muted">Каждый участник играет отдельно: вводит своё имя, проходит 4 миссии и получает личный результат.</p></div>', unsafe_allow_html=True)
        st.text_input("Имя участника", key="player")
        st.caption("Каждый участник проходит все миссии самостоятельно. Результат сохраняется в таблице лидеров на этом устройстве.")
        if st.button("▶ НАЧАТЬ СВОЮ ИГРУ", use_container_width=True, disabled=not st.session_state.player.strip()):
            st.session_state.started = True
            st.session_state.score = 0
            st.session_state.mission = 0
            st.session_state.answers = {}
            st.session_state.finished = False
            st.rerun()
    st.stop()

if st.session_state.finished:
    st.markdown('<div class="panel"><div class="mission">SYSTEM REPORT / FINAL</div><h2>Система восстановлена</h2><p>Все миссии завершены. Центральный сервер получил итоговый отчёт.</p></div>', unsafe_allow_html=True)
    score = st.session_state.score
    total = len(MISSIONS)
    pct = round(score / total * 100)
    c1, c2, c3 = st.columns(3)
    c1.metric("Участник", st.session_state.player or "Без имени")
    c2.metric("Правильные ответы", f"{score}/{total}")
    c3.metric("Результат", f"{pct}%")
    # Сохраняем результат участника один раз после завершения.
    if not st.session_state.get("result_saved", False):
        st.session_state.leaderboard.append({
            "Участник": st.session_state.player or "Без имени",
            "Баллы": score,
            "Результат": f"{pct}%",
        })
        st.session_state.result_saved = True
    if score == 4:
        st.success("Идеальная работа! Все модули восстановлены без ошибок.")
    elif score >= 2:
        st.info("Система работает, но некоторые модули требуют повторной проверки.")
    else:
        st.warning("Система частично восстановлена. Стоит повторить назначение компонентов.")
    st.subheader("Итоговый отчёт")
    report = pd.DataFrame({
        "Миссия": [m["name"] for m in MISSIONS],
        "Ответ команды": [st.session_state.answers.get(i, {}).get("answer", "—") for i in range(total)],
        "Результат": ["Верно" if st.session_state.answers.get(i, {}).get("correct") else "Ошибка" for i in range(total)],
    })
    st.dataframe(report, use_container_width=True, hide_index=True)
    st.subheader("Таблица результатов участников")
    leaderboard = pd.DataFrame(st.session_state.leaderboard)
    leaderboard = leaderboard.sort_values(["Баллы", "Участник"], ascending=[False, True])
    st.dataframe(leaderboard, use_container_width=True, hide_index=True)
    if st.button("➕ СЛЕДУЮЩИЙ УЧАСТНИК", use_container_width=True):
        st.session_state.result_saved = False
        reset_game()
        st.rerun()
    st.stop()

idx = st.session_state.mission
m = MISSIONS[idx]
progress = idx / len(MISSIONS)
st.progress(progress, text=f"Восстановлено миссий: {idx} из {len(MISSIONS)}")

s1, s2, s3 = st.columns(3)
s1.metric("Очки участника", st.session_state.score)
s2.metric("Текущая миссия", f"{idx + 1}/{len(MISSIONS)}")
s3.metric("Статус системы", "ВОССТАНОВЛЕНИЕ", delta="В процессе")

st.markdown(f'<div class="panel"><div class="mission">{m["code"]}</div><h2>{m["name"]}</h2><p>{m["story"]}</p></div>', unsafe_allow_html=True)

# Mission-specific visual demonstration
if m["preview"] == "table":
    demo = pd.DataFrame({"Сотрудник": ["Алия", "Данияр", "Марат", "Айбек"], "Отдел": ["Аналитика", "Разработка", "Безопасность", "Аналитика"], "Оценка": [92, 76, 98, 88]})
    st.caption("Фрагмент восстановленного архива")
    st.dataframe(demo, use_container_width=True, hide_index=True)
elif m["preview"] == "line":
    demo = pd.DataFrame({"Ай": ["Қаңтар", "Ақпан", "Наурыз"], "Сатылым": [100, 150, 200]}).set_index("Ай")
    st.caption("Данные есть — нужно восстановить правильный вид графика")
    st.line_chart(demo)
elif m["preview"] == "alert":
    st.warning("Файл таңдалмаған. / Файл не выбран.")
    st.caption("Выберите тип уведомления, который соответствует этой ситуации.")
elif m["preview"] == "metric":
    a, b = st.columns(2)
    a.metric("Общие продажи", "450 000 ₸", "+12%")
    b.metric("Количество заказов", "1 250")

st.markdown("### Задание оператора")
st.markdown(f"**{m['task']}**")

if idx not in st.session_state.answers:
    choice = st.radio("Выберите решение:", m["options"], index=None, key=f"choice_{idx}")
    if st.button("ПОДТВЕРДИТЬ РЕШЕНИЕ", disabled=choice is None, use_container_width=True):
        is_correct = choice == m["correct"]
        st.session_state.answers[idx] = {"answer": choice, "correct": is_correct}
        if is_correct:
            st.session_state.score += 1
        st.rerun()
else:
    result = st.session_state.answers[idx]
    if result["correct"]:
        st.success("МОДУЛЬ ВОССТАНОВЛЕН! Правильное решение.")
    else:
        st.error(f"Решение не подошло. Правильный ответ: {m['correct']}")
    st.info(m["why"])
    if idx < len(MISSIONS) - 1:
        if st.button("ПЕРЕЙТИ К СЛЕДУЮЩЕЙ МИССИИ →", use_container_width=True):
            st.session_state.mission += 1
            st.rerun()
    else:
        if st.button("ЗАВЕРШИТЬ ВОССТАНОВЛЕНИЕ →", use_container_width=True):
            st.session_state.finished = True
            st.rerun()

st.markdown("---")
st.markdown('<p class="small-muted">DATA LAB // TRAINING SIMULATION • Учебная игра по теме отображения данных в Streamlit</p>', unsafe_allow_html=True)
