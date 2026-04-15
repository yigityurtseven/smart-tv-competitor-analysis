import pandas as pd

df = pd.read_csv('cowatching_issues_raw.csv')

# Category Definition (UI, UX, Tech)
ui_keys = ['ui', 'button', 'layout', 'design', 'interface', 'full screen', 'padding', 'icon', 'screen', 'visual', 'display', 'graphics', 'resolution', 'theme', 'animation']
ux_keys = ['ux', 'scroll', 'navigation', 'step', 'process', 'easy', 'hard', 'confusing', 'flow', 'usability', 'difficult', 'control', 'feature', 'option', 'back button', 'complicated', 'user-friendly', 'intuitive']
tech_keys = ['sync', 'lag', 'buffer', 'crash', 'login', 'account', 'error', 'netflix', 'connection', 'quality']

def categorize(text):
    text = str(text).lower()
    if any(k in text for k in ui_keys): return 'UI'
    if any(k in text for k in ux_keys): return 'UX'
    if any(k in text for k in tech_keys): return 'Technical'
    return 'Other'

df['category'] = df['content'].apply(categorize)

# Analysis Report
for app in df['app_name'].unique():
    print(f"\n{app.upper()} Analysis")
    for cat in ['UI', 'UX', 'Technical']:
        # Get top 5 most liked reviews
        top_5 = df[(df['app_name'] == app) & (df['category'] == cat)].sort_values(by='thumbsUpCount', ascending=False).head(5)
        print(f"\n--- {cat} ---")
        for i, row in enumerate(top_5.itertuples(), 1):
            print(f"{i}. [{row.thumbsUpCount} Thumbs Up]: {row.content}")