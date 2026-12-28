from flask import Flask, render_template_string, request, jsonify
from datetime import datetime
import json
import os

app = Flask(__name__)

# --- CUSTOMIZE YOUR MESSAGE HERE ---
FAVOURITE_PERSON_NAME = "My Dearest"   # Replace with their name
YOUR_NAME = "Me"                       # Replace with your name
ADMIN_PASSWORD = "2027"                # Password to view the /admin tracking page

SURPRISE_MESSAGES = [
    "You are the brightest part of my 2026, and I can't wait to make even more memories with you in 2027!",
    "Thank you for always being my safe space, my biggest smile, and my favorite person. Happy New Year!",
    "May 2027 bring you endless laughter, success, peace, and everything your heart desires. I'm always cheering for you!",
    "No matter what 2027 holds, as long as you're in it, it's going to be an amazing year. Cheers to us!"
]

DATA_FILE = "tracking_log.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"events": [], "comments": []}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def log_event(event_type, detail=""):
    data = load_data()
    data["events"].append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "event": event_type,
        "detail": detail,
        "ip": request.remote_addr
    })
    save_data(data)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>A Special 2027 Surprise For {{ person_name }}</title>
    <link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Poppins:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            background: radial-gradient(circle at top, #2e1065 0%, #0f172a 55%, #020617 100%);
            color: #ffffff;
            font-family: 'Poppins', sans-serif;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            overflow-x: hidden;
            padding: 30px 15px;
            text-align: center;
        }
        canvas {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 1;
        }
        .hearts-bg {
            position: fixed;
            inset: 0;
            pointer-events: none;
            z-index: 0;
            overflow: hidden;
        }
        .float-item {
            position: absolute;
            bottom: -40px;
            font-size: 1.4rem;
            opacity: 0.35;
            animation: floatUp linear infinite;
        }
        @keyframes floatUp {
            0% { transform: translateY(0) rotate(0deg); opacity: 0; }
            20% { opacity: 0.45; }
            100% { transform: translateY(-110vh) rotate(360deg); opacity: 0; }
        }
        .container {
            position: relative;
            z-index: 2;
            width: 100%;
            max-width: 540px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .script-title {
            font-family: 'Great Vibes', cursive;
            font-size: clamp(2.6rem, 8vw, 4rem);
            color: #fde047;
            text-shadow: 0 0 20px rgba(253, 224, 71, 0.6), 0 0 40px rgba(244, 63, 94, 0.4);
            margin-bottom: 4px;
        }
        .subtitle {
            font-size: 0.98rem;
            color: #e2e8f0;
            margin-bottom: 35px;
            font-weight: 300;
        }

        /* --- Glowing 3D Gift Box --- */
        .box-wrapper {
            position: relative;
            width: 170px;
            height: 150px;
            cursor: pointer;
            margin-bottom: 25px;
            transition: transform 0.3s ease;
        }
        .box-wrapper:hover { transform: scale(1.08); }
        .box-wrapper.shaking { animation: shake 0.7s ease-in-out infinite; }
        @keyframes shake {
            0%, 100% { transform: rotate(0deg); }
            20% { transform: rotate(-5deg); }
            40% { transform: rotate(5deg); }
            60% { transform: rotate(-3deg); }
            80% { transform: rotate(3deg); }
        }
        .box-body {
            position: absolute;
            bottom: 0;
            width: 170px;
            height: 115px;
            background: linear-gradient(145deg, #9f1239, #e11d48, #fb7185);
            border-radius: 0 0 14px 14px;
            box-shadow: 0 20px 45px rgba(0, 0, 0, 0.65), 0 0 35px rgba(251, 113, 133, 0.35);
        }
        .box-body::before {
            content: '';
            position: absolute;
            left: 50%;
            transform: translateX(-50%);
            width: 28px;
            height: 100%;
            background: linear-gradient(90deg, #d97706, #fde047, #f59e0b);
        }
        .box-lid {
            position: absolute;
            top: 0;
            left: -10px;
            width: 190px;
            height: 42px;
            background: linear-gradient(145deg, #e11d48, #f43f5e);
            border-radius: 10px;
            z-index: 3;
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.45);
            transition: transform 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275), opacity 0.6s ease;
        }
        .box-lid::before {
            content: '';
            position: absolute;
            left: 50%;
            transform: translateX(-50%);
            width: 28px;
            height: 100%;
            background: linear-gradient(90deg, #d97706, #fde047, #f59e0b);
        }
        .bow {
            position: absolute;
            top: -24px;
            left: 50%;
            transform: translateX(-50%);
            width: 64px;
            height: 28px;
            display: flex;
            justify-content: space-between;
        }
        .bow::before, .bow::after {
            content: '';
            width: 30px;
            height: 26px;
            border: 6px solid #fde047;
            border-radius: 50% 50% 0 50%;
            transform: rotate(-15deg);
            filter: drop-shadow(0 0 8px rgba(253, 224, 71, 0.6));
        }
        .bow::after {
            border-radius: 50% 50% 50% 0;
            transform: rotate(15deg);
        }
        .box-wrapper.open .box-lid {
            transform: translateY(-100px) rotate(-28deg);
            opacity: 0;
        }

        /* --- Glass Wish Card --- */
        .glass-card {
            display: none;
            width: 100%;
            background: rgba(255, 255, 255, 0.08);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(253, 224, 71, 0.35);
            border-radius: 20px;
            padding: 28px 24px;
            box-shadow: 0 15px 45px rgba(0, 0, 0, 0.45);
            animation: popIn 0.6s ease forwards;
            margin-bottom: 20px;
        }
        @keyframes popIn {
            from { opacity: 0; transform: scale(0.85) translateY(20px); }
            to { opacity: 1; transform: scale(1) translateY(0); }
        }
        .glass-card h2 {
            color: #fde047;
            font-size: 1.35rem;
            margin-bottom: 12px;
        }
        .glass-card p {
            color: #f8fafc;
            font-size: 1.05rem;
            line-height: 1.7;
            margin-bottom: 14px;
        }
        .sender {
            font-style: italic;
            color: #7dd3fc;
            font-size: 0.92rem;
        }
        .btn {
            margin-top: 10px;
            padding: 11px 24px;
            background: linear-gradient(90deg, #f59e0b, #fde047);
            color: #0f172a;
            font-weight: 600;
            border: none;
            border-radius: 30px;
            cursor: pointer;
            font-size: 0.95rem;
            transition: transform 0.2s, box-shadow 0.2s;
            box-shadow: 0 4px 15px rgba(245, 158, 11, 0.4);
        }
        .btn:hover {
            transform: translateY(-2px) scale(1.03);
            box-shadow: 0 8px 22px rgba(245, 158, 11, 0.55);
        }

        /* --- Comment Box --- */
        .comment-section {
            display: none;
            width: 100%;
            background: rgba(15, 23, 42, 0.65);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 18px;
            padding: 22px;
            text-align: left;
            margin-top: 8px;
            animation: popIn 0.7s ease forwards;
        }
        .comment-section h3 {
            font-size: 1.1rem;
            color: #fda4af;
            margin-bottom: 12px;
            text-align: center;
        }
        .comment-section input,
        .comment-section textarea {
            width: 100%;
            padding: 10px 14px;
            margin-bottom: 10px;
            border-radius: 10px;
            border: 1px solid rgba(255, 255, 255, 0.2);
            background: rgba(255, 255, 255, 0.08);
            color: #ffffff;
            font-family: 'Poppins', sans-serif;
            font-size: 0.92rem;
            outline: none;
        }
        .comment-section textarea {
            resize: vertical;
            min-height: 75px;
        }
        .comment-list {
            margin-top: 16px;
            max-height: 200px;
            overflow-y: auto;
        }
        .comment-item {
            background: rgba(255, 255, 255, 0.06);
            border-left: 3px solid #fde047;
            padding: 10px 12px;
            border-radius: 8px;
            margin-bottom: 8px;
            font-size: 0.88rem;
        }
        .comment-item strong { color: #fde047; }
        .comment-item small { display: block; color: #94a3b8; font-size: 0.72rem; margin-top: 4px; }
        .status-msg {
            font-size: 0.85rem;
            color: #4ade80;
            text-align: center;
            margin-top: 6px;
        }
    </style>
</head>
<body>
    <div class="hearts-bg" id="heartsBg"></div>
    <canvas id="fireworks"></canvas>

    <div class="container">
        <div class="script-title">Happy New Year 2027</div>
        <p class="subtitle" id="instruction">Hey {{ person_name }}, tap the glowing box to unwrap your surprise!</p>

        <div class="box-wrapper shaking" id="giftBox" onclick="openBox()">
            <div class="box-lid"><div class="bow"></div></div>
            <div class="box-body"></div>
        </div>

        <div class="glass-card" id="wishCard">
            <h2>✨ For {{ person_name }} ✨</h2>
            <p id="wishText"></p>
            <div class="sender">— Always yours, {{ sender_name }}</div>
            <button class="btn" onclick="showNextWish()">Open Another Wish 🎁</button>
        </div>

        <!-- Interactive Comment Box -->
        <div class="comment-section" id="commentSection">
            <h3>💌 Leave a Note Back for {{ sender_name }}</h3>
            <input type="text" id="commentName" value="{{ person_name }}" placeholder="Your name">
            <textarea id="commentText" placeholder="Write your New Year wish or reply here..."></textarea>
            <button class="btn" style="width: 100%;" onclick="submitComment()">Send Message ✨</button>
            <div class="status-msg" id="statusMsg"></div>

            <div class="comment-list" id="commentList">
                {% for c in comments %}
                <div class="comment-item">
                    <strong>{{ c.name }}:</strong> {{ c.message }}
                    <small>{{ c.time }}</small>
                </div>
                {% endfor %}
            </div>
        </div>
    </div>

    <script>
        const wishes = {{ wishes | tojson }};
        let currentIndex = 0;
        let isOpen = false;

        // Floating sparkles/hearts background
        const bg = document.getElementById("heartsBg");
        const icons = ["✨", "💖", "⭐", "🥂", "💫"];
        for (let i = 0; i < 18; i++) {
            const el = document.createElement("div");
            el.className = "float-item";
            el.innerText = icons[Math.floor(Math.random() * icons.length)];
            el.style.left = Math.random() * 100 + "%";
            el.style.animationDuration = (Math.random() * 8 + 7) + "s";
            el.style.animationDelay = Math.random() * 6 + "s";
            bg.appendChild(el);
        }

        // Send tracking event to Python backend
        function trackEvent(eventName, detail = "") {
            fetch("/track", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ event: eventName, detail: detail })
            }).catch(() => {});
        }

        function openBox() {
            if (isOpen) return;
            isOpen = true;
            document.getElementById("giftBox").classList.remove("shaking");
            document.getElementById("giftBox").classList.add("open");
            document.getElementById("instruction").innerText = "Wishing you magic, joy, and love all year long!";

            document.getElementById("wishText").innerText = wishes[currentIndex];
            document.getElementById("wishCard").style.display = "block";
            document.getElementById("commentSection").style.display = "block";

            trackEvent("Box Opened", "Opened first wish");

            for (let i = 0; i < 6; i++) {
                setTimeout(() => {
                    createFirework(Math.random() * canvas.width, Math.random() * (canvas.height * 0.5));
                }, i * 250);
            }
        }

        function showNextWish() {
            currentIndex = (currentIndex + 1) % wishes.length;
            const wishText = document.getElementById("wishText");
            const card = document.getElementById("wishCard");

            wishText.innerText = wishes[currentIndex];
            card.style.animation = "none";
            card.offsetHeight;
            card.style.animation = "popIn 0.5s ease forwards";

            trackEvent("Next Wish Clicked", `Viewed wish #${currentIndex + 1}`);
            createFirework(canvas.width / 2, canvas.height * 0.35);
        }

        function submitComment() {
            const name = document.getElementById("commentName").value.trim() || "Anonymous";
            const message = document.getElementById("commentText").value.trim();
            const statusMsg = document.getElementById("statusMsg");

            if (!message) {
                statusMsg.style.color = "#fb7185";
                statusMsg.innerText = "Please write a message first!";
                return;
            }

            fetch("/comment", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ name, message })
            })
            .then(res => res.json())
            .then(data => {
                if (data.success) {
                    const list = document.getElementById("commentList");
                    const item = document.createElement("div");
                    item.className = "comment-item";
                    item.innerHTML = `<strong>${escapeHtml(data.comment.name)}:</strong> ${escapeHtml(data.comment.message)}<small>${data.comment.time}</small>`;
                    list.prepend(item);

                    document.getElementById("commentText").value = "";
                    statusMsg.style.color = "#4ade80";
                    statusMsg.innerText = "Your message was sent! 💖";
                    createFirework(canvas.width / 2, canvas.height * 0.3);
                }
            });
        }

        function escapeHtml(text) {
            const div = document.createElement("div");
            div.innerText = text;
            return div.innerHTML;
        }

        // --- Fireworks Canvas ---
        const canvas = document.getElementById("fireworks");
        const ctx = canvas.getContext("2d");
        let particles = [];

        function resize() {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
        }
        window.addEventListener("resize", resize);
        resize();

        class Particle {
            constructor(x, y, color) {
                this.x = x; this.y = y; this.color = color;
                const angle = Math.random() * Math.PI * 2;
                const speed = Math.random() * 5 + 1.5;
                this.vx = Math.cos(angle) * speed;
                this.vy = Math.sin(angle) * speed;
                this.alpha = 1;
                this.decay = Math.random() * 0.015 + 0.01;
            }
            update() {
                this.vx *= 0.98; this.vy *= 0.98; this.vy += 0.04;
                this.x += this.vx; this.y += this.vy; this.alpha -= this.decay;
            }
            draw() {
                ctx.save();
                ctx.globalAlpha = this.alpha;
                ctx.fillStyle = this.color;
                ctx.beginPath();
                ctx.arc(this.x, this.y, 2.5, 0, Math.PI * 2);
                ctx.fill();
                ctx.restore();
            }
        }

        const colors = ["#fde047", "#fb7185", "#38bdf8", "#c084fc", "#f9a8d4"];
        function createFirework(x, y) {
            const color = colors[Math.floor(Math.random() * colors.length)];
            for (let i = 0; i < 55; i++) particles.push(new Particle(x, y, color));
        }

        function animate() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            for (let i = particles.length - 1; i >= 0; i--) {
                particles[i].update();
                particles[i].draw();
                if (particles[i].alpha <= 0) particles.splice(i, 1);
            }
            requestAnimationFrame(animate);
        }
        animate();
    </script>
</body>
</html>
"""

ADMIN_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Tracking Dashboard - 2027 Wish Box</title>
    <style>
        body { background: #0f172a; color: #f8fafc; font-family: Arial, sans-serif; padding: 30px; }
        h1, h2 { color: #fde047; }
        table { width: 100%; border-collapse: collapse; margin-top: 15px; margin-bottom: 35px; background: #1e293b; border-radius: 8px; overflow: hidden; }
        th, td { padding: 12px; border-bottom: 1px solid #334155; text-align: left; }
        th { background: #334155; color: #38bdf8; }
        .badge { background: #e11d48; padding: 3px 8px; border-radius: 12px; font-size: 0.85rem; }
    </style>
</head>
<body>
    <h1>📊 2027 Wish Box Tracking Log</h1>
    <p>Total Visits & Actions: <strong>{{ events|length }}</strong> | Total Comments: <strong>{{ comments|length }}</strong></p>

    <h2>💌 Comments Received</h2>
    <table>
        <tr><th>Time</th><th>Name</th><th>Message</th></tr>
        {% for c in comments %}
        <tr><td>{{ c.time }}</td><td>{{ c.name }}</td><td>{{ c.message }}</td></tr>
        {% endfor %}
    </table>

    <h2>👀 Activity & Tracking History</h2>
    <table>
        <tr><th>Time</th><th>Event</th><th>Details</th><th>IP Address</th></tr>
        {% for e in events %}
        <tr>
            <td>{{ e.time }}</td>
            <td><span class="badge">{{ e.event }}</span></td>
            <td>{{ e.detail }}</td>
            <td>{{ e.ip }}</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

@app.route("/")
def home():
    log_event("Page Visited", "Opened main website")
    data = load_data()
    return render_template_string(
        HTML_TEMPLATE,
        person_name=FAVOURITE_PERSON_NAME,
        sender_name=YOUR_NAME,
        wishes=SURPRISE_MESSAGES,
        comments=list(reversed(data["comments"]))
    )

@app.route("/track", methods=["POST"])
def track():
    payload = request.get_json() or {}
    log_event(payload.get("event", "Action"), payload.get("detail", ""))
    return jsonify({"success": True})

@app.route("/comment", methods=["POST"])
def comment():
    payload = request.get_json() or {}
    name = payload.get("name", "Anonymous").strip()
    message = payload.get("message", "").strip()
    if not message:
        return jsonify({"success": False}), 400

    entry = {
        "name": name,
        "message": message,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    data = load_data()
    data["comments"].append(entry)
    save_data(data)
    log_event("Comment Submitted", f"From {name}")
    return jsonify({"success": True, "comment": entry})

@app.route("/admin")
def admin():
    password = request.args.get("pw")
    if password != ADMIN_PASSWORD:
        return "Unauthorized. Add ?pw=2027 to the URL (change ADMIN_PASSWORD in code).", 401
    data = load_data()
    return render_template_string(
        ADMIN_TEMPLATE,
        events=list(reversed(data["events"])),
        comments=list(reversed(data["comments"]))
    )

if __name__ == "__main__":
    app.run(debug=True)