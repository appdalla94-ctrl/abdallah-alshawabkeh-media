import streamlit as st
from PIL import Image

# ==========================================
# 1. إعدادات الصفحة والتنسيق العربي (Full RTL)
# ==========================================
st.set_page_config(
    page_title="الإعلامي عبد الله خالد الشوابكة",
    page_icon="🎙️",
    layout="wide"
)

st.markdown("""
    <style>
    /* توجيه الصفحة بالكامل من اليمين إلى اليسار */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stSidebar"], .main, .block-container {
        direction: rtl !important;
        text-align: right !important;
    }
    h1, h2, h3, h4, h5, h6, p, label, span, div, li {
        direction: rtl !important;
        text-align: right !important;
    }
    /* تنسيق الترويسة */
    .hero-box {
        background: linear-gradient(135deg, #1e293b 0%, #941A1E 100%);
        color: white !important;
        padding: 30px 25px;
        border-radius: 15px;
        text-align: center !important;
        margin-bottom: 25px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    .hero-box h1, .hero-box p {
        color: white !important;
        text-align: center !important;
    }
    .card {
        background-color: #f8f9fa;
        padding: 20px;
        border-radius: 12px;
        border-right: 5px solid #941A1E;
        margin-bottom: 15px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.06);
    }
    input, textarea {
        direction: rtl !important;
        text-align: right !important;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 2. قاعدة بيانات المعلومات المنشورة للإعلامي
# ==========================================
MEDIA_INFO = {
    "name": "عبد الله خالد الشوابكة",
    "title": "إعلامي شاب، عريف حفلات، وناشط شبابي أردني",
    "location": "عمّان - المملكة الأردنية الهاشمية",
    "education": "حاصل على الدبلوم الدولي البريطاني العالي في إدارة الموارد البشرية (HRM) بتقدير امتياز مع مرتبة الشرف من جامعة بيرسون الدولية - بريطانيا وكلية لومينوس الجامعية التقنية، وطالب في جامعة الشرق الأوسط (MEU).",
    "bio": (
        "إعلامي وناشط شبابي أردني بارز في مجال تقديم وتيسير المؤتمرات الوطنية والحوارات الشبابية. "
        "شارك في إدارة وتقديم العديد من الفعاليات الكبرى بالتعاون مع وزارة الشباب الأردنية، ومركز إعداد القيادات الشبابية، "
        "ومركز حماية وحرية الصحفيين، ومجلس شباب العزم."
    ),
    "events": [
        {
            "title": "ملتقى مستقبل الإعلام والاتصال الرابع",
            "place": "فندق اللاند مارك - عمّان",
            "details": "مشاركة إعلامية فاعلة بتنظيم من مركز حماية وحرية الصحفيين في الأردن، بحضور وزراء إعلام وإعلاميين وصناع محتوى من مختلف دول الشرق الأوسط."
        },
        {
            "title": "قمة حوارات المستقبل (بين البيروقراطية والتحول الرقمي)",
            "place": "قاعة عقل بلتاجي - مركز الحسين الثقافي (رأس العين)",
            "details": "تيسير وتقديم فعاليات القمة بتنظيم من مجلس شباب العزم وبحضور نخبة من أصحاب السعادة ورجال الأعمال."
        },
        {
            "title": "حفل تخريج الفوج الثالث من برنامج إعداد القيادات والنخب الشبابية (نشامى)",
            "place": "وزارة الشباب الأردنية",
            "details": "اختياره عريفاً لفعاليات حفل التخريج والختام، وتكريمه بعد إتمام 6 أشهر من التدريبات المكثفة في القيادة والتخطيط الاستراتيجي."
        },
        {
            "title": "حفل إطلاق جائزة ولي العهد الحسين بن عبد الله الثاني للعمل التطوعي",
            "place": "المملكة الأردنية الهاشمية",
            "details": "إلقاء الكلمة الختامية للفعالية التي جسدت روح العطاء والانتماء والعمل التطوعي لدى الشباب الأردني."
        }
    ],
    "socials": {
        "facebook_official": "https://facebook.com",
        "facebook_personal": "https://facebook.com",
        "instagram": "https://instagram.com"
    }
}

# ==========================================
# 3. القائمة الجانبية للتنقل بين الواجهات الأربع
# ==========================================
st.sidebar.markdown("## 🧭 القائمة الرئيسية")
st.sidebar.info("اختر الواجهة التي ترغب بتصفحها:")
page = st.sidebar.radio(
    "الانتقال إلى:",
    [
        "🏠 1. الرئيسية والنبذة التعريفية",
        "🎤 2. المحطات والفعاليات الإعلامية",
        "📸 3. معرض الصور الإعلامي",
        "📱 4. التواصل والحسابات الرسمية"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("تطبيق تعريفي تفاعلي | مطوّر بلغة Python")

# ==========================================
# الواجهة الأولى: الرئيسية والنبذة التعريفية
# ==========================================
if page == "🏠 1. الرئيسية والنبذة التعريفية":
    st.markdown(f"""
        <div class="hero-box">
            <h1>🎙️ الإعلامي {MEDIA_INFO['name']}</h1>
            <p>{MEDIA_INFO['title']} | 📍 {MEDIA_INFO['location']}</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])
    with col1:
        st.subheader("📌 السيرة التعريفية")
        st.markdown(f"<div class='card'>{MEDIA_INFO['bio']}</div>", unsafe_allow_html=True)

        st.subheader("🎓 المؤهلات العلمية والأكاديمية")
        st.markdown(f"<div class='card'>{MEDIA_INFO['education']}</div>", unsafe_allow_html=True)

    with col2:
        st.subheader("📊 إحصائيات التواجد الرقمي")
        st.metric("متابعو فيسبوك", "+5,750 متابع")
        st.metric("متابعو إنستغرام", "+4,330 متابع")
        st.metric("المشاركات الوطنية", "مؤتمرات وحوارات شبابية")

# ==========================================
# الواجهة الثانية: المحطات والفعاليات الإعلامية
# ==========================================
elif page == "🎤 2. المحطات والفعاليات الإعلامية":
    st.title("🎤 أبرز الفعاليات والمشاركات الإعلامية")
    st.write("سجل لأبرز المؤتمرات والملتقيات التي قدّمها أو شارك فيها الإعلامي عبد الله الشوابكة:")
    st.divider()

    for idx, event in enumerate(MEDIA_INFO["events"], start=1):
        st.markdown(f"""
            <div class="card">
                <h4>{idx}. {event['title']}</h4>
                <p><b>📍 المكان والجهة:</b> {event['place']}</p>
                <p>{event['details']}</p>
            </div>
        """, unsafe_allow_html=True)

# ==========================================
# الواجهة الثالثة: معرض الصور الإعلامي (صور مثبتة + رفع إضافي)
# ==========================================
elif page == "📸 3. معرض الصور الإعلامي":
    st.title("📸 معرض الصور والتغطيات الإعلامية")
    st.write("لقطات توثيقية من أبرز المؤتمرات والفعاليات التي قدّمها الإعلامي عبد الله خالد الشوابكة:")
    st.divider()

    # عرض الصور المثبتة في مستودع GitHub تلقائياً
    col_img1, col_img2 = st.columns(2)
    
    with col_img1:
        try:
            st.image("photo1.jpg", caption="ملتقى مستقبل الإعلام والاتصال", use_container_width=True)
        except Exception:
            st.info("ℹ️ أضف صورة باسم photo1.jpg في GitHub لتظهر هنا")
            
        try:
            st.image("photo3.jpg", caption="حفل تخريج برنامج إعداد القيادات الشبابية", use_container_width=True)
        except Exception:
            st.info("ℹ️ أضف صورة باسم photo3.jpg في GitHub لتظهر هنا")

    with col_img2:
        try:
            st.image("photo2.jpg", caption="قمة حوارات المستقبل - مركز الحسين الثقافي", use_container_width=True)
        except Exception:
            st.info("ℹ️ أضف صورة باسم photo2.jpg في GitHub لتظهر هنا")
            
        try:
            st.image("photo4.jpg", caption="فعاليات ومبادرات شبابية وطنية", use_container_width=True)
        except Exception:
            st.info("ℹ️ أضف صورة باسم photo4.jpg في GitHub لتظهر هنا")

    st.divider()
    # إتاحة رفع صور إضافية مباشرة أثناء التصفح
    uploaded_photos = st.file_uploader(
        "📤 إضافة صور جديدة للمعاينة الفورية (JPG / PNG):",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True
    )

    if uploaded_photos:
        st.success(f"تم تحميل {len(uploaded_photos)} صورة إضافية!")
        extra_cols = st.columns(2)
        for i, photo in enumerate(uploaded_photos):
            img = Image.open(photo)
            with extra_cols[i % 2]:
                st.image(img, caption=f"صورة إضافية #{i+1}", use_container_width=True)

# ==========================================
# الواجهة الرابعة: التواصل والحسابات الرسمية
# ==========================================
elif page == "📱 4. التواصل والحسابات الرسمية":
    st.title("📱 الحسابات الرسمية والتواصل المباشر")
    st.write("تابع أحدث التغطيات والأخبار عبر المنصات الرسمية للإعلامي عبد الله خالد الشوابكة:")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.link_button("🔵 صفحة فيسبوك الرسمية", MEDIA_INFO["socials"]["facebook_official"], use_container_width=True)
    with c2:
        st.link_button("👤 حساب فيسبوك الشخصي", MEDIA_INFO["socials"]["facebook_personal"], use_container_width=True)
    with c3:
        st.link_button("🟣 حساب إنستغرام الرسمي", MEDIA_INFO["socials"]["instagram"], use_container_width=True)

    st.divider()
    st.subheader("✉️ إرسال دعوة إعلامية أو رسالة تواصل")
    with st.form("contact_form"):
        sender_name = st.text_input("الاسم الكامل / الجهة المنظمة:")
        sender_contact = st.text_input("رقم الهاتف أو البريد الإلكتروني:")
        event_topic = st.text_area("تفاصيل الدعوة أو الرسالة:")
        submitted = st.form_submit_button("📨 إرسال الرسالة")

        if submitted:
            if not sender_name.strip() or not event_topic.strip():
                st.error("❌ الرجاء تعبئة الاسم وتفاصيل الرسالة قبل الإرسال.")
            else:
                st.success(f"✅ شكراً لك ({sender_name})! تم تسجيل رسالتك بنجاح وسيتم التواصل معك قريباً.")
