# RUDHI Android Source v1
এই ZIP-এ Android chat app, FastAPI backend, Master Constitution এবং GitHub Actions cloud APK build workflow আছে। এটি এখনো পূর্ণ AI নয়; APK build ও বাস্তব ফোনে পরীক্ষা এখনো করা হয়নি।

## ফোন থেকে APK build
1. GitHub account-এ লগইন করো।
2. ZIP extract করে সব ফাইলসহ নতুন repository-তে upload করো।
3. Repository-এর Actions tab খোলো।
4. Build RUDHI Android APK workflow চালাও (Run workflow)।
5. সফল হলে Artifacts থেকে RUDHI-debug-apk download করে extract করো।
6. app-debug.apk ইনস্টল করো।

## Backend
Python 3.11+ লাগবে:
`pip install -r requirements.txt`
`OPENAI_API_KEY` ও `RUDHI_OWNER_TOKEN` server environment-এ সেট করে `uvicorn main:app --host 0.0.0.0 --port 8000` চালাও।
Production-এ HTTPS reverse proxy, secret protection, rate limit ও monitoring দরকার। Android কেবল HTTPS backend URL গ্রহণ করে।

## এই v1-এ এখনো নেই
Persistent memory, voice, multi-agent, research/browser tools, cybersecurity lab integrations, trading integrations, approval/audit engine, actual emergency-stop cancellation, production hosting, signed release APK ও full device QA। Chat history এখনো app memory-তে অস্থায়ী।
API key কখনো APK বা chat-এ দেবে না।
