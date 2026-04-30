"""Generate PDF reports and ingest them into ChromaDB vector store."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

PDF_DIR = os.path.join(os.path.dirname(__file__), "pdfs")
os.makedirs(PDF_DIR, exist_ok=True)


# ── PDF Content ───────────────────────────────────────────────────────────────
# We store the content as text and create simple PDFs using reportlab

DOCUMENTS = {
    "Q1_2025_Executive_Report.pdf": """
Q1 2025 EXECUTIVE REPORT — NOVA ENTERTAINMENT GROUP

EXECUTIVE SUMMARY
Q1 2025 has been a strong quarter for Nova Entertainment Group. Total revenue reached $2.1 billion, 
representing a 15% increase year-over-year. Our streaming platform saw subscriber growth of 12%, 
reaching 48 million active subscribers globally.

KEY HIGHLIGHTS
- Nebula Rising and Cosmic Dawn emerged as breakout hits, each exceeding $200M in revenue
- Sci-Fi genre continues to dominate, accounting for 38% of total viewership
- Comedy genre underperformed significantly, with average ROI of only 35% vs company average of 180%
- International markets, particularly APAC, grew 22% — led by strong performance in Mumbai, Tokyo, and Seoul

REVENUE BREAKDOWN
- Streaming subscriptions: $890M (+18% YoY)
- Theatrical releases: $680M (+8% YoY)  
- Licensing and syndication: $320M (+12% YoY)
- Merchandise and partnerships: $210M (+25% YoY)

CONTENT PERFORMANCE
Top performers this quarter: Wrath of Titans ($220M), Velocity ($198M), Nebula Rising ($230M)
Underperformers: Comedy titles averaged only $24M revenue against $16M average budget
The comedy slate needs urgent creative review — audiences are not responding to current comedy offerings.

AUDIENCE INSIGHTS
- 18-30 age group accounts for 52% of streaming hours
- Premium subscribers watch 3.2x more content than Basic tier
- Mobile viewing increased 28% — now represents 41% of total watch time
- Completion rates are highest for Sci-Fi (78%) and Action (74%), lowest for Comedy (42%)

STRATEGIC PRIORITIES FOR Q2
1. Double down on Sci-Fi and Action content — greenlight 3 new tentpole productions
2. Revisit comedy strategy — consider partnering with established comedy creators
3. Expand APAC marketing spend by 30%
4. Launch personalized recommendation engine to improve engagement
5. Investigate Stellar Run viral marketing potential — strong word-of-mouth growth detected

RISK FACTORS
- Rising production costs (up 12% industry-wide)
- Increased competition from rival streaming platforms
- Potential regulatory changes in EU market
- Comedy genre losses impacting overall portfolio diversity
""",

    "Campaign_Performance_Summary.pdf": """
MARKETING CAMPAIGN PERFORMANCE SUMMARY — Q1 2025

OVERVIEW
Total marketing spend in Q1 2025: $8.2M across all channels.
Overall campaign ROI: 340% (for every $1 spent, $3.40 in attributed revenue generated).

CHANNEL PERFORMANCE

Social Media
- Total spend: $3.1M
- Total impressions: 72M
- Click-through rate: 3.2%
- Conversion rate: 28%
- Best performer: Stellar Run social campaign (viral potential identified)
- Social media continues to be our most cost-effective channel for the 18-34 demographic

TV Advertising
- Total spend: $3.8M
- Total impressions: 95M
- Attribution rate: 12%
- Best performer: Wrath of Titans Super Bowl spot
- TV remains strongest for broad awareness but declining effectiveness for younger audiences

Digital Ads (Programmatic)
- Total spend: $1.0M
- Total impressions: 18M
- Click-through rate: 2.8%
- Conversion rate: 25%
- Most efficient for retargeting existing subscribers

Influencer Marketing
- Total spend: $0.3M
- Total impressions: 10M
- Engagement rate: 5.1%
- Highest engagement rate of any channel
- Stellar Run influencer campaign drove 63,000 conversions at lowest CPA

TITLE-SPECIFIC HIGHLIGHTS

Stellar Run: Social media buzz exceeded expectations by 280%. Organic sharing and user-generated 
content around Stellar Run is driving sustained interest well beyond release week. Recommend 
increasing Stellar Run marketing budget for Q2 to capitalize on trending momentum. The film's 
visual effects and quotable dialogue are particularly shareable on TikTok and Instagram.

Comedy Titles: Despite comparable marketing spend, comedy titles showed 60% lower conversion rates 
compared to action/sci-fi titles. Audience sentiment analysis reveals that comedy trailers are not 
resonating with target demographics. Recommend creative refresh for comedy marketing approach.

RECOMMENDATIONS FOR Q2
1. Increase influencer marketing budget by 50% — highest ROI channel
2. Shift 20% of TV budget to social media for younger demographics
3. Launch dedicated Stellar Run marketing extension campaign
4. Test new comedy marketing strategies (behind-the-scenes content, cast interviews)
5. Expand programmatic retargeting for churned subscribers
""",

    "Content_Roadmap_2025.pdf": """
CONTENT ROADMAP 2025 — NOVA ENTERTAINMENT GROUP

VISION
Nova Entertainment aims to become the #1 streaming destination for premium Sci-Fi and Action 
content while building a diversified portfolio across all major genres.

Q2 2025 PLANNED RELEASES
1. "Stellar Run 2: Quantum Leap" (Sci-Fi) — Fast-tracked sequel due to exceptional performance
   Budget: $65M | Projected revenue: $250M | Release: June 2025
   
2. "Iron Veil: Reckoning" (Action) — Sequel to the hit action franchise
   Budget: $70M | Projected revenue: $220M | Release: May 2025

3. "The Night Market" (Thriller) — Original IP from award-winning director
   Budget: $35M | Projected revenue: $120M | Release: July 2025

4. "Love Actually Twice" (Romance) — Holiday season release
   Budget: $25M | Projected revenue: $90M | Release: June 2025

COMEDY STRATEGY OVERHAUL
Given weak Q1 performance, the comedy division will undergo restructuring:
- Partnership with three top comedy writers secured
- Focus shift to comedy-drama hybrids rather than pure comedies
- Target 25-40 age demographic instead of current broad targeting
- Reduce comedy slate from 8 titles to 4 high-quality productions per year
- Increase per-title budget by 40% to attract A-list comedy talent

GENRE GROWTH STRATEGY
- Sci-Fi: Expand to 12 titles/year (from 8). Invest in VFX pipeline.
- Action: Maintain 10 titles/year. Focus on franchise building.
- Thriller: Grow to 8 titles/year. Emphasize limited series format.
- Horror: Test premium horror limited series — 4 titles/year.
- Drama: Award-season focused — 6 titles/year.
- Romance: Seasonal releases — 6 titles/year.
- Adventure: Family-friendly focus — 5 titles/year.

TECHNOLOGY INVESTMENTS
- AI-powered content recommendation engine (launch Q3 2025)
- Real-time audience analytics dashboard
- Personalized marketing automation
- Enhanced mobile streaming experience

INTERNATIONAL EXPANSION
- Launch dedicated Hindi-language content slate
- Expand Korean content partnerships
- Establish Tokyo production studio
- Target 60% international revenue by end of 2025

TALENT DEVELOPMENT
- Launch Nova Creator Academy
- Establish first-look deals with 5 emerging directors
- Partner with film schools in Mumbai, Seoul, and São Paulo
""",

    "Data_Privacy_Policy.pdf": """
DATA PRIVACY AND SECURITY POLICY — NOVA ENTERTAINMENT GROUP
Version 3.2 | Effective: January 1, 2025

1. SCOPE AND PURPOSE
This policy governs the collection, storage, processing, and sharing of all user and business data 
within Nova Entertainment Group. All employees, contractors, and AI systems must comply.

2. DATA CLASSIFICATION
Level 1 — PUBLIC: Press releases, published content metadata, public ratings
Level 2 — INTERNAL: Aggregate analytics, genre performance, marketing metrics
Level 3 — CONFIDENTIAL: Individual viewer data, revenue details, strategy documents  
Level 4 — RESTRICTED: Financial forecasts, M&A plans, legal proceedings

3. AI SYSTEM DATA ACCESS RULES
- AI assistants may access Level 1 and Level 2 data freely
- AI assistants may access Level 3 data only through approved tool functions
- AI assistants must NEVER access Level 4 data
- AI assistants must not store or cache personally identifiable information (PII)
- AI assistants must not reveal individual viewer names, emails, or viewing history
- All AI queries must be logged with user identity and timestamp

4. DATA HANDLING REQUIREMENTS
- All data at rest must be encrypted using AES-256
- Data in transit must use TLS 1.3 or higher
- Database access must use parameterized queries to prevent SQL injection
- API endpoints must require authentication via API keys or OAuth 2.0
- Rate limiting must be enforced on all public-facing endpoints
- Session tokens must expire after 24 hours of inactivity

5. PRIVACY REQUIREMENTS
- User viewing data may only be presented in aggregate (minimum group size: 50)
- Individual user preferences must not be shared without explicit consent
- Marketing data must be anonymized before use in analytics
- Demographic data may be used for aggregate analysis only
- User reviews may be quoted but must be anonymized

6. INCIDENT RESPONSE
- Any data breach must be reported within 4 hours
- Affected users must be notified within 72 hours
- Post-incident review must be completed within 30 days

7. RETENTION AND DELETION
- Viewing activity data retained for 24 months
- Marketing analytics data retained for 36 months
- User account data deleted within 30 days of account closure
- AI training data must be anonymized and aggregated

8. COMPLIANCE
This policy complies with GDPR, CCPA, and PIPL requirements.
Annual audits conducted by independent security firm.
""",

    "Audience_Behavior_Report.pdf": """
AUDIENCE BEHAVIOR ANALYSIS REPORT — Q1 2025

PREPARED BY: Nova Entertainment Analytics Division

1. VIEWING PATTERNS

Peak Viewing Hours:
- Weekdays: 7 PM - 11 PM (65% of daily views)
- Weekends: 2 PM - 12 AM (extended prime time)
- Mobile viewing peaks during commute hours (7-9 AM, 5-7 PM)

Binge Watching Trends:
- 34% of viewers watch 3+ episodes/movies in a single session
- Sci-Fi content has highest binge rate (42%)
- Average session duration: 2.4 hours (up from 2.1 hours in Q4 2024)

2. DEMOGRAPHIC ENGAGEMENT

Age Group Analysis:
- 18-25: Highest engagement on mobile (68% of their views). Prefer Sci-Fi and Action.
  Strong social media activity — 45% share content on social platforms.
- 26-35: Most diverse genre preferences. Highest subscription retention rate (92%).
  Primary audience for Thriller and Drama content.
- 36-45: Highest per-viewer revenue. Prefer Premium tier. Strong interest in 
  Drama and Adventure content. Lower social media sharing (18%).

Gender Distribution:
- Action and Sci-Fi skew 58% male
- Romance and Drama skew 62% female  
- Thriller and Horror show near-equal gender distribution
- Comedy shows no strong gender preference but overall low engagement

3. WHY STELLAR RUN IS TRENDING

Stellar Run's sustained trending status is attributed to multiple factors:
a) Exceptional visual effects that are highly shareable on social media
b) Strong word-of-mouth — viewer satisfaction score of 9.1/10
c) Viral TikTok trend around the movie's signature scene at 1:23:00
d) Influencer marketing campaign achieving 5.1% engagement rate
e) Cross-demographic appeal — strong performance across all age groups
f) Re-watch rate of 2.8x (highest in company history)
g) Active fan community creating user-generated content
h) Strategic marketing push in April increased visibility 300%

4. CONTENT ENGAGEMENT BY GENRE

Genre Completion Rates (% of viewers who finish the content):
- Sci-Fi: 78% (highest)
- Action: 74%
- Thriller: 71%
- Drama: 69%
- Adventure: 66%
- Romance: 63%
- Horror: 58%
- Comedy: 42% (lowest — significant drop-off at 30-minute mark)

Comedy Drop-off Analysis:
Audience research indicates comedy content suffers from:
- Predictable storylines (cited by 45% of drop-offs)
- Outdated humor that doesn't resonate with Gen Z (38%)
- Weak character development compared to other genres (29%)
- Lack of A-list comedy talent in our productions (22%)
- Insufficient marketing creating awareness gap (18%)

5. REGIONAL ENGAGEMENT INSIGHTS

Top Cities by Engagement (views per subscriber):
1. Los Angeles — 8.2 views/subscriber/month
2. Mumbai — 7.8 views/subscriber/month  
3. Seoul — 7.5 views/subscriber/month
4. New York — 7.2 views/subscriber/month
5. Tokyo — 6.9 views/subscriber/month

Fastest Growing Markets:
- Mumbai: +32% YoY
- Seoul: +28% YoY
- São Paulo: +24% YoY
- Istanbul: +22% YoY

6. RECOMMENDATIONS
- Capitalize on Stellar Run momentum with sequel and franchise development
- Address comedy genre issues with talent acquisition and creative overhaul
- Increase APAC market investment — highest growth potential
- Develop mobile-first content strategy for 18-25 demographic
- Implement AI-driven personalized content discovery
"""
}


def generate_pdfs():
    """Generate PDF reports using reportlab."""
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.units import inch
    from reportlab.lib.colors import HexColor
    
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle', parent=styles['Heading1'],
        fontSize=16, spaceAfter=20,
        textColor=HexColor('#1a1a2e')
    )
    heading_style = ParagraphStyle(
        'CustomHeading', parent=styles['Heading2'],
        fontSize=13, spaceAfter=10, spaceBefore=15,
        textColor=HexColor('#16213e')
    )
    body_style = ParagraphStyle(
        'CustomBody', parent=styles['Normal'],
        fontSize=10, spaceAfter=6, leading=14
    )
    
    for filename, content in DOCUMENTS.items():
        filepath = os.path.join(PDF_DIR, filename)
        doc = SimpleDocTemplate(filepath, pagesize=letter,
                                topMargin=0.75*inch, bottomMargin=0.75*inch)
        
        story = []
        lines = content.strip().split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                story.append(Spacer(1, 8))
                continue
            
            # Escape HTML-special characters
            line = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            
            if line.isupper() and len(line) > 10:
                story.append(Paragraph(line, title_style))
            elif line.endswith(':') and len(line) < 60:
                story.append(Paragraph(line, heading_style))
            elif line.startswith(('- ', '* ', '• ')):
                story.append(Paragraph(f"• {line[2:]}", body_style))
            elif line[0].isdigit() and (line[1] == '.' or (len(line) > 1 and line[1] == ')')):
                story.append(Paragraph(line, body_style))
            else:
                story.append(Paragraph(line, body_style))
        
        doc.build(story)
        print(f"Generated PDF: {filepath}")
    
    print(f"\nGenerated {len(DOCUMENTS)} PDF reports in {PDF_DIR}")


def ingest_pdfs_to_chroma():
    """Extract text from PDFs and ingest into ChromaDB."""
    import chromadb
    from PyPDF2 import PdfReader
    
    chroma_dir = os.path.join(os.path.dirname(__file__), "chroma_db")
    os.makedirs(chroma_dir, exist_ok=True)
    
    client = chromadb.PersistentClient(path=chroma_dir)
    
    # Delete existing collection if it exists
    try:
        client.delete_collection("internal_documents")
    except Exception:
        pass
    
    collection = client.create_collection(
        name="internal_documents",
        metadata={"hnsw:space": "cosine"}
    )
    
    all_docs = []
    all_metas = []
    all_ids = []
    
    for filename in os.listdir(PDF_DIR):
        if not filename.endswith('.pdf'):
            continue
        
        filepath = os.path.join(PDF_DIR, filename)
        reader = PdfReader(filepath)
        
        for page_num, page in enumerate(reader.pages):
            text = page.extract_text() or ""
            if not text.strip():
                continue
            
            # Chunk by paragraphs (roughly 500 chars each)
            chunks = []
            current_chunk = ""
            for line in text.split('\n'):
                if len(current_chunk) + len(line) > 500:
                    if current_chunk.strip():
                        chunks.append(current_chunk.strip())
                    current_chunk = line
                else:
                    current_chunk += "\n" + line
            if current_chunk.strip():
                chunks.append(current_chunk.strip())
            
            for chunk_idx, chunk in enumerate(chunks):
                doc_id = f"{filename}_p{page_num}_c{chunk_idx}"
                all_docs.append(chunk)
                all_metas.append({
                    "source": filename,
                    "page": page_num + 1,
                    "chunk": chunk_idx
                })
                all_ids.append(doc_id)
    
    if all_docs:
        # Add in batches
        batch_size = 50
        for i in range(0, len(all_docs), batch_size):
            collection.add(
                documents=all_docs[i:i+batch_size],
                metadatas=all_metas[i:i+batch_size],
                ids=all_ids[i:i+batch_size]
            )
        print(f"Ingested {len(all_docs)} document chunks into ChromaDB")
    else:
        print("No document content found to ingest")


if __name__ == "__main__":
    print("=== Generating PDF Reports ===")
    generate_pdfs()
    print("\n=== Ingesting PDFs into ChromaDB ===")
    ingest_pdfs_to_chroma()
    print("\nDone!")
