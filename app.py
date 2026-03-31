from flask import Flask, request, jsonify
import requests
import base64
import time

app = Flask(__name__)


API_KEY = "a6d68ae27e6ee885c2278ce516a9f85d0958b3bb82a910c149e083fa1dca21ce"

headers = {
    "x-apikey": API_KEY
}

@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json()
    url = data.get("url")

    try:
        # 1️⃣ ابعت اللينك لـ VirusTotal
        scan_url = "https://www.virustotal.com/api/v3/urls"
        requests.post(scan_url, headers=headers, data={"url": url})

        # ⏳ استنى شوية عشان النتيجة تظهر
        time.sleep(2)

        # 2️⃣ encode URL
        url_id = base64.urlsafe_b64encode(url.encode()).decode().strip("=")

        # 3️⃣ هات التقرير
        report_url = f"https://www.virustotal.com/api/v3/urls/{url_id}"
        response = requests.get(report_url, headers=headers)

        if response.status_code != 200:
            return jsonify({"result": "Error ❌"})

        result = response.json()

        stats = result["data"]["attributes"]["last_analysis_stats"]

        malicious = stats.get("malicious", 0)
        suspicious = stats.get("suspicious", 0)

        # 🔥 الحكم النهائي
        if malicious > 0:
            return jsonify({"result": f"Dangerous ❌ ({malicious} engines)"})
        elif suspicious > 0:
            return jsonify({"result": f"Suspicious ⚠️ ({suspicious})"})
        else:
            return jsonify({"result": "Safe ✅"})

    except Exception as e:
        print(e)
        return jsonify({"result": "Connection Error ❌"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)