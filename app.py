import streamlit as st
import pandas as pd
from streamlit_extras.chart_container import chart_container
from streamlit_extras.let_it_rain import rain
import hashlib

# --- 1. إعدادات الأمان والخصوصية ---
def make_hashes(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

def check_hashes(password, hashed_text):
    if make_hashes(password) == hashed_text:
        return True
    return False

# قاعدة بيانات وهمية (في الواقع نستخدم SQLite)
users_db = {"shahd": make_hashes("1234"), "student1": make_hashes("pass123")}

# --- 2. واجهة المستخدم والتصميم ---
st.set_page_config(page_title="منصة إنجازي التعليمية", page_icon="🎓", layout="wide")

def main():
    if 'logged_in' not in st.session_state:
        st.session_state['logged_in'] = False

    if not st.session_state['logged_in']:
        show_login_page()
    else:
        show_dashboard()

def show_login_page():
    st.title("🔐 تسجيل الدخول للمنصة")
    with st.container():
        user = st.text_input("اسم المستخدم (الاسم بالكامل)")
        passwd = st.text_input("كلمة المرور", type='password')
        if st.button("دخول"):
            if user in users_db and check_hashes(passwd, users_db[user]):
                st.session_state['logged_in'] = True
                st.session_state['user'] = user
                st.rerun()
            else:
                st.error("بيانات الدخول غير صحيحة")

def show_dashboard():
    user = st.session_state['user']
    st.sidebar.title(f"مرحباً {user} 👋")
    if st.sidebar.button("تسجيل خروج"):
        st.session_state['logged_in'] = False
        st.rerun()

    st.title("🚀 لوحة تحكم الإنجاز الدراسي")
    
    # قائمة الـ 8 مواد
    subjects = ["مقدمة في التعلم الإلكتروني", "مصادر سمعية", "مقدمة في البرمجة", "علوم نفسية", "البيئة و التنمية المستدامة", "طرق تدريس عامة", "تصوير رقمي", "الوسائل التعليمية"]
    
    # نظام التلاعيب (Points & Ranks)
    total_points = 0
    progress_data = {}

    cols = st.columns(4) # توزيع 8 مواد على صفين (كل صف 4)
    
    for i, sub in enumerate(subjects):
        with cols[i % 4]:
            st.markdown(f"### {sub}")
            # التفاعل مع المهام
            lec = st.checkbox(f"محاضرة", key=f"l_{sub}")
            sec = st.checkbox(f"سكشن", key=f"s_{sub}")
            task = st.checkbox(f"تكليف", key=f"t_{sub}")
            
            # حساب النسبة للمادة
            done = sum([lec, sec, task])
            prog_percent = int((done / 3) * 100)
            progress_data[sub] = prog_percent
            total_points += (done * 10)

            # --- الإبداع في الألوان (طلب صديقتك) ---
            if prog_percent < 40:
                color = "red"
                status = "🔴 خطر - مادة مهجورة"
            elif prog_percent < 80:
                color = "orange"
                status = "🟠 شغال - شد حيلك"
            else:
                color = "green"
                status = "🟢 ممتاز - إنجاز رائع"
            
            st.write(status)
            st.progress(prog_percent / 100)

    st.divider()

    # --- نظام التلاعيب الاحترافي (Gamification) ---
    st.header("🏆 مركز المكافآت والشارات")
    c1, c2 = st.columns(2)
    
    with c1:
        st.metric("إجمالي نقاطك الخبرة (XP)", f"{total_points} نقطة")
        # شارات الإنجاز
        if total_points > 200:
            st.success("🎖️ شارة: وحش المذاكرة")
            rain(emoji="🔥", font_size=54, falling_speed=5, animation_length="short")
        elif total_points > 100:
            st.info("🏅 شارة: الطالب المجتهد")
        else:
            st.warning("🎯 شارة: المبتديء المتحمس")

    with c2:
        # النسبة الكلية للترم
        avg_progress = sum(progress_data.values()) / len(subjects)
        st.metric("النسبة الكلية للمقررات", f"{avg_progress:.1f}%")
        
        # رسم بياني احترافي للإنجاز
        df = pd.DataFrame(list(progress_data.items()), columns=['المادة', 'النسبة'])
        st.bar_chart(df.set_index('المادة'))

    if avg_progress == 100:
        st.balloons()
        st.write("🎉 مبروك! لقد أتممت جميع المهام بنجاح باهر!")

if __name__ == '__main__':
    main()