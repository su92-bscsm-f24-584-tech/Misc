import os
import subprocess
import time
import requests

def language_tool_server(
    port: int = 8081,
    jar_path: str = r"D:\PYTHON PROJECTS\Prompt tool\offliner\language_tool_python\LanguageTool-6.8-SNAPSHOT\languagetool-server.jar",
    max_wait_time: int = 30
):
    """Start LanguageTool HTTP server locally if it's not already running."""
    url = f"http://localhost:{port}/v2/languages"

    # 1️⃣ Check if already running
    try:
        requests.get(url, timeout=3)
        print(f"✅ LanguageTool server already running on port {port}")
        return True
    except requests.ConnectionError:
        pass

    # 2️⃣ Verify JAR
    if not os.path.exists(jar_path):
        raise FileNotFoundError(f"❌ LanguageTool JAR not found at: {jar_path}")

    print("🚀 Starting local LanguageTool server...")

    # 3️⃣ Start server with full classpath
    subprocess.Popen(
    [
        "java",
        "-cp",
        f"{os.path.dirname(jar_path)}/*",
        "org.languagetool.server.HTTPServer",
        "--port", str(port),
        "--disabledRules", "WHITESPACE_RULE,UPPERCASE_SENTENCE_START,COMMA_PARENTHESIS_WHITESPACE,DOUBLE_PUNCTUATION"
    ],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
    )


    # 4️⃣ Wait until server is responsive
    start_time = time.time()
    while time.time() - start_time < max_wait_time:
        try:
            res = requests.get(url, timeout=3)
            if res.status_code == 200:
                print(f"✅ LanguageTool server started successfully on port {port}")
                return True
        except requests.RequestException:
            pass
        time.sleep(2)  # ⏳ Wait 2 seconds before retry

    print("❌ Failed to start LanguageTool server after waiting.")
    return False
language_tool_server()