import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Read CSV
df = pd.read_csv('cowatching_issues_raw.csv')

# 2. UX and Technical Keyword Groups
ux_keys = ['ui', 'ux', 'button', 'sidebar', 'chat', 'full screen', 'layout', 'design', 'interface', 'scroll', 'click', 'size', 'navigation', 'control', 'padding']
tech_keys = ['sync', 'lag', 'buffer', 'crash', 'login', 'account', 'error', 'netflix', 'connection', 'loading']

def detail_categorize(text):
    text = str(text).lower()
    is_ux = any(k in text for k in ux_keys)
    is_tech = any(k in text for k in tech_keys)
    if is_ux and is_tech: return 'Mixed (UX & Tech)'
    if is_ux: return 'UX/UI Issue'
    if is_tech: return 'Technical Issue'
    return 'Other/General'

df['detailed_category'] = df['content'].apply(detail_categorize)

# 3. Separate Analysis Loop for Each App
for app in df['app_name'].unique():
    app_df = df[df['app_name'] == app]
    
    # GRAPH A: Star Distribution
    plt.figure(figsize=(8, 5))
    sns.countplot(x='score', data=app_df, palette='Reds_r')
    plt.title(f'{app}: Rating Dist. (1-3 Star)')
    plt.savefig(f'{app.lower()}_stars.png')
    
    # GRAPH B: Issue Categories
    plt.figure(figsize=(9, 5))
    sns.countplot(y='detailed_category', data=app_df, palette='magma', 
                  order=['Technical Issue', 'UX/UI Issue', 'Mixed (UX & Tech)', 'Other/General'])
    plt.title(f'{app}: Issue Categories')
    plt.tight_layout()
    plt.savefig(f'{app.lower()}_issues.png')
    
    # TERMINAL REPORT
    print(f"\n{'='*30}\n{app.upper()} ANALYSIS REPORT\n{'='*30}")
    print(f"Total Analyzed Reviews: {len(app_df)}")
    print("\n[UX/UI FOCUSED USER REVIEWS]:")
    
    # Most liked UX reviews
    ux_examples = app_df[app_df['detailed_category'].str.contains('UX')].sort_values('thumbsUpCount', ascending=False).head(2)
    for i, row in enumerate(ux_examples.itertuples(), 1):
        print(f"{i}. Thumbs Up: {row.thumbsUpCount} | Review: {row.content[:200]}...")

print("\nAnalysis completed. Graph files (.png) have been created.")