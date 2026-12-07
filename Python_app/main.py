import http.server
import socketserver
import webbrowser
import threading

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Grade Checker</title>
  <style>
    * {
      box-sizing: border-box;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }
    body {
      background-color: #f4f6f8;
      color: #1f2937;
      margin: 0;
      padding: 16px;
      display: flex;
      justify-content: center;
    }
    .container {
      background: #ffffff;
      width: 100%;
      max-width: 480px;
      padding: 24px;
      border-radius: 12px;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    }
    h1 {
      font-size: 1.35rem;
      margin-top: 0;
      margin-bottom: 20px;
      color: #111827;
    }
    .input-group {
      margin-bottom: 16px;
    }
    label {
      display: block;
      font-weight: 600;
      margin-bottom: 6px;
      font-size: 0.95rem;
    }
    input[type="number"] {
      width: 100%;
      padding: 12px;
      font-size: 1rem;
      border: 1px solid #d1d5db;
      border-radius: 8px;
    }
    button {
      width: 100%;
      padding: 14px;
      font-size: 1rem;
      font-weight: 600;
      color: #ffffff;
      background-color: #2563eb;
      border: none;
      border-radius: 8px;
      cursor: pointer;
      margin-top: 8px;
    }
    button:active {
      background-color: #1d4ed8;
    }
    .results-container {
      margin-top: 24px;
      display: none;
      flex-direction: column;
      gap: 12px;
    }
    .course-box {
      padding: 14px;
      background-color: #f9fafb;
      border: 1px solid #e5e7eb;
      border-radius: 8px;
      line-height: 1.5;
      font-size: 0.95rem;
    }
    .passed {
      color: blue;
      font-family: "Comic Sans MS", "Comic Sans", cursive;
      font-weight: bold;
    }
    .failed {
      color: red;
      font-family: "Comic Sans MS", "Comic Sans", cursive;
      font-weight: bold;
    }
  </style>
</head>
<body>
  <div class="container">
    <h1>Grade checker for Calculus, English and Statistics.</h1>

    <div class="input-group">
      <label for="calculus">Enter score for Calculus:</label>
      <input type="number" id="calculus" step="any" placeholder="0">
    </div>

    <div class="input-group">
      <label for="english">Enter score for English:</label>
      <input type="number" id="english" step="any" placeholder="0">
    </div>

    <div class="input-group">
      <label for="statistics">Enter score for Statistics:</label>
      <input type="number" id="statistics" step="any" placeholder="0">
    </div>

    <button onclick="checkGrades()">Check Grades</button>

    <div id="results" class="results-container">
      <div id="calc-box" class="course-box"></div>
      <div id="eng-box" class="course-box"></div>
      <div id="stat-box" class="course-box"></div>
      <div id="avg-box" class="course-box"></div>
    </div>
  </div>

  <script>
    function checkGrades() {
      const c = parseFloat(document.getElementById("calculus").value);
      const e = parseFloat(document.getElementById("english").value);
      const s = parseFloat(document.getElementById("statistics").value);

      if (isNaN(c) || isNaN(e) || isNaN(s)) {
        alert("Please enter valid numbers for all three scores.");
        return;
      }

      // Calculus conditionals
      let calcHTML = "";
      if (c >= 80) {
        calcHTML = `You've received an A for Calculus!<br><span class="passed">You have passed!</span>`;
      } else if (c >= 70) {
        calcHTML = `You've received a B for Calculus!<br><span class="passed">You have passed!</span>`;
      } else if (c >= 60) {
        calcHTML = `You've received a C for Calculus!<br><span class="passed">You have passed!</span>`;
      } else {
        calcHTML = `You've received a D for Calculus!<br><span class="failed">You have failed! Don't be ashamed of yourself, that's your parents' job!</span>`;
      }
      document.getElementById("calc-box").innerHTML = calcHTML;

      // English conditionals
      let engHTML = "";
      if (e >= 80) {
        engHTML = `You've received an A for English!<br><span class="passed">You have passed!</span>`;
      } else if (e >= 70) {
        engHTML = `You've received a B for English!<br><span class="passed">You have passed!</span>`;
      } else if (e >= 60) {
        engHTML = `You've received a C for English!<br><span class="passed">You have passed!</span>`;
      } else {
        engHTML = `You've received a D for English!<br><span class="failed">You have failed! Don't be ashamed of yourself, that's your parents' job!</span>`;
      }
      document.getElementById("eng-box").innerHTML = engHTML;

      // Statistics conditionals
      let statHTML = "";
      if (s >= 80) {
        statHTML = `You've received an A for Statistics!<br><span class="passed">You have passed!</span>`;
      } else if (s >= 70) {
        statHTML = `You've received a B for Statistics!<br><span class="passed">You have passed!</span>`;
      } else if (s >= 60) {
        statHTML = `You've received a C for Statistics!<br><span class="passed">You have passed!</span>`;
      } else {
        statHTML = `You've received a D for Statistics!<br><span class="failed">You have failed! Don't be ashamed of yourself, that's your parents' job!</span>`;
      }
      document.getElementById("stat-box").innerHTML = statHTML;

      // Average calculation
      const sum = c + e + s;
      const avg = sum / 3;
      let avgHTML = `Your average score in all the 3 courses is: ${avg.toFixed(2)}<br>`;

      if (avg >= 80 || avg >= 70 || avg >= 60) {
        avgHTML += `<span class="passed">You have passed!</span>`;
      } else {
        avgHTML += `<span class="failed">You have failed! Don't be ashamed of yourself, that's your parents' job!</span>`;
      }
      document.getElementById("avg-box").innerHTML = avgHTML;

      document.getElementById("results").style.display = "flex";
    }
  </script>
</body>
</html>
"""

class GradeHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_CONTENT.encode("utf-8"))

PORT = 8000

with socketserver.TCPServer(("", PORT), GradeHandler) as httpd:
    print(f"Serving Grade Checker at http://localhost:{PORT}")
    threading.Timer(1.0, lambda: webbrowser.open(f"http://localhost:{PORT}")).start()
    httpd.serve_forever()