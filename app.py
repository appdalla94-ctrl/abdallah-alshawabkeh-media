import os
import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="الإعلامي عبد الله خالد الشوابكة | المنصة الرسمية",
    page_icon="🎙️",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://googleapis.com');
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stSidebar"], .main, .block-container {
    direction: rtl !important;
    text-align: right !important;
    font-family: 'Cairo', sans-serif !important;
}
h1, h2, h3, h4, h5, h6, p, label, span, div, li, button {
    direction: rtl !important;
    text-align: right !important;
    font-family: 'Cairo', sans-serif !important;
}
.brand-logo {
    width: 85px;
    height: 85px;
    margin: 0 auto 12px auto;
    background: linear-gradient(135deg, #0B192C 0%, #8B1E24 100%);
    border: 3px solid #C5A059;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #C5A059 !important;
    font-size: 28px;
    font-weight: 800;
    letter-spacing: 2px;
    box-shadow: 0 4px 15px rgba(197, 160, 89, 0.35);
}
.hero-banner {
    background: linear-gradient(135deg, #0B192C 0%, #162B4D 55%, #8B1E24 100%);
    color: #FFFFFF !important;
    padding: 35px 25px;
    border-radius: 16px;
    border-bottom: 5px solid #C5A059;
    text-align: center !important;
    margin-bottom: 28px;
    box-shadow: 0 8px 24px rgba(11, 25, 44, 0.2);
}
.hero-banner h1, .hero-banner p, .hero-banner div {
    text-align: center !important;
}
.hero-banner h1 {
    color: #FFFFFF !important;
    font-weight: 800;
    font-size: 2.3rem;
    margin-bottom: 6px;
}
.hero-subtitle {
    color: #C5A059 !important;
    font-size: 1.15rem;
    font-weight: 700;
    margin-bottom: 8px;
}
.hero-location {
    color: #E2E8F0 !important;
    font-size: 0.95rem;
}
.media-card {
    background-color: #FFFFFF;
    padding: 22px;
    border-radius: 12px;
    border-right: 5px solid #8B1E24;
    border-top: 1px solid #E2E8F0;
    border-left: 1px solid #E2E8F0;
    border-bottom: 1px solid #E2E8F0;
    margin-bottom: 16px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.04);
}
.media-card h4 {
    color: #0B192C !important;
    font-weight: 700;
    margin-bottom: 8px;
}
.gold-badge {
    background-color: #0B192C;
    color: #C5A059 !important;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 700;
    display: inline-block;
    margin-bottom: 10px;
    border: 1px solid #C5A059;
}
input, textarea {
    direction: rtl !important;
    text-align: right !important;
}
.brand-footer {
    text-align: center !important;
    padding: 15px;
    margin-top: 30px;
    border-top: 2px solid #C5A059;
    color: #0B192C !important;
    font-size: 0.9rem;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

MEDIA_INFO = {
    "name": "عبد الله خالد الشوابكة",
    "initials": "AS",
    "title": "إعلامي شاب • عريف حفلات ومؤتمرات • ناشط شبابي أردني",
    "location": "عمّان - المملكة الأردنية الهاشمية",
    "education": "حاصل على الدبلوم الدولي البريطاني العالي في إدارة الموارد البشرية (HRM) بتقدير امتياز مع مرتبة الشرف من جامعة بيرسون الدولية - بريطانيا وكلية لومينوس الجامعية التقنية، وطالب في جامعة الشرق الأوسط (MEU).",
    "bio": "إعلامي وناشط شبابي أردني بارز في مجال تقديم وتيسير المؤتمرات الوطنية والحوارات الشبابية. شارك في إدارة وتقديم العديد من الفعاليات الكبرى بالتعاون مع وزارة الشباب الأردنية، ومركز إعداد القيادات الشبابية، ومركز حماية وحرية الصحفيين، ومجلس شباب العزم.",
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
        "facebook_official": "https://www.facebook.com/abdullah.alshobaki/",
        "facebook_personal": "https://www.facebook.com/abdallah.alshawabkehh/",
        "instagram": "https://www.instagram.com/abdallah__alshawabkeh/"
    }
}
current_dir = os.path.dirname(os.path.abspath(__file__))
image_files = sorted([
    f for f in os.listdir(current_dir)
    if f.lower().endswith((".jpg", ".jpeg", ".png"))
])

st.sidebar.markdown(f"""
<div style="text-align: center; padding: 10px 0;">
    <div class="brand-logo">{MEDIA_INFO['initials']}</div>
    <h3 style="text-align: center !important; color: #0B192C; margin-bottom: 2px;">عبد الله الشوابكة</h3>
    <p style="text-align: center !important; color: #8B1E24; font-size: 0.85rem; font-weight: 700;">المنصة الإعلامية الرسمية</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
page = st.sidebar.radio(
    "🧭 تصفح أقسام المنصة:",
    [
        "🏠 1. الرئيسية والبطاقة التعريفية",
        "🎤 2. المحطات والفعاليات الإعلامية",
        "📸 3. معرض الصور والتغطيات",
        "📱 4. التواصل والحسابات الرسمية"
    ]
)
st.sidebar.markdown("---")
st.sidebar.caption("© جميع الحقوق محفوظة للإعلامي عبد الله خالد الشوابكة")

if page == "🏠 1. الرئيسية والبطاقة التعريفية":
    st.markdown(f"""
    <div class="hero-banner">
        <div class="brand-logo">{MEDIA_INFO['initials']}</div>
        <h1>الإعلامي {MEDIA_INFO['name']}</h1>
        <div class="hero-subtitle">{MEDIA_INFO['title']}</div>
        <div class="hero-location">📍 {MEDIA_INFO['location']}</div>
    </div>
    """, unsafe_allow_html=True)

    col_profile, col_bio, col_stats = st.columns([1.1, 1.8, 1.1])
    with col_profile:
        st.subheader("🖼️ الصورة الرسمية")
        if image_files:
            st.image(os.path.join(current_dir, image_files[0]), caption="الإعلامي عبد الله خالد الشوابكة", use_container_width=True)
        else:
            st.info("الصورة الشخصية الرسمية")

    with col_bio:
        st.subheader("📌 السيرة التعريفية")
        st.markdown(f"<div class='media-card'><span class='gold-badge'>نبذة إعلامية</span><p>{MEDIA_INFO['bio']}</p></div>", unsafe_allow_html=True)
        st.subheader("🎓 المؤهلات العلمية والأكاديمية")
        st.markdown(f"<div class='media-card'><span class='gold-badge'>التحصيل الأكاديمي</span><p>{MEDIA_INFO['education']}</p></div>", unsafe_allow_html=True)

    with col_stats:
        st.subheader("📊 الحضور الرقمي")
        st.metric("متابعو فيسبوك", "+5,750 متابع")
        st.metric("متابعو إنستغرام", "+4,330 متابع")
        st.metric("التخصص الإعلامي", "تقديم وتيسير المؤتمرات")

elif page == "🎤 2. المحطات والفعاليات الإعلامية":
    st.title("🎤 أبرز الفعاليات والمشاركات الإعلامية")
    st.write("سجل لأبرز المؤتمرات والملتقيات الوطنية التي قدّمها أو شارك فيها الإعلامي عبد الله الشوابكة:")
    st.divider()
    for idx, event in enumerate(MEDIA_INFO["events"], start=1):
        st.markdown(f"""
        <div class="media-card">
            <span class="gold-badge">محطة إعلامية #{idx}</span>
            <h4>{event['title']}</h4>
            <p><b>📍 المكان والجهة المنظمة:</b> {event['place']}</p>
            <p>{event['details']}</p>
        </div>
        """, unsafe_allow_html=True)

elif page == "📸 3. معرض الصور والتغطيات":
    st.title("📸 معرض الصور والتغطيات الإعلامية")
    st.write("لقطات توثيقية من أبرز المؤتمرات والفعاليات التي قدّمها الإعلامي عبد الله خالد الشوابكة:")
    st.divider()
    captions = [
        "ملتقى مستقبل الإعلام والاتصال",
        "قمة حوارات المستقبل - مركز الحسين الثقافي",
        "حفل تخريج برنامج إعداد القيادات الشبابية",
        "فعاليات ومبادرات شبابية وطنية",
        "مشاركات إعلامية وحوارات شبابية"
    ]
    if image_files:
        col_img1, col_img2 = st.columns(2)
        for idx, img_name in enumerate(image_files):
            img_path = os.path.join(current_dir, img_name)
            cap = captions[idx] if idx < len(captions) else f"تغطية إعلامية #{idx + 1}"
            if idx % 2 == 0:
                with col_img1:
                    st.image(img_path, caption=cap, use_container_width=True)
            else:
                with col_img2:
                    st.image(img_path, caption=cap, use_container_width=True)
    else:
        st.info("ℹ️ لم يتم العثور على صور في المستودع حالياً.")

    st.divider()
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
    st.subheader("✉️ إرسال دعوة إعلامية أو رسالة مباشرة عبر واتساب")
    with st.form("contact_form"):
        sender_name = st.text_input("الاسم الكامل / الجهة المنظمة:")
        event_topic = st.text_area("تفاصيل الدعوة أو الرسالة:")
        submitted = st.form_submit_button("📲 تجهيز الرسالة للإرسال عبر واتساب")
        
        if submitted:
            if not sender_name.strip() or not event_topic.strip():
                st.error("❌ الرجاء تعبئة الاسم وتفاصيل الرسالة أولاً.")
            else:
                import urllib.parse
                phone_number = "962785358055"  # ضع رقم هاتفك هنا مع رمز الأردن 962
                msg = f"مرحباً أستاذ عبد الله، معك {sender_name}.\nتفاصيل الدعوة/الرسالة:\n{event_topic}"
                whatsapp_url = f"https://wa.me{phone_number}?text={urllib.parse.quote(msg)}"
                st.success("✅ الرسالة جاهزة! اضغط على الزر الأخضر بالأسفل لإرسالها مباشرة:")
                st.link_button("🟢 إرسال الآن عبر واتساب", whatsapp_url, use_container_width=True)


st.markdown("""
<div class="brand-footer">
    المنصة الإعلامية الرسمية للإعلامي عبد الله خالد الشوابكة (AS) | عمّان - الأردن 🇯🇴
</div>
""", unsafe_allow_html=True)

