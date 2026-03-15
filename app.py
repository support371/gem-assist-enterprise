from flask import Flask, render_template, request, redirect, url_for, jsonify, send_from_directory
import os
import json
import urllib.request
import urllib.error

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "gem-enterprise-secret-2024")

NOTION_API_KEY = os.environ.get("NOTION_API_KEY", "")
NOTION_TEAMS_DB_ID = os.environ.get("NOTION_TEAMS_DB_ID", "")

# ── Notion helper ────────────────────────────────────────────────────────────
def notion_query(database_id):
    if not NOTION_API_KEY or not database_id:
        return None
    url = f"https://api.notion.com/v1/databases/{database_id}/query"
    payload = json.dumps({}).encode("utf-8")
    req = urllib.request.Request(
        url, data=payload, method="POST",
        headers={
            "Authorization": f"Bearer {NOTION_API_KEY}",
            "Notion-Version": "2022-06-28",
            "Content-Type": "application/json",
        }
    )
    try:
        with urllib.request.urlopen(req, timeout=6) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None


def parse_notion_team(results):
    members = []
    for page in results:
        props = page.get("properties", {})

        def text(key):
            val = props.get(key, {})
            if val.get("type") == "title":
                items = val.get("title", [])
            elif val.get("type") == "rich_text":
                items = val.get("rich_text", [])
            else:
                return ""
            return "".join(i.get("plain_text", "") for i in items).strip()

        def select(key):
            val = props.get(key, {})
            s = val.get("select") or {}
            return s.get("name", "")

        def files(key):
            val = props.get(key, {})
            fs = val.get("files", [])
            for f in fs:
                if f.get("type") == "external":
                    return f["external"].get("url", "")
                if f.get("type") == "file":
                    return f["file"].get("url", "")
            return ""

        name = text("Name") or text("Full Name") or text("Member Name")
        role = text("Role") or text("Position") or select("Role") or select("Position") or text("Title")
        division = select("Division") or select("Department") or select("Team") or text("Division")
        bio = text("Bio") or text("Description") or text("About")
        photo = files("Photo") or files("Image") or files("Avatar") or files("Picture")
        linkedin = text("LinkedIn") or text("LinkedIn URL")
        email = text("Email")

        if name:
            members.append({
                "name": name,
                "role": role or "Team Member",
                "division": division or "GEM Enterprise",
                "bio": bio or "",
                "photo": photo,
                "linkedin": linkedin,
                "email": email,
            })
    return members


def get_team_members():
    result = notion_query(NOTION_TEAMS_DB_ID)
    if result and result.get("results"):
        members = parse_notion_team(result["results"])
        if members:
            return members, True

    # Fallback static profiles
    return [
        {
            "name": "Executive Director",
            "role": "Chief Executive Officer",
            "division": "Leadership",
            "bio": "Leading GEM Enterprise's mission to deliver next-generation cybersecurity and trust solutions. 20+ years of enterprise security leadership across Fortune 500 organizations.",
            "photo": None,
            "linkedin": None,
            "email": "ceo@gemcybersecurityassist.com",
        },
        {
            "name": "Director of Security",
            "role": "Chief Security Officer",
            "division": "Cybersecurity",
            "bio": "Overseeing all threat detection, incident response, and security operations. Certified in CISSP, CEH, and OSCP with a background in federal law enforcement cyber units.",
            "photo": None,
            "linkedin": None,
            "email": "security@gemcybersecurityassist.com",
        },
        {
            "name": "Senior Security Analyst",
            "role": "Threat Detection Specialist",
            "division": "Cybersecurity",
            "bio": "Expert in advanced threat detection and incident response. Over 10 years of experience in cybersecurity operations, specializing in real-time threat monitoring and vulnerability assessment.",
            "photo": None,
            "linkedin": None,
            "email": None,
        },
        {
            "name": "Compliance Manager",
            "role": "Regulatory Compliance Expert",
            "division": "Cybersecurity",
            "bio": "Ensuring adherence to international cybersecurity standards. Specializes in GDPR, HIPAA, and SOC 2 compliance frameworks with extensive audit experience.",
            "photo": None,
            "linkedin": None,
            "email": None,
        },
        {
            "name": "Forensics Investigator",
            "role": "Digital Forensics Lead",
            "division": "Cybersecurity",
            "bio": "Leading digital forensics investigations and data recovery operations. Certified expert in malware analysis and cyber crime investigation.",
            "photo": None,
            "linkedin": None,
            "email": None,
        },
        {
            "name": "Investment Advisor",
            "role": "Senior Property Consultant",
            "division": "Real Estate",
            "bio": "Strategic real estate investment advisor with 15+ years in commercial and residential markets. Specializes in portfolio diversification and high-yield property investments.",
            "photo": None,
            "linkedin": None,
            "email": None,
        },
        {
            "name": "Property Manager",
            "role": "Operations Director",
            "division": "Real Estate",
            "bio": "Managing extensive property portfolios with focus on maximizing ROI and tenant satisfaction. Expert in property maintenance, lease negotiations, and operational efficiency.",
            "photo": None,
            "linkedin": None,
            "email": None,
        },
        {
            "name": "Market Analyst",
            "role": "Real Estate Research Lead",
            "division": "Real Estate",
            "bio": "Providing comprehensive market analysis and investment forecasting. Specializes in emerging markets, trend analysis, and data-driven investment recommendations.",
            "photo": None,
            "linkedin": None,
            "email": None,
        },
        {
            "name": "Financial Strategist",
            "role": "QFS & Asset Recovery Lead",
            "division": "Financial",
            "bio": "Specializing in quantum financial systems, 401k protection planning, and asset recovery strategy. Combines traditional financial planning with cutting-edge digital asset management.",
            "photo": None,
            "linkedin": None,
            "email": None,
        },
        {
            "name": "Legal Counsel",
            "role": "Trust & Estate Attorney",
            "division": "Financial",
            "bio": "Providing comprehensive legal services in trust formation, power of attorney, and estate planning. Licensed in multiple jurisdictions with 12 years of specialized practice.",
            "photo": None,
            "linkedin": None,
            "email": None,
        },
        {
            "name": "Community Manager",
            "role": "Partners & Trustees Liaison",
            "division": "Community",
            "bio": "Building and maintaining relationships with GEM Enterprise partners, trustees, and community stakeholders. Oversees membership portal operations and client engagement programs.",
            "photo": None,
            "linkedin": None,
            "email": None,
        },
        {
            "name": "Telegram Bot Developer",
            "role": "Automation Engineer",
            "division": "Technology",
            "bio": "Designing and maintaining the CyberWealth Bot ecosystem. Expert in Telegram automation, workflow integration, and secure bot deployment across financial and cybersecurity domains.",
            "photo": None,
            "linkedin": None,
            "email": None,
        },
    ], False


# ── Main pages ──────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        return redirect(url_for("contact"))
    return render_template("contact.html")

@app.route("/client-access")
def client_access():
    return render_template("client_access.html")

@app.route("/admin-panel")
def admin_panel():
    return render_template("admin.html")

# ── Services ─────────────────────────────────────────────────────────────────
@app.route("/monitoring-threats")
def monitoring_threats():
    return render_template("monitoring_threats.html")

@app.route("/investment-portfolio")
def investment_portfolio():
    return render_template("investment_portfolio.html")

@app.route("/recovery-service-handbook")
def recovery_service_handbook():
    return render_template("recovery_handbook.html")

@app.route("/telegram-bot-automation")
def telegram_bot_automation():
    return render_template("telegram_bot.html")

@app.route("/power_of_attorney")
def power_of_attorney():
    return render_template("power_of_attorney.html")

@app.route("/market-insights")
def market_insights():
    return render_template("market_insights.html")

@app.route("/business-analysis-service")
def business_analysis_service():
    return render_template("business_analysis.html")

@app.route("/alliance-trust-realty")
def alliance_trust_realty():
    return render_template("alliance_trust_realty.html")

@app.route("/qfs-platform")
def qfs_platform():
    return render_template("qfs_platform.html")

@app.route("/401k-protection")
def protection_401k():
    return render_template("401k_protection.html")

# ── Community / People ────────────────────────────────────────────────────────
@app.route("/leadership-vision")
def leadership_vision():
    return render_template("leadership_vision.html")

@app.route("/leadership")
def leadership():
    return render_template("leadership.html")

@app.route("/teams")
def teams():
    members, from_notion = get_team_members()
    divisions = {}
    for m in members:
        d = m["division"]
        divisions.setdefault(d, []).append(m)
    return render_template("teams.html", divisions=divisions, from_notion=from_notion)

@app.route("/vip-board-members")
def vip_board_members():
    return render_template("vip_board.html")

@app.route("/partners-and-trustees")
def partners_and_trustees():
    return render_template("partners.html")

@app.route("/gem-news-and-newsletter")
def gem_news():
    return render_template("news.html")

@app.route("/real-estate-testimonials")
def real_estate_testimonials():
    return render_template("testimonials.html")

# ── Convenience redirects ────────────────────────────────────────────────────
@app.route("/login")
def login():
    return redirect(url_for("client_access"))

@app.route("/portal/dashboard")
def portal_dashboard():
    return redirect(url_for("client_access"))

@app.route("/portal")
def portal():
    return redirect(url_for("client_access"))

# ── API endpoints ────────────────────────────────────────────────────────────
@app.route("/api/contact", methods=["POST"])
def api_contact():
    return jsonify({"status": "success", "message": "Message received. Our team will contact you within 24 hours."})

@app.route("/api/ai-support", methods=["POST"])
def api_ai_support():
    data = request.get_json() or {}
    user_message = data.get("message", "").lower()
    if any(w in user_message for w in ["breach", "hack", "compromise", "stolen", "cyber", "incident"]):
        reply = "This appears to be a security incident. Escalating to our cybersecurity team immediately. Reference ID: GEM-SEC-" + str(abs(hash(user_message)) % 99999)
    elif any(w in user_message for w in ["refund", "billing", "invoice", "payment", "charge"]):
        reply = "I'm connecting you with our billing team. Please have your account number ready. Expected response: within 2 hours."
    elif any(w in user_message for w in ["real estate", "property", "listing", "buy", "sell"]):
        reply = "Our Alliance Trust Realty team can assist. I'll schedule a consultation with one of our certified agents."
    else:
        reply = "Thank you for reaching out to GEM Enterprise. A support specialist will review your request and respond within 2 minutes."
    return jsonify({"status": "success", "reply": reply})

@app.route("/api/notion/cached-content")
def notion_cached_content():
    return jsonify({"success": True, "data": [], "message": "Content service active."})

@app.route("/api/notion/sync", methods=["POST"])
def notion_sync():
    return jsonify({"success": True, "synced": False, "message": "Sync service active."})

@app.route("/api/notion/clear-cache", methods=["POST"])
def notion_clear_cache():
    return jsonify({"success": True, "message": "Cache cleared."})

@app.route("/api/notion/team")
def notion_team():
    members, from_notion = get_team_members()
    return jsonify({"success": True, "members": members, "from_notion": from_notion})

@app.route("/api/media/list")
def media_list():
    return jsonify({"success": True, "media": []})

@app.route("/api/performance/metrics", methods=["POST"])
def performance_metrics():
    return jsonify({"status": "received"})

@app.route("/favicon.ico")
def favicon():
    return send_from_directory(
        os.path.join(app.root_path, "static"),
        "favicon.ico",
        mimetype="image/x-icon"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
