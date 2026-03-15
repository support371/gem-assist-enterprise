from flask import Flask, render_template, request, redirect, url_for, jsonify, send_from_directory
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "gem-enterprise-secret-2024")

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

# ── Community / People ────────────────────────────────────────────────────────
@app.route("/leadership-vision")
def leadership_vision():
    return render_template("leadership_vision.html")

@app.route("/leadership")
def leadership():
    return render_template("leadership.html")

@app.route("/teams")
def teams():
    return render_template("teams.html")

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
    data = request.get_json() or {}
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
        reply = "Thank you for reaching out to GEM Enterprise. A support specialist will review your request and respond within 2 minutes. Is there anything else I can help clarify?"
    return jsonify({"status": "success", "reply": reply})

@app.route("/api/notion/cached-content")
def notion_cached_content():
    return jsonify({"success": True, "data": [], "message": "Content service active."})

@app.route("/api/notion-sync")
def notion_sync():
    return jsonify({"success": True, "synced": False, "message": "Sync service active."})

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
