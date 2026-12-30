import os
import streamlit as st
from PIL import Image

# ==========================================
# 1. إعدادات الصفحة والهوية البصرية الإعلامية (Media Brand Identity)
# ==========================================
st.set_page_config(
    page_title="الإعلامي عبد الله خالد الشوابكة | المنصة الرسمية",
    page_icon="🎙️",
    layout="wide"
)

st.markdown("""
    <style>
    @import url('https://googleapis.com');

    /* تطبيق الخط العربي الموحد والاتجاه من اليمين لليسار */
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

    /* شعار الهوية البصرية (Monogram Emblem) */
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

    /* ترويسة الهوية البصرية الرئيسية */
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

    /* بطاقات المحتوى بهوية كحلية وذهبية */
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

    /* تنسيق حقول الإدخال */
    input, textarea {
        direction: rtl !important;
        text-align: right !important;
    }

    /* تذييل الهوية البصرية */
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

# ==========================================
# 2. قاعدة بيانات المعلومات والروابط الحقيقية للإعلامي
# ==========================================
MEDIA_INFO = {
    "name": "عبد الله خالد الشوابكة",
    "initials": "AS",
    "title": "إعلامي شاب • عريف حفلات ومؤتمرات • ناشط شبابي أردني",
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

# البحث التلقائي عن الصور المرفوعة في المستودع
current_dir = os.path.dirname(os.path.abspath(__file__))
image_files = sorted([
    f for f in os.listdir(current_dir)
    if f.lower().endswith((".jpg", ".jpeg", ".png"))
])

# ==========================================
# 3. القائمة الجانبية بهوية الإعلامي
# ==========================================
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

# ==========================================
# الواجهة الأولى: الرئيسية والبطاقة التعريفية
# ==========================================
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
            first_img = os.path.join(current_dir, image_files[0])
            st.image(first_img, caption="الإعلامي عبد الله خالد الشوابكة", use_container_width=True)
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

# ==========================================
# الواجهة الثانية: المحطات والفعاليات الإعلامية
# ==========================================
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

# ==========================================
# الواجهة الثالثة: معرض الصور والتغطيات
# ==========================================
elif page == "📸 3. معرض الصور والتغطيات":
    st.title("📸 معرض الصور والتغطيات الإعلامية")
    st.write("لقطات توثيقية من أبرز المؤتمرات والفعاليات التي قدّمها الإعلامي عبد الله خالد الشوابكة:")
    st.divider()

    captions = [
        "ملتقى مستقبل الإعلام والاتصال",
        "قمة حوارات المستقبل - مركز الحسين الثقافي",
