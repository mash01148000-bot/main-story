import streamlit as st

st.set_page_config(
    page_title="Google Play",
    page_icon="https://gstatic.com",
    layout="wide",
)

# حقن CSS لمحاكاة تصميم Google Play الأصلي بدقة
st.markdown(
    """
<style>
    /* إجبار الثيم الفاتح مثل جوجل بلاي */
    .stApp {
        background-color: #ffffff;
        color: #202124;
        font-family: 'Roboto', sans-serif;
    }
    
    /* الهيدر العلوي */
    .gp-header {
        display: flex;
        align-items: center;
        padding: 10px 0px;
        border-bottom: 1px solid #dadce0;
        margin-bottom: 20px;
    }
    .gp-logo-text {
        font-size: 22px;
        font-weight: 500;
        color: #5f6368;
        margin-left: 10px;
    }

    /* كارت التطبيق في الصفحة الرئيسية */
    .gp-card {
        padding: 12px;
        border-radius: 12px;
        transition: background-color 0.2s;
        cursor: pointer;
    }
    .gp-card:hover {
        background-color: #f1f3f4;
    }
    .gp-icon {
        width: 80px;
        height: 80px;
        border-radius: 18px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.15);
        object-fit: cover;
    }
    .gp-title {
        font-size: 15px;
        font-weight: 500;
        color: #202124;
        margin-top: 8px;
        margin-bottom: 2px;
    }
    .gp-sub {
        font-size: 13px;
        color: #5f6368;
    }

    /* شريط الإحصائيات في صفحة التطبيق */
    .stats-row {
        display: flex;
        align-items: center;
        margin: 20px 0;
        gap: 25px;
    }
    .stat-box {
        text-align: center;
        padding-right: 25px;
        border-right: 1px solid #dadce0;
    }
    .stat-box:last-child {
        border-right: none;
    }
    .stat-val {
        font-size: 16px;
        font-weight: 600;
        color: #202124;
    }
    .stat-lbl {
        font-size: 12px;
        color: #5f6368;
    }

    /* زرار التثبيت الأخضر الأصلي */
    .gp-install-btn {
        background-color: #01875f;
        color: #ffffff !important;
        padding: 10px 45px;
        border-radius: 8px;
        font-size: 15px;
        font-weight: 500;
        text-decoration: none;
        display: inline-block;
        margin-top: 10px;
        box-shadow: 0 1px 2px rgba(0,0,0,0.2);
    }
    .gp-install-btn:hover {
        background-color: #00704e;
    }

    /* لقطات الشاشة */
    .screenshot-img {
        border-radius: 12px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.15);
        width: 100%;
        height: 180px;
        object-fit: cover;
    }
</style>
""",
    unsafe_allow_html=True,
)

# قاعدة بيانات التطبيقات بأيقونات ولقطات شاشة حقيقية
APPS = [
    {
        "id": "age_calc",
        "name": "حاسبة العمر الذكية - Age Calculator",
        "dev": "Oash0 Dev Studio",
        "tag": "تطبيقات • أدوات",
        "rating": "5.0 ★",
        "reviews": "1.2K مراجعة",
        "downloads": "+10K",
        "pegi": "3+",
        "icon": "https://flaticon.com",
        "screenshots": [
            "https://unsplash.com",
            "https://unsplash.com",
            "https://unsplash.com",
        ],
        "desc": (
            "احسب عمرك بدقة متناهية بالسنوات والشهور والأسابيع والأيام وحتى"
            " الثواني! مع ميزة العد التنازلي لعيد ميلادك القادم وتحديد جيلك."
        ),
        "url": "https://streamlit.io",
    },
    {
        "id": "pubg",
        "name": "PUBG MOBILE",
        "dev": "Level Infinite",
        "tag": "ألعاب • أكشن • تصويب",
        "rating": "4.4 ★",
        "reviews": "45M مراجعة",
        "downloads": "+500M",
        "pegi": "16+",
        "icon": "https://flaticon.com",
        "screenshots": [
            "https://unsplash.com",
            "https://unsplash.com",
            "https://unsplash.com",
        ],
        "desc": (
            "أقوى لعبة باتل رويال على الموبايل. 100 لاعب يهبطون بالمظلات على"
            " جزيرة نائية في معركة للبقاء على قيد الحياة."
        ),
        "url": "https://pubgmobile.com",
    },
    {
        "id": "whatsapp",
        "name": "WhatsApp Messenger",
        "dev": "WhatsApp LLC",
        "tag": "تطبيقات • تواصل اجتماعي",
        "rating": "4.3 ★",
        "reviews": "190M مراجعة",
        "downloads": "+5B",
        "pegi": "3+",
        "icon": "https://flaticon.com",
        "screenshots": [
            "https://unsplash.com",
            "https://unsplash.com",
            "https://unsplash.com",
        ],
        "desc": (
            "تطبيق مراسلة ومكالمات فيديو مجاني وبسيط وموثوق به يستخدمه أكثر من"
            " ملياري شخص في أكثر من 180 دولة."
        ),
        "url": "https://whatsapp.com",
    },
    {
        "id": "minecraft",
        "name": "Minecraft",
        "dev": "Mojang",
        "tag": "ألعاب • مغامرات",
        "rating": "4.6 ★",
        "reviews": "5.2M مراجعة",
        "downloads": "+50M",
        "pegi": "7+",
        "icon": "https://flaticon.com",
        "screenshots": [
            "https://unsplash.com",
            "https://unsplash.com",
            "https://unsplash.com",
        ],
        "desc": (
            "استكشف عوالم عشوائية لا نهائية وابنِ أشياء مذهلة من أبسط المنازل"
            " إلى أضخم القلاع."
        ),
        "url": "https://minecraft.net",
    },
]

if "active_app" not in st.session_state:
  st.session_state.active_app = None

# --- شريط Google Play العلوي ---
col_h1, col_h2 = st.columns([2, 3])
with col_h1:
  st.markdown(
      """
    <div style="display: flex; align-items: center; gap: 10px;">
        <img src="https://gstatic.com" width="35">
        <span style="font-size: 24px; font-weight: 500; color: #5f6368;">Google Play</span>
    </div>
    """,
      unsafe_allow_html=True,
  )
with col_h2:
  q = st.text_input(
      "بحث",
      placeholder="البحث في التطبيقات والألعاب...",
      label_visibility="collapsed",
  )

st.markdown(
    "<hr style='margin-top: 5px; margin-bottom: 20px; border-color: #dadce0;'>",
    unsafe_allow_html=True,
)

# --- 1. صفحة تفاصيل التطبيق (مطابقة لتصميم Google Play) ---
if st.session_state.active_app is not None:
  app = st.session_state.active_app
  if st.button("← الرجوع إلى المتجر"):
    st.session_state.active_app = None
    st.rerun()

  st.write("")
  c_icon, c_info = st.columns([1, 5])
  with c_icon:
    st.markdown(
        f"<img src='{app['icon']}' style='width: 130px; height: 130px;"
        " border-radius: 24px; box-shadow: 0 2px 8px rgba(0,0,0,0.15);'>",
        unsafe_allow_html=True,
    )
  with c_info:
    st.markdown(
        "<h1 style='margin: 0; font-size: 32px; color:"
        f" #202124;'>{app['name']}</h1>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<p style='color: #01875f; font-weight: 500; font-size: 16px; margin:"
        f" 4px 0;'>{app['dev']}</p>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<p style='color: #5f6368; font-size: 12px; margin: 0;'>يحتوي على"
        " إعلانات • عمليات شراء داخل التطبيق</p>",
        unsafe_allow_html=True,
    )

    # شريط الإحصائيات الأفقي الأصلي
    st.markdown(
        f"""
        <div class="stats-row">
            <div class="stat-box">
                <div class="stat-val">{app['rating']}</div>
                <div class="stat-lbl">{app['reviews']}</div>
            </div>
            <div class="stat-box">
                <div class="stat-val">{app['downloads']}</div>
                <div class="stat-lbl">عمليات التنزيل</div>
            </div>
            <div class="stat-box">
                <div class="stat-val">[{app['pegi']}]</div>
                <div class="stat-lbl">مناسب لمن يبلغ {app['pegi']} أعوام</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"<a href='{app['url']}' target='_blank'"
        " class='gp-install-btn'>تثبيت</a>",
        unsafe_allow_html=True,
    )

  st.write("")
  st.subheader("لقطات الشاشة")
  sc_cols = st.columns(3)
  for i, img_url in enumerate(app["screenshots"]):
    with sc_cols[i]:
      st.markdown(
          f"<img src='{img_url}' class='screenshot-img'>",
          unsafe_allow_html=True,
      )

  st.write("")
  st.subheader("لمحة عن هذه اللعبة / التطبيق")
  st.write(app["desc"])

# --- 2. الصفحة الرئيسية للمتجر ---
else:
  tab1, tab2, tab3 = st.tabs(["الألعاب", "التطبيقات", "مشاريعي"])

  filtered = [a for a in APPS if q.lower() in a["name"].lower()]

  def show_grid(items):
    cols = st.columns(4)
    for idx, item in enumerate(items):
      with cols[idx % 4]:
        st.markdown(
            f"""
                <div class="gp-card">
                    <img src="{item['icon']}" class="gp-icon">
                    <div class="gp-title">{item['name']}</div>
                    <div class="gp-sub">{item['dev']}</div>
                    <div class="gp-sub">{item['rating']}</div>
                </div>
                """,
            unsafe_allow_html=True,
        )
        if st.button("فتح الصفحة", key=f"open_{item['id']}"):
          st.session_state.active_app = item
          st.rerun()

  with tab1:
    st.subheader("مقترحة لك")
    show_grid([a for a in filtered if "ألعاب" in a["tag"]])
  with tab2:
    st.subheader("الأكثر رواجاً")
    show_grid([a for a in filtered if "تطبيقات" in a["tag"]])
  with tab3:



