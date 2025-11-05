```markdown
# 🧮 GCD Docker Agent

這是一個簡單的 **Dockerized Agent** 範例，用來展示：
- 如何將一個 Python 腳本（`gcd(a, b)`）包裝成容器；
- 並且讓容器能透過命令列參數執行；
- 形成一個最小的「Agent 範例」。

---

## 🚀 專案架構

```

gcd-docker/
├── Dockerfile
├── gcd.py
└── agents.md

````

| 檔案 | 說明 |
|------|------|
| `gcd.py` | 主程式，計算兩個整數的最大公因數（GCD） |
| `Dockerfile` | 建構容器環境，定義執行方式 |
| `agents.md` | 文件說明（本檔） |

---

## 🧠 程式邏輯：`gcd.py`

```python
import sys
import math

if len(sys.argv) != 3:
    print("Usage: gcd.py <a> <b>")
    sys.exit(1)

a, b = int(sys.argv[1]), int(sys.argv[2])
print(f"gcd({a}, {b}) = {math.gcd(a, b)}")
````

* 接收兩個參數 `a`、`b`
* 計算最大公因數（`math.gcd`）
* 直接輸出結果到標準輸出

---

## 🧱 Dockerfile

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY gcd.py .
ENTRYPOINT ["python", "gcd.py"]
```

* 使用輕量版 Python 環境
* 複製程式到容器內
* 設定預設入口點，允許參數傳遞

---

## 🧰 建構與執行

### 1️⃣ 建構映像

```bash
docker build -t gcd-app .
```

### 2️⃣ 執行容器（傳入兩個整數）

```bash
docker run --rm gcd-app 48 18
```

輸出：

```
gcd(48, 18) = 6
```

### 3️⃣ 錯誤用法

```bash
docker run --rm gcd-app
```

輸出：

```
Usage: gcd.py <a> <b>
```

---

## ⚙️ 執行原理

Dockerfile 中的：

```dockerfile
ENTRYPOINT ["python", "gcd.py"]
```

使得當你執行：

```bash
docker run gcd-app 12 9
```

實際指令變為：

```bash
python gcd.py 12 9
```

也就是說「`docker run` 後面的參數」會自動傳給 Python 腳本。

---

## 🧩 擴充方向

| 類型            | 想法                  | 說明                  |
| ------------- | ------------------- | ------------------- |
| ✅ REST API 版本 | 用 Flask 包裝 `gcd.py` | 可讓網頁或 LLM 呼叫        |
| ✅ CLI 工具版本    | 用 `argparse` 包裝     | 提供更多指令列選項           |
| ✅ 多函式 Agent   | 加入 LCM、mod、sum 等運算  | 模擬「可指令化 agent」      |
| ✅ LLM 集成      | 讓 LLM 自動產生參數並執行容器   | 可用於 AutoML / 自動試驗場景 |

---

## 💬 範例用途

* 教學範例：展示如何用 Docker 封裝最小可執行單元。
* 測試環境：可作為 CI/CD pipeline 的測試容器。
* AI Agent 範例：未來可讓 LLM 呼叫此容器執行具體任務。

---

## 🧾 授權與作者

**Author:** Your Name
**License:** MIT

> 本專案為教學與實驗用途，歡迎自由修改與擴充。

```

---

是否要我幫你補一個「REST API 版的 GCD Agent」範例（讓容器能接收 HTTP 參數 `/gcd?a=12&b=9`）？  
那樣你就能從網頁或其他 agent 呼叫這個 container。
```
