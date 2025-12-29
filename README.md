# Search Results Analyzer (Learning Project)

A lightweight GUI-based application to **analyze search engine results** by uploading a list of keywords and fetching the **top organic results** using **Google Custom Search JSON API**.

This project is built **purely for learning purposes** to understand:
- API integrations  
- SERP data handling  
- GUI-based data pipelines  
- Basic SEO data analysis workflows  

---

## 🚀 Features

- Upload a CSV file containing keywords  
- Fetch **top 10 organic results per keyword**  
- Country (`gl`) and Language (`hl`) support  
- View results in a structured table  
- Export results as CSV  
- Run history with saved results (SQLite)  

---

## 🧠 Tech Stack

- Python  
- Streamlit (GUI)  
- Google Custom Search JSON API  
- SQLite (local storage)  
- Pandas  

---

## 📁 Project Structure

serp-gui/
├── app.py
├── pages/
│ ├── 1_Run_SERP.py
│ └── 2_History.py
├── src/
│ ├── providers/
│ │ └── google_cse.py
│ ├── db.py
│ ├── runner.py
│ └── utils.py
├── data/
├── .env.example
├── requirements.txt
└── README.md


---

## 🔑 How to Create Google API Key & CX (CSE ID)

### Step 1: Create Google Custom Search Engine (CX)
1. Go to https://programmablesearchengine.google.com/
2. Click **Add**
3. Choose **Search the entire web**
4. Create the search engine
5. Copy the **Search Engine ID (CX)**


---

### Step 2: Create API Key
1. Go to **Google Cloud Console**
2. Create a new project (or select an existing one)
3. Enable **Custom Search JSON API**
4. Go to **APIs & Services → Credentials**
5. Create an **API Key**
6. (Recommended) Restrict it to:
   - API: Custom Search JSON API

---

### Step 3: Configure Environment Variables
Create a `.env` file in the project root:### Step 3: Configure Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_CSE_API_KEY=YOUR_API_KEY_HERE
GOOGLE_CSE_CX=YOUR_CX_ID_HERE

▶️ How to Run Locally
1️⃣ Clone the repository
git clone https://github.com/iampragnesh05/search-results-analyzer.git
cd serp-gui

2️⃣ Create virtual environment
python -m venv .venv
Activate it:
Windows
.venv\Scripts\activate

Mac / Linux
source .venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run the application\
streamlit run app.py

The app will open at:
http://localhost:8501

📄 Example CSV Format
The CSV file must contain a column named keyword.
keyword
mg comet ev price
mg windsor ev range
mg hector on road price
electric cars in india under 10 lakhs
brand protection software
google ai overview seo
shopify seo issues
fake reviews detection
copyright infringement online
serp api alternatives

Maximum 10 keywords per run
Extra columns are ignored


## 🖼️ Screenshots

### App Overview
![App Overview](image/img1.png)

### Run SERP – CSV Upload
![Run SERP CSV Upload](image/img2.png)
![Run SERP Preview](image/img3.png)

### Results Table & Export
![Results Table & Export](image/img4.png)

⚠️ Limitations (By Design)

Uses Google Custom Search API (not raw Google SERP)
No People Also Ask, Local Pack, or Ads data
Limited daily quota (free tier)
Intended for learning and experimentation only

🧩 Future Improvements
Provider switch (SerpApi / Bing API)
Domain share & average position analysis
Keyword overlap / cannibalization insights
Charts and visualizations
Authentication and multi-user support

👨‍💻 Author
Built by Pragnesh Shrimal
This project is created for learning, experimentation, and understanding SEO-focused data pipelines.

