import streamlit as st
from datetime import datetime
import hashlib

# =========================================================
# إعداد الصفحة
# =========================================================

st.set_page_config(
    page_title="منصة وثِّق الرقمية",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# نظام التصميم - CSS مخصص لدعم الاتجاه من اليمين لليسار (RTL)
# =========================================================

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;900&display=swap');

/* تطبيق الاتجاه من اليمين لليسار على التطبيق بالكامل */
html, body, [class*="css"], .stApp, div[data-testid="stAppViewContainer"] {
    font-family: 'Tajawal', sans-serif !important;
    direction: rtl !important;
    text-align: right !important;
}

/* الخلفية العامة */
.stApp {
    background: linear-gradient(160deg, #f4faf6 0%, #eef8f0 45%, #e8f6ec 100%);
    color: #1f2a24;
}

/* إخفاء عناصر Streamlit الافتراضية */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* الشريط الجانبي وتوجيهه */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #ffffff 0%, #f1f9f3 100%);
    border-left: 1px solid rgba(46, 139, 87, 0.15);
    box-shadow: 2px 0 12px rgba(31, 99, 61, 0.05);
    direction: rtl !important;
    text-align: right !important;
}

section[data-testid="stSidebar"] * {
    direction: rtl !important;
    text-align: right !important;
}

/* القوائم المنسدلة */
div[data-baseweb="select"] > div {
    border-radius: 12px !important;
    border: 1px solid rgba(46, 157, 85, 0.3) !important;
    background-color: #ffffff !important;
    direction: rtl !important;
    text-align: right !important;
}

/* العناوين والنصوص */
h1, h2, h3, h4, h5, h6 {
    font-weight: 700 !important;
    color: #1c3d29 !important;
    text-align: right !important;
    direction: rtl !important;
}

.stMarkdown p, .stMarkdown li, .stMarkdown div {
    color: #3c5747;
    text-align: right !important;
    direction: rtl !important;
}

/* تعديل البطاقات المقاسة (Metrics) وتوجيهها */
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #ffffff 0%, #f1faf3 100%);
    border: 1px solid rgba(46, 157, 85, 0.22);
    border-radius: 16px;
    padding: 12px 14px !important;
    box-shadow: 0 4px 16px rgba(31, 99, 61, 0.08);
    white-space: nowrap !important;
    overflow: hidden;
    direction: rtl !important;
    text-align: right !important;
}

div[data-testid="stMetricLabel"] {
    color: #4f7a5f !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    text-align: right !important;
    direction: rtl !important;
}

div[data-testid="stMetricValue"] > div {
    color: #14532b !important;
    font-weight: 800 !important;
    font-size: 18px !important;
    line-height: 1.3 !important;
    overflow: visible !important;
    text-align: right !important;
    direction: rtl !important;
}

/* الأزرار الأساسية */
.stButton > button {
    border-radius: 12px !important;
    border: 1px solid rgba(31, 157, 85, 0.35) !important;
    background: linear-gradient(90deg, #34c471 0%, #1f9d55 100%) !important;
    color: #ffffff !important;
    font-weight: 700 !important;
    padding: 0.5rem 1rem !important;
    transition: all 0.2s ease-in-out !important;
    direction: rtl !important;
}

/* حقول الإدخال */
.stTextInput input, .stNumberInput input, .stTextArea textarea {
    background-color: #ffffff !important;
    border: 1px solid rgba(46, 157, 85, 0.3) !important;
    border-radius: 10px !important;
    color: #1c3d29 !important;
    direction: rtl !important;
    text-align: right !important;
}

/* الهيدر العلوي */
.brand-header {
    background: #ffffff;
    border: 1px solid rgba(46, 157, 85, 0.2);
    border-radius: 18px;
    padding: 20px 28px;
    margin-bottom: 20px;
    box-shadow: 0 4px 18px rgba(31, 99, 61, 0.05);
    display: flex;
    align-items: center;
    gap: 20px;
    direction: rtl !important;
}

.brand-title {
    font-size: 34px;
    font-weight: 900;
    background: linear-gradient(90deg, #1f9d55, #14532b);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    text-align: right !important;
}

.brand-tagline {
    color: #4f7a5f;
    font-size: 15px;
    font-weight: 500;
    margin-top: 4px;
    margin-bottom: 0;
    text-align: right !important;
}

.product-detail-box {
    background: #ffffff;
    border: 1px solid rgba(46, 157, 85, 0.3);
    border-radius: 14px;
    padding: 18px 22px;
    margin-top: 15px;
    margin-bottom: 20px;
    box-shadow: 0 2px 10px rgba(31, 99, 61, 0.04);
    direction: rtl !important;
    text-align: right !important;
}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# =========================================================
# تهيئة بيانات الجلسة والمزادات والورثة
# =========================================================

if "auctions" not in st.session_state:
    st.session_state.auctions = {
        "سيارة تويوتا كامري 2022": {
            "seller": "شركة النخبة للمركبات",
            "contact": "0501122334",
            "start_price": 45000,
            "current_price": 45000,
            "category": "مركبات",
            "status": "نشط",
            "details": "الموديل: 2022 | العداد: 45,000 كم | الحالة: خالية من الحوادث ومفحوصة بالكامل | الموقع: الرياض",
            "bids": []
        },
        "عقار سكني - حي الصحافة بالرياض": {
            "seller": "مكتب الأفق العقاري",
            "contact": "0559988776",
            "start_price": 1200000,
            "current_price": 1200000,
            "category": "عقارات",
            "status": "نشط",
            "details": "المساحة: 450 م² | الشارع: 20 م شرقي | العمر: جديد | صك إلكتروني حديث مكتمل كافة تراخيص البناء",
            "bids": []
        },
        "ساعة رولكس فاخرة (اصدار خاص)": {
            "seller": "معرض الساعات النادرة",
            "contact": "0543322110",
            "start_price": 60000,
            "current_price": 60000,
            "category": "مقتنيات فاخرة",
            "status": "قادم",
            "details": "الماركة: Rolex Submariner | الحالة: ممتازة مع الملحقات والأوراق الأصلية | الضمان: ساري",
            "bids": []
        }
    }

if "beneficiaries" not in st.session_state:
    st.session_state.beneficiaries = [
        {"name": "الوارث / المستحق 1", "ratio": 50.0},
        {"name": "الوارث / المستحق 2", "ratio": 30.0},
        {"name": "الوارث / المستحق 3", "ratio": 20.0}
    ]

if "messages" not in st.session_state:
    st.session_state.messages = []

# =========================================================
# الشريط العلوي
# =========================================================

col_search, col_contact_btn, col_help_btn = st.columns([4, 1, 1])

with col_search:
    st.text_input("البحث في المنصة...", placeholder="ابحث عن عقار، سيارة، أو رقم مزاد", label_visibility="collapsed")

with col_contact_btn:
    if st.button("التواصل معنا", use_container_width=True):
        st.session_state.active_page = "تواصل معنا والدعم"

with col_help_btn:
    if st.button("مركز الدعم", use_container_width=True):
        st.session_state.active_page = "تواصل معنا والدعم"

# =========================================================
# الشعار والمسمى التجاري (وثِّق)
# =========================================================

st.markdown(
    """
    <div class="brand-header">
        <svg width="56" height="56" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect width="100" height="100" rx="24" fill="url(#brand_grad)"/>
            <path d="M30 40L50 24L70 40V72C70 74.7614 67.7614 77 65 77H35C32.2386 77 30 74.7614 30 72V40Z" stroke="white" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M41 53L48 60L60 46" stroke="#84efa3" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
            <defs>
                <linearGradient id="brand_grad" x1="0" y1="0" x2="100" y2="100" gradientUnits="userSpaceOnUse">
                    <stop stop-color="#1f9d55"/>
                    <stop stop-offset="1" stop-color="#104322"/>
                </linearGradient>
            </defs>
        </svg>
        <div>
            <h1 class="brand-title">وثِّق</h1>
            <p class="brand-tagline">منصة ذكية لأتمتة المزادات والعقود والتسجيل ونقل الملكية</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# =========================================================
# القائمة الجانبية
# =========================================================

st.sidebar.markdown("### أقسام المنصة")

page = st.sidebar.selectbox(
    "اختر الخدمة أو المحرك",
    [
        "تصفح المزادات والمزايدة",
        "التواصل مع صاحب السلعة",
        "تصفية التركة وحساب الورثة",
        "مستشار التحقق التلقائي",
        "التكامل والربط الحكومي",
        "تشفير وسلامة المعاملة",
        "تواصل معنا والدعم"
    ]
)

st.sidebar.divider()
st.sidebar.info("منظومة وثِّق التفاعلية الذكية")

# =========================================================
# 1. تصفح المزادات والمزايدة
# =========================================================

if page == "تصفح المزادات والمزايدة":

    st.subheader("قائمة المزادات المتاحة")
    st.caption("اختر المزاد وشارك في التنافس المباشر")

    selected_auction_name = st.selectbox(
        "اختر المزاد لعرض التفاصيل والمزايدة:",
        list(st.session_state.auctions.keys())
    )

    auction = st.session_state.auctions[selected_auction_name]

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("السلعة", selected_auction_name)
    with col2:
        st.metric("السعر الحالي", f"{auction['current_price']:,} ريال")
    with col3:
        st.metric("المالك / البائع", auction['seller'])
    with col4:
        st.metric("الحالة", auction['status'])

    st.markdown(
        f"""
        <div class="product-detail-box">
            <h4 style="margin-top:0; color:#14532b;">تفاصيل ورقم تواصل البائع / المالك</h4>
            <p style="margin-bottom:6px;"><strong>المواصفات الفنية والوصف:</strong> {auction['details']}</p>
            <p style="margin-bottom:6px;"><strong>اسم المالك المسجل:</strong> {auction['seller']}</p>
            <p style="margin-bottom:6px;"><strong>رقم التواصل المباشر:</strong> <span>{auction['contact']}</span></p>
            <p style="margin-bottom:0;"><strong>السعر الابتدائي للمزاد:</strong> {auction['start_price']:,} ريال</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col_bid, col_history = st.columns([1, 1])

    with col_bid:
        st.markdown("#### تقديم مزايدة جديدة")
        bid_amount = st.number_input(
            "قيمة المزايدة (ريال)",
            min_value=int(auction['current_price'] + 500),
            value=int(auction['current_price'] + 1000),
            step=500
        )
        bidder_name = st.text_input("اسم المزايد (المستثمر)", value="مزايد جديد")

        if st.button("إرسال المزايدة الآن", type="primary", use_container_width=True):
            auction['current_price'] = int(bid_amount)
            auction['bids'].append({
                "bidder": bidder_name,
                "amount": int(bid_amount),
                "time": datetime.now().strftime("%H:%M:%S")
            })
            st.success("تم تسجيل مزايدتك بنجاح وتحديث السعر اللحظي.")
            st.rerun()

    with col_history:
        st.markdown("#### سجل المزايدات الحية")
        if auction['bids']:
            for idx, b in enumerate(reversed(auction['bids']), start=1):
                st.write(f"**#{idx}** {b['bidder']} — **{b['amount']:,} ريال** ({b['time']})")
        else:
            st.info("لا توجد مزايدات سابقة حتى الآن.")

# =========================================================
# 2. التواصل مع صاحب السلعة
# =========================================================

elif page == "التواصل مع صاحب السلعة":

    st.subheader("التواصل المباشر مع البائع")
    st.caption("استفسر عن تفاصيل المعاينة والأوراق الرسمية للسلعة")

    selected_auction_name = st.selectbox(
        "اختر السلعة لتحديد صاحبها:",
        list(st.session_state.auctions.keys())
    )

    auction = st.session_state.auctions[selected_auction_name]

    st.info(f"صاحب السلعة: **{auction['seller']}** | رقم التواصل المعتمد: **{auction['contact']}**")

    st.divider()

    st.markdown("#### إرسال استفسار أو طلب معاينة")
    sender = st.text_input("اسمك الكامل", value="عبدالله محمد")
    msg_text = st.text_area("رسالتك للبائع", placeholder="مرحباً، أرغب في الاستفسار عن حالة الفحص والمعاينة...")

    if st.button("إرسال الرسالة للبائع", type="primary"):
        st.session_state.messages.append({
            "item": selected_auction_name,
            "seller": auction['seller'],
            "sender": sender,
            "text": msg_text,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M")
        })
        st.success("تم إرسال رسالتك بنجاح إلى البائع، سيتم إشعارك فور الرد.")

    st.divider()

    st.markdown("#### الرسائل والاستفسارات المرسلة")
    if st.session_state.messages:
        for m in reversed(st.session_state.messages):
            st.write(f"**السلعة:** {m['item']} | **إلى:** {m['seller']} | **المرسل:** {m['sender']} ({m['time']})")
            st.caption(f"الرسالة: {m['text']}")
            st.divider()
    else:
        st.info("لا توجد رسائل صادرة حالياً.")

# =========================================================
# 3. تصفية التركة وحساب الورثة
# =========================================================

elif page == "تصفية التركة وحساب الورثة":

    st.subheader("تصفية التركة وحساب التوزيع المالي للورثة")
    st.caption("يمكنك إضافة الورثة وتحديد نسب المستحقين بحرية كاملة")

    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        v_total = st.number_input("قيمة التصفية الإجمالية (ريال)", value=1000000.0, step=10000.0)
        r_admin = st.number_input("نسبة الرسوم الإدارية (%)", value=1.0, step=0.1) / 100
    with col2:
        r_platform = st.number_input("نسبة رسوم المنصة (%)", value=1.5, step=0.1) / 100
        c_fixed = st.number_input("المصاريف الثابتة (ريال)", value=5000.0, step=500.0)

    st.divider()

    st.markdown("#### قائمة الورثة والمستحقين (التحكم بالأسماء والنسب)")

    updated_beneficiaries = []
    total_ratio = 0.0

    for idx, b in enumerate(st.session_state.beneficiaries):
        c_name, c_ratio = st.columns([2, 1])
        with c_name:
            new_name = st.text_input(f"اسم المستحق / الوارث {idx + 1}", value=b["name"], key=f"name_{idx}")
        with c_ratio:
            new_ratio = st.number_input(f"النسبة المستحقة (%)", value=float(b["ratio"]), step=1.0, key=f"ratio_{idx}")

        updated_beneficiaries.append({"name": new_name, "ratio": new_ratio})
        total_ratio += new_ratio

    st.session_state.beneficiaries = updated_beneficiaries

    st.write("")
    if st.button("إضافة مستحق / وارث جديد", type="secondary"):
        st.session_state.beneficiaries.append({
            "name": f"الوارث / المستحق {len(st.session_state.beneficiaries) + 1}",
            "ratio": 0.0
        })
        st.rerun()

    st.divider()

    fees = v_total * (r_admin + r_platform)
    v_net = v_total - fees - c_fixed

    col_res1, col_res2, col_res3 = st.columns(3)
    with col_res1:
        st.metric("إجمالي الرسوم والمصاريف", f"{fees + c_fixed:,.2f} ريال")
    with col_res2:
        st.metric("صافي التصفية المتاح للتوزيع", f"{v_net:,.2f} ريال")
    with col_res3:
        st.metric("مجموع النسب المدخلة", f"{total_ratio:.2f}%")

    st.divider()

    if abs(total_ratio - 100.0) > 0.01:
        st.warning(f"تنبيه: مجموع نسب الورثة الحالية هو ({total_ratio:.2f}%). يرجى ضبط النسب لتساوي 100% بالضبط.")
    else:
        st.success("مجموع النسب 100% - التوزيع المالي محدد ومكتمل.")

    st.markdown("#### الحصص المالية الموزعة آلياً:")

    distributed_sum = 0
    for b in st.session_state.beneficiaries:
        amount = v_net * (b["ratio"] / 100.0)
        distributed_sum += amount
        st.write(f"• **{b['name']}** (نسبة {b['ratio']:.2f}%): **{amount:,.2f} ريال**")

    st.divider()

    total_check = fees + c_fixed + distributed_sum
    if abs(total_check - v_total) < 0.01:
        st.success("تم المطابقة بنجاح: تم توزيع كامل المبلغ وتأكيد القيود المالية.")

# =========================================================
# 4. مستشار التحقق التلقائي
# =========================================================

elif page == "مستشار التحقق التلقائي":

    st.subheader("التحقق التلقائي واشتراطات التنفيذ")
    st.caption("التطبيق الفعلي لشروط السداد، الإفراغ، والاعتماد العدلي")

    st.divider()

    st.markdown("#### تحديد حالة الشروط الميدانية المعالجة:")

    c_pay = st.checkbox("تأكيد السداد الكامل في حساب الحجز (Escrow)", value=True)
    c_deed = st.checkbox("إتمام نقل وإفراغ الملكية إلكترونياً", value=True)
    c_court = st.checkbox("صدور موافقة وإذن الصرف من قاضي التنفيذ", value=True)

    st.divider()

    if c_pay and c_deed and c_court:
        st.success("الحالة: تم التحقق من جميع الشروط — جاري إطلاق وتحويل الأموال فوراً إلى المستحقين.")
    else:
        st.error("الحالة: المعاملة مجمدة حالياً — يتعذر الصرف لوجود نقص في أحد الشروط أعلاه.")

# =========================================================
# 5. التكامل والربط الحكومي
# =========================================================

elif page == "التكامل والربط الحكومي":

    st.subheader("خدمات الربط والتكامل الحكومي (G2B)")
    st.caption("اختبار الربط الآلي واستجابات الخدمات الرسمية")

    col_g1, col_g2, col_g3 = st.columns(3)

    with col_g1:
        iam_ok = st.checkbox("النفاذ الوطني (التحقق من الهوية)", value=True)
    with col_g2:
        sadad_ok = st.checkbox("نظام سداد (تأكيد الدفع)", value=True)
    with col_g3:
        justice_ok = st.checkbox("منصة إنفاذ / البورصة العقارية / علم", value=True)

    st.divider()

    if iam_ok and sadad_ok and justice_ok:
        st.success("جميع الخدمات متصلة بنجاح — حالة الربط: مكتمل وموثق 100%.")
    else:
        st.warning("تعثر الاتصال بأحد الخدمات — تم تفعيل خوارزمية إعادة الاتصال التلقائي (Retry).")

# =========================================================
# 6. تشفير وسلامة المعاملة
# =========================================================

elif page == "تشفير وسلامة المعاملة":

    st.subheader("التشفير التلقائي وسلامة البيانات")
    st.caption("تطبيق خوارزميات التشفير لمنع التلاعب بالسجلات")

    st.divider()

    user_id = st.text_input("رقم الهوية الوطنية للمشتري", value="1010223344")
    item_code = st.text_input("رمز السلعة أو العقار", value="REAL-9921")
    amount = st.number_input("مبلغ الترسية النهائي (ريال)", value=500000)

    raw_data = f"{user_id}|{item_code}|{amount}"
    hash_result = hashlib.sha256(raw_data.encode()).hexdigest()

    st.divider()

    st.markdown("#### البصمة الرقمية للعملية (SHA-256 Hash):")
    st.code(hash_result, language="text")
    st.success("تم توليد بصمة رقمية مشفرة ومحفوظة لمنع التغيير أو التلاعب مستقبلاً.")

# =========================================================
# 7. تواصل معنا والدعم
# =========================================================

elif page == "تواصل معنا والدعم":

    st.subheader("مركز الدعم والمساعدة")
    st.caption("نحن هنا لخدمتك وتلقي استفساراتك على مدار الساعة")

    st.divider()

    col_info, col_form = st.columns([1, 1])

    with col_info:
        st.markdown("#### معلومات التواصل الرسمية")
        st.write("• **البريد الإلكتروني:** support@wathiq.sa")
        st.write("• **الرقم المجاني:** 8001234567")
        st.write("• **أوقات العمل:** 24/7 (دعم إلكتروني متواصل)")

    with col_form:
        st.markdown("#### إرسال تذكرة دعم فني")
        u_name = st.text_input("الاسم الكريم")
        u_email = st.text_input("البريد الإلكتروني")
        u_msg = st.text_area("تفاصيل الطلب أو المشكلة")

        if st.button("إرسال التذكرة", type="primary"):
            st.success("تم استلام تذكرتك بنجاح، وسيتم التواصل معك خلال بضع دقائق.")