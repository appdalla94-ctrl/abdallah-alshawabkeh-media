import os
import urllib.parse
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
    "phone": "962785358055",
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
        "facebook_official": "/".join(["https://facebook.com", "abdullah.alshobaki"]),
        "facebook_public": "/".join(["https://facebook.com", "abdallah.alshawabkehh"]),
        "instagram": "/".join(["https://instagram.com", "abdallah__alshawabkeh"])
    }
}
if "uploaded_gallery" not in st.session_state:
    st.session_state.uploaded_gallery = []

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

    st.subheader("📤 إدارة الصور المرفوعة (رفع وحذف)")
    col_up1, col_up2 = st.columns([2, 1])
    with col_up1:
        new_photos = st.file_uploader(
            "اختر صورة أو أكثر لإضافتها إلى المعرض (JPG / PNG):",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=True,
            key="photo_uploader"
        )
    with col_up2:
        photo_caption = st.text_input("وصف الصورة (اختياري):", placeholder="مثال: تغطية مؤتمر الشباب")
        if st.button("➕ تثبيت الصور في المعرض"):
            if new_photos:
                for p in new_photos:
                    cap_text = photo_caption.strip() if photo_caption.strip() else p.name
                    st.session_state.uploaded_gallery.append({
                        "name": p.name,
                        "data": p.getvalue(),
                        "caption": cap_text
                    })
                st.success("✅ تمت إضافة الصور إلى المعرض بنجاح!")
            else:
                st.warning("⚠️ اختر صورة أولاً قبل الضغط على زر التثبيت.")

    if len(st.session_state.uploaded_gallery) > 0:
        st.markdown("#### 🖼️ الصور المضافة حديثاً (يمكنك حذف أي صورة):")
        up_cols = st.columns(2)
        for idx, item in enumerate(st.session_state.uploaded_gallery):
            with up_cols[idx % 2]:
                st.image(item["data"], caption=item["caption"], use_container_width=True)
                if st.button(f"🗑️ حذف هذه الصورة (#{idx + 1})", key=f"del_photo_{idx}"):
                    st.session_state.uploaded_gallery.pop(idx)
                    st.rerun()
        st.divider()

    st.subheader("🏛️ أرشيف التغطيات الإعلامية المثبتة")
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
        st.info("ℹ️ لا توجد صور مثبتة في المستودع حالياً.")

elif page == "📱 4. التواصل والحسابات الرسمية":
    st.title("📱 الحسابات الرسمية والتواصل المباشر")
    st.write("تابع أحدث التغطيات والأخبار عبر الصفحات الرسمية للإعلامي عبد الله خالد الشوابكة:")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.link_button("🔵 صفحة فيسبوك الرسمية", MEDIA_INFO["socials"]["facebook_official"], use_container_width=True)
    with c2:
        st.link_button("🌐 صفحة المتابعين العامة", MEDIA_INFO["socials"]["facebook_public"], use_container_width=True)
    with c3:
        st.link_button("🟣 حساب إنستغرام الرسمي", MEDIA_INFO["socials"]["instagram"], use_container_width=True)

    st.divider()
    st.subheader("✉️ إرسال دعوة إعلامية أو رسالة مباشرة عبر واتساب")
    sender_name = st.text_input("الاسم الكامل / الجهة المنظمة:")
    event_topic = st.text_area("تفاصيل الدعوة أو الرسالة:")
    
    if st.button("📲 تجهيز الرسالة للإرسال عبر واتساب"):
        if not sender_name.strip() or not event_topic.strip():
            st.error("❌ الرجاء تعبئة الاسم وتفاصيل الرسالة أولاً.")
        else:
            msg = f"مرحباً أستاذ عبد الله، معك {sender_name}.\nتفاصيل الدعوة/الرسالة:\n{event_topic}"
            encoded_msg = urllib.parse.quote(msg)
            whatsapp_url = "/".join(["https://whatsapp.com", f"send?phone={MEDIA_INFO['phone']}&text={encoded_msg}"])
            st.success("✅ الرسالة جاهزة! اضغط على الزر الأخضر بالأسفل لإرسالها مباشرة:")
            st.link_button("🟢 إرسال الآن عبر واتساب", whatsapp_url, use_container_width=True)

st.markdown("""
<div class="brand-footer">
    المنصة الإعلامية الرسمية للإعلامي عبد الله خالد الشوابكة (AS) | عمّان - الأردن 🇯🇴
</div>
""", unsafe_allow_html=True)

