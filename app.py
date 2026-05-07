import streamlit as st
import pickle
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(
    page_title="Lenny's Podcast — Topic Explorer",
    page_icon="🎙️",
    layout="wide"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        color: #e8e8e4;
    }
    h1, h2, h3 {
        font-family: 'DM Serif Display', serif;
        font-weight: 400;
        color: #f0ede8;
    }

    /* Dark backgrounds */
    .stApp { background-color: #1c1c1c; }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1100px;
        background-color: #1c1c1c;
    }
    section[data-testid="stSidebar"] {
        background-color: #242424 !important;
        border-right: 1px solid #2e2e2e !important;
    }
    section[data-testid="stSidebar"] > div {
        background-color: #242424 !important;
    }

    /* Typography */
    .section-header {
        font-family: 'DM Serif Display', serif;
        font-size: 1.25rem;
        color: #f0ede8;
        margin-bottom: 0.15rem;
        margin-top: 0;
    }
    .section-sub {
        font-size: 13px;
        color: #666;
        margin-bottom: 1rem;
    }
    .meta-line {
        font-size: 13px;
        color: #999;
        line-height: 1.9;
    }
    .meta-line a, .meta-line a:visited {
        color: #7ab8e8 !important;
        text-decoration: none;
    }
    .meta-line a:hover { color: #a8d0f0 !important; }
    .axis-note {
        font-size: 11px;
        color: #555;
        margin-top: 6px;
        line-height: 1.6;
    }

    /* About section — inline, no accordion */
    .about-block {
        font-size: 13px;
        color: #888;
        line-height: 1.85;
        margin-bottom: 2rem;
    }
    .about-block strong { color: #bbb; font-weight: 500; }
    .about-block p { margin: 0 0 0.75rem; }

    /* Watch links */
    .watch-link {
        color: #7ab8e8 !important;
        text-decoration: none;
        font-weight: 500;
        font-size: 12px;
    }
    .watch-link:hover { color: #a8d0f0 !important; }

    /* Sidebar label */
    .sidebar-label {
        font-size: 11px;
        font-weight: 500;
        color: #555;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        margin-bottom: 10px;
        display: block;
    }
    .sidebar-hint {
        font-size: 11px;
        color: #444;
        margin-bottom: 14px;
        line-height: 1.5;
    }

    /* ── SIDEBAR BUTTONS — stable, no jump ── */
    section[data-testid="stSidebar"] div[data-testid="stButton"] {
        margin-bottom: 3px;
    }
    section[data-testid="stSidebar"] div[data-testid="stButton"] > button {
        /* Size — fixed so active state never changes height */
        display: block !important;
        width: 100% !important;
        box-sizing: border-box !important;
        min-height: 40px !important;
        height: 40px !important;
        padding: 0 12px !important;
        margin: 0 !important;
        border-radius: 6px !important;

        /* Typography */
        font-family: 'DM Sans', sans-serif !important;
        font-size: 12px !important;
        font-weight: 400 !important;
        line-height: 40px !important;
        white-space: nowrap !important;
        overflow: hidden !important;
        text-overflow: ellipsis !important;
        text-align: left !important;

        /* Default ghost */
        background-color: transparent !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
        color: rgba(255,255,255,0.55) !important;

        /* No transform ever */
        transform: none !important;
        box-shadow: none !important;
        transition: background-color 0.1s ease, border-color 0.1s ease, color 0.1s ease !important;
    }
    section[data-testid="stSidebar"] div[data-testid="stButton"] > button:hover {
        background-color: rgba(255,255,255,0.04) !important;
        border-color: rgba(255,255,255,0.35) !important;
        color: rgba(255,255,255,0.75) !important;
        transform: none !important;
        box-shadow: none !important;
    }
    section[data-testid="stSidebar"] div[data-testid="stButton"] > button:focus,
    section[data-testid="stSidebar"] div[data-testid="stButton"] > button:active {
        transform: none !important;
        box-shadow: none !important;
        outline: none !important;
    }

    /* ── MAIN AREA BUTTONS ── */
    .block-container div[data-testid="stButton"] > button {
        background-color: transparent !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
        color: rgba(255,255,255,0.5) !important;
        border-radius: 6px !important;
        font-size: 12px !important;
        font-family: 'DM Sans', sans-serif !important;
        transform: none !important;
        box-shadow: none !important;
        transition: background-color 0.1s, color 0.1s, border-color 0.1s !important;
    }
    .block-container div[data-testid="stButton"] > button:hover {
        background-color: rgba(255,255,255,0.04) !important;
        border-color: rgba(255,255,255,0.35) !important;
        color: rgba(255,255,255,0.75) !important;
        transform: none !important;
        box-shadow: none !important;
    }
    .block-container div[data-testid="stButton"] > button:focus,
    .block-container div[data-testid="stButton"] > button:active {
        transform: none !important;
        box-shadow: none !important;
        outline: none !important;
    }

    /* ── EPISODE TABLE ── */
    .ep-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 13px;
        background: transparent;
    }
    .ep-table th {
        text-align: left;
        padding: 9px 12px;
        font-weight: 500;
        color: #555;
        border-bottom: 1px solid #2e2e2e;
        font-size: 11px;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        white-space: nowrap;
        background: transparent;
    }
    .ep-table td {
        padding: 10px 12px;
        border-bottom: 1px solid #2e2e2e;
        vertical-align: top;
        color: #e0e0dc;
        font-size: 13px;
        line-height: 1.4;
        background: transparent;
    }
    .ep-table tr:last-child td { border-bottom: none; }
    .ep-table tbody tr:hover td { background-color: #252525 !important; }
    .ep-table a {
        color: #e0e0dc !important;
        text-decoration: none;
    }
    .ep-table a:hover { color: #fff !important; }
    .ep-table .col-title { width: 38%; }
    .ep-table .col-guest { width: 14%; }
    .ep-table .col-topic { width: 18%; }
    .ep-table .col-date  { width: 10%; }
    .ep-table .col-dur   { width: 9%;  }
    .ep-table .col-yt    { width: 7%;  }
</style>
""", unsafe_allow_html=True)

# ── Load data ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    with open('lennys_processed.pkl', 'rb') as f:
        return pickle.load(f)

data  = load_data()
df    = data['df'].copy()
emb2d = data['embeddings_2d']

df['x']            = emb2d[:, 0]
df['y']            = emb2d[:, 1]
df['publish_date'] = pd.to_datetime(df['publish_date'], errors='coerce')
df['date_str']     = df['publish_date'].dt.strftime('%b %Y').fillna('Unknown')

def clean_title(row):
    t = row['title'] if pd.notna(row['title']) else row['guest_clean']
    return t.split(' | ')[0] if ' | ' in t else t

df['display_title'] = df.apply(clean_title, axis=1)
all_topics = sorted(df['topic'].unique())

# Brighter, more distinct colors
COLORS = {
    'AI & Engineering':              '#FF5F5F',   # bright red
    'Design & Product Culture':      '#C084FC',   # bright purple
    'Marketplace & Creator Economy': '#4ADE80',   # bright green
    'Personal Growth & Mindset':     '#60A5FA',   # bright blue
    'Product Operations':            '#FF9F43',   # bright orange
    'Product-Led Growth':            '#FBBF24',   # amber
    'Startups & Founders':           '#2DD4BF',   # teal
}

# ── Session state ─────────────────────────────────────────────────────────────
for key, val in [
    ('selected_topics', []),
    ('show_all_episodes', False),
    ('sort_col', 'publish_date'),
    ('sort_asc', False),
]:
    if key not in st.session_state:
        st.session_state[key] = val

def toggle_topic(t):
    lst = st.session_state.selected_topics
    if t in lst: lst.remove(t)
    else: lst.append(t)

selected    = st.session_state.selected_topics
filtered_df = df[df['topic'].isin(selected)] if selected else df

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<span class="sidebar-label">Topics</span>', unsafe_allow_html=True)
    st.markdown('<span class="sidebar-hint">Toggle one or more</span>', unsafe_allow_html=True)

    for topic in all_topics:
        color  = COLORS.get(topic, '#888')
        is_sel = topic in selected
        key    = f"sb_{topic.replace(' ','_').replace('&','and')}"

        # Inject active style — same border+text color, no size change
        if is_sel:
            st.markdown(f"""
            <style>
            div[data-testid="stSidebar"] div[data-testid="stButton"]:has(button) button[data-testid*="{key}"],
            div[data-testid="stSidebar"] div[data-testid="stButton"] > button[title="{topic}"] {{
                border-color: {color} !important;
                color: {color} !important;
                background-color: {color}18 !important;
            }}
            </style>""", unsafe_allow_html=True)

        prefix = "● " if is_sel else "○ "
        if st.button(f"{prefix}{topic}", key=key, use_container_width=True):
            toggle_topic(topic)
            st.session_state.show_all_episodes = False
            st.rerun()

    if selected:
        st.markdown('<div style="margin-top:8px;"></div>', unsafe_allow_html=True)
        if st.button("✕  Clear all", key="clear_all", use_container_width=True):
            st.session_state.selected_topics   = []
            st.session_state.show_all_episodes = False
            st.rerun()

    st.markdown(
        '<div style="margin-top:2rem; font-size:11px; color:#3a3a3a;">264 episodes · 7 topics</div>',
        unsafe_allow_html=True
    )

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("# Lenny's Podcast — Topic Explorer")
st.markdown("""
<div class="meta-line">
A machine learning project clustering <strong>264 episodes</strong> into
<strong>7 topic groups</strong> using SBERT sentence embeddings and K-means.
Transcript data from the
<a href="https://github.com/ChatPRD/lennys-podcast-transcripts" target="_blank">open transcript database</a>
compiled from Lenny Rachitsky's interviews.
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='margin-bottom:2rem;'></div>", unsafe_allow_html=True)

# ── About — inline, no accordion ─────────────────────────────────────────────
st.markdown('<div class="section-header">About this project</div>', unsafe_allow_html=True)
st.markdown("""
<div class="about-block">
<p><strong>Purpose</strong><br>
Lenny's Podcast covers hundreds of conversations across product, growth, leadership and mindset.
This explorer makes that archive navigable — find episodes by theme, discover conversations you missed,
and understand how topics relate to each other.</p>

<p><strong>Methods</strong><br>
Transcripts were cleaned and embedded using <strong>SBERT</strong> (Sentence-BERT), a model that understands
meaning rather than just word counts. Unlike simpler approaches like TF-IDF, SBERT knows that
"growth" and "scaling" are related — producing richer, more meaningful topic groupings.
The 384-dimensional vectors were clustered with <strong>K-means</strong> (K=7, chosen via the elbow method).
<strong>PCA</strong> reduces the vectors to 2D for the episode map — actual clustering runs on the full data.</p>
</div>
""", unsafe_allow_html=True)

# ── Episode map ───────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">Episode map</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">Each dot is one episode. Similar episodes cluster together. '
    'Use the sidebar to highlight topics.</div>',
    unsafe_allow_html=True
)

fig_scatter = go.Figure()
for topic in all_topics:
    tdf    = df[df['topic'] == topic]
    active = not selected or topic in selected
    color  = COLORS.get(topic, '#888')

    fig_scatter.add_trace(go.Scatter(
        x=tdf['x'], y=tdf['y'],
        mode='markers', name=topic,
        marker=dict(
            size=8 if active else 6,
            color=color,
            opacity=0.85 if active else 0.07,
            line=dict(width=0.5, color='rgba(255,255,255,0.1)')
        ),
        hovertemplate=(
            "<b>%{customdata[0]}</b><br>"
            "%{customdata[1]}<br>"
            "<span style='color:#888'>%{customdata[2]} · %{customdata[3]}</span>"
            "<extra></extra>"
        ),
        customdata=tdf[['guest_clean','topic','date_str','duration']].values
    ))

fig_scatter.update_layout(
    height=480,
    margin=dict(l=10, r=10, t=10, b=10),
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='#141820',
    legend=dict(
        orientation='h', yanchor='bottom', y=-0.22, xanchor='left', x=0,
        font=dict(size=11, color='#555'), bgcolor='rgba(0,0,0,0)'
    ),
    xaxis=dict(
        showgrid=True, gridcolor='rgba(255,255,255,0.03)',
        zeroline=True, zerolinecolor='rgba(255,255,255,0.07)',
        tickfont=dict(size=10, color='#444'),
        title=dict(text='PC1 — primary topic axis', font=dict(size=11, color='#555')),
        fixedrange=True,
    ),
    yaxis=dict(
        showgrid=True, gridcolor='rgba(255,255,255,0.03)',
        zeroline=True, zerolinecolor='rgba(255,255,255,0.07)',
        tickfont=dict(size=10, color='#444'),
        title=dict(text='PC2 — secondary topic axis', font=dict(size=11, color='#555')),
        fixedrange=True,
    ),
    dragmode=False,
)

st.plotly_chart(fig_scatter, use_container_width=True, config={'displayModeBar': False})

st.markdown("""
<div class="axis-note">
<strong>Reading the axes:</strong> PC1 and PC2 are the two strongest patterns found across all transcripts,
via PCA (Principal Component Analysis). The numeric scale has no direct meaning —
what matters is relative distance. Episodes near each other share similar vocabulary and themes.
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='margin-bottom:2.5rem;'></div>", unsafe_allow_html=True)

# ── Topic distribution ────────────────────────────────────────────────────────
st.markdown('<div class="section-header">Topic distribution</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">Click a bar to toggle a topic filter.</div>',
    unsafe_allow_html=True
)

tc = df.groupby('topic').size().reset_index(name='count').sort_values('count', ascending=False)
tc['color']   = tc['topic'].map(COLORS)
tc['opacity'] = tc['topic'].apply(lambda t: 1.0 if (not selected or t in selected) else 0.15)

fig_bar = go.Figure(go.Bar(
    x=tc['topic'], y=tc['count'],
    marker=dict(color=tc['color'], opacity=tc['opacity'], line=dict(width=0)),
    text=tc['count'], textposition='outside',
    textfont=dict(size=12, color='#555'),
    hoverinfo='skip',
))
fig_bar.update_layout(
    height=240,
    margin=dict(l=0, r=0, t=20, b=60),
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    xaxis=dict(showgrid=False, zeroline=False,
               tickfont=dict(size=11, color='#555'), tickangle=-20, fixedrange=True),
    yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, fixedrange=True),
    bargap=0.35, dragmode=False, hoverdistance=0,
)

clicked = st.plotly_chart(fig_bar, use_container_width=True, on_select='rerun',
                           key='bar_chart', config={'displayModeBar': False})
if clicked and clicked.get('selection') and clicked['selection'].get('points'):
    pt = clicked['selection']['points'][0].get('x')
    if pt:
        toggle_topic(pt)
        st.session_state.show_all_episodes = False
        st.rerun()

st.markdown("<div style='margin-bottom:2.5rem;'></div>", unsafe_allow_html=True)

# ── Episode table ─────────────────────────────────────────────────────────────
topic_label = ', '.join(selected) if selected else 'all topics'
st.markdown('<div class="section-header">Episodes</div>', unsafe_allow_html=True)
st.markdown(
    f'<div class="section-sub">{len(filtered_df)} episodes · {topic_label}</div>',
    unsafe_allow_html=True
)

# Sort controls
sort_options = {
    'Title':    ('display_title', True),
    'Guest':    ('guest_clean',   True),
    'Topic':    ('topic',         True),
    'Date':     ('publish_date',  False),
    'Duration': ('duration',      True),
}

sort_cols = st.columns([2] + [1]*len(sort_options))
with sort_cols[0]:
    st.markdown('<div style="font-size:12px; color:#444; padding-top:7px;">Sort by</div>', unsafe_allow_html=True)

for i, (label, (col, default_asc)) in enumerate(sort_options.items()):
    with sort_cols[i + 1]:
        is_active = st.session_state.sort_col == col
        arrow     = " ↑" if (is_active and st.session_state.sort_asc) else " ↓"
        btn_label = f"{label}{arrow}" if is_active else label
        if st.button(btn_label, key=f"sort_{col}", use_container_width=True):
            if st.session_state.sort_col == col:
                st.session_state.sort_asc = not st.session_state.sort_asc
            else:
                st.session_state.sort_col = col
                st.session_state.sort_asc = default_asc
            st.session_state.show_all_episodes = False
            st.rerun()

browser_df = (filtered_df
    .sort_values(st.session_state.sort_col, ascending=st.session_state.sort_asc, na_position='last')
    .reset_index(drop=True))

show_all   = st.session_state.show_all_episodes
display_df = browser_df if show_all else browser_df.head(10)

rows_html = ""
for _, row in display_df.iterrows():
    url     = row.get('youtube_url', '')
    has_url = pd.notna(url) and str(url).strip() != ''
    title   = row['display_title']
    color   = COLORS.get(row['topic'], '#888')

    t_cell     = (f'<a href="{url}" target="_blank">{title}</a>'
                  if has_url else f'<span>{title}</span>')
    topic_cell = (f'<span style="color:{color}; font-size:10px; vertical-align:middle;">●</span> '
                  f'<span style="color:#bbb;">{row["topic"]}</span>')
    yt_cell    = (f'<a href="{url}" target="_blank" class="watch-link">▶ Watch</a>'
                  if has_url else '<span style="color:#333;">—</span>')
    duration   = row['duration'] if pd.notna(row['duration']) else '—'

    rows_html += f"""
  <tr>
    <td class="col-title">{t_cell}</td>
    <td class="col-guest"><span style="color:#bbb;">{row['guest_clean']}</span></td>
    <td class="col-topic">{topic_cell}</td>
    <td class="col-date"><span style="color:#666;">{row['date_str']}</span></td>
    <td class="col-dur"><span style="color:#666;">{duration}</span></td>
    <td class="col-yt">{yt_cell}</td>
  </tr>"""

st.markdown(f"""
<table class="ep-table">
<thead>
  <tr>
    <th class="col-title">Title</th>
    <th class="col-guest">Guest</th>
    <th class="col-topic">Topic</th>
    <th class="col-date">Date</th>
    <th class="col-dur">Duration</th>
    <th class="col-yt">Link</th>
  </tr>
</thead>
<tbody>{rows_html}</tbody>
</table>
""", unsafe_allow_html=True)

st.markdown("<div style='margin-top:14px;'></div>", unsafe_allow_html=True)

if not show_all and len(browser_df) > 10:
    if st.button(f"Show all {len(browser_df)} episodes ↓", key="show_more"):
        st.session_state.show_all_episodes = True
        st.rerun()
elif show_all and len(browser_df) > 10:
    if st.button("Show less ↑", key="show_less"):
        st.session_state.show_all_episodes = False
        st.rerun()

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("<div style='margin-top:3rem;'></div>", unsafe_allow_html=True)
st.markdown(
    '<div style="text-align:center; color:#333; font-size:11px;">'
    'Built with SBERT + K-means · '
    'Data: <a href="https://github.com/ChatPRD/lennys-podcast-transcripts" '
    'target="_blank" style="color:#444;">ChatPRD open transcripts</a> · '
    '<a href="https://www.lennysnewsletter.com/podcast" target="_blank" style="color:#444;">Lenny\'s Podcast</a>'
    '</div>',
    unsafe_allow_html=True
)