import streamlit as st

# عنوان التطبيق
st.title("دليل التحاليل الطبية الشامل - كير لاب")

# القائمة الجانبية للتنقل
menu = ["الرئيسية", "حساب مقاومة الأنسولين (HOMA-IR)", "حساب الكالسيوم المتأين"]
choice = st.sidebar.selectbox("اختر الخدمة", menu)

if choice == "الرئيسية":
    st.write("مرحباً بك في تطبيق 'كير لاب'. اختر المعادلة من القائمة الجانبية للبدء.")

elif choice == "حساب مقاومة الأنسولين (HOMA-IR)":
    st.subheader("معادلة HOMA-IR")
    glucose = st.number_input("السكر الصائم (mg/dL)", value=100.0)
    insulin = st.number_input("الأنسولين (μU/mL)", value=10.0)
    
    if st.button("احسب"):
        homa = (glucose * insulin) / 405
        st.write(f"النتيجة: {homa:.2f}")

elif choice == "حساب الكالسيوم المتأين":
    st.subheader("حساب الكالسيوم المصحح")
    calcium = st.number_input("الكالسيوم الكلي (mg/dL)", value=9.0)
    albumin = st.number_input("الألبومين (g/dL)", value=4.0)
    
    if st.button("احسب"):
        corrected_cal = calcium + 0.8 * (4.0 - albumin)
        st.write(f"الكالسيوم المصحح: {corrected_cal:.2f} mg/dL")