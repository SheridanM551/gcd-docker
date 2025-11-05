# 使用官方 Python 基底映像
FROM python:3.10-slim

# 設定工作目錄
WORKDIR /app

# 複製檔案進容器
COPY gcd.py .

# 設定預設執行指令
ENTRYPOINT ["python", "gcd.py"]
