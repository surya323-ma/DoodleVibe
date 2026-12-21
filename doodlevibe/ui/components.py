"""Reusable result widgets."""
import html
import time

import numpy as np
import streamlit as st

from doodlevibe import config
from doodlevibe.services import claude
from doodlevibe.ui import cache
from doodlevibe.utils import png_bytes


def placeholder(text, emoji="✏️"):
    st.markdown(f'<div class="card placeholder"><div class="big">{emoji}</div>{text}</div>',
                unsafe_allow_html=True)


def render_summary(r, prefix, settings, original=None):
    ss = st.session_state
    best, p = r["top"][0]
    st.markdown(f'<div class="card"><div class="kicker">I think it is</div>'
                f'<div class="pred-label">{html.escape(best)}</div>'
                f'<div class="pred-conf">{p:.0%} confident</div></div>', unsafe_allow_html=True)
    rows = "".join(f'<div class="bar-row"><span>{html.escape(l)}</span>'
                   f'<div class="bar"><i style="width:{q * 100:.1f}%"></i></div><b>{q:.0%}</b></div>'
                   for l, q in r["top"])
    st.markdown(f'<div class="card">{rows}</div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown("#### 📝 What I see")
        st.markdown(r["text"])
        key = (prefix, best, r["n"], round(float(r["emb"][:8].sum()), 4))
        if settings.api_key:
            if st.button("🧠 Ask Claude for a richer description", key=f"{prefix}_claude"):
                with st.spinner("Claude is looking at your drawing…"):
                    try:
                        ss.claude[key] = claude.claude_describe(png_bytes(r["prep"].image), best, settings.api_key)
                    except Exception as e:
                        ss.claude[key] = f"⚠️ Claude request failed: {e}"
            if key in ss.claude:
                st.info(ss.claude[key])
    c1, c2 = st.columns(2)
    if c1.button("💾 Save to history", key=f"{prefix}_save", use_container_width=True):
        ss.history.insert(0, {"png": png_bytes(r["prep"].image), "label": best, "p": p,
                              "t": time.strftime("%H:%M:%S")})
        ss.history = ss.history[:config.HISTORY_LIMIT]
        st.toast("Saved to history")
    if original is not None:
        c2.download_button("⬇️ Download PNG", png_bytes(original), f"drawing_{best.replace(' ', '_')}.png",
                           "image/png", key=f"{prefix}_dl", use_container_width=True)


def render_explore(r, prefix, settings):
    st.markdown("### 🔎 Explore")
    t1, t2, t3 = st.tabs(["🎨 Similar doodles", "📷 Real-world look-alikes", "📖 About"])
    names = [l for l, _ in r["top"]]
    with t1:
        pick = st.selectbox("Compare your drawing with", names, key=f"{prefix}_pick")
        imgs, embs = cache.doodle_bank(pick, config.QUICKDRAW_FETCH, cache.load_rec())
        if not imgs:
            st.info("No Quick, Draw! doodles for this word (it is outside the 345 doodle categories, or you are offline).")
        else:
            sims = embs @ r["emb"]
            order = np.argsort(-sims)[:settings.n_similar]
            for start in range(0, len(order), 6):
                cols = st.columns(6)
                for col, i in zip(cols, order[start:start + 6]):
                    col.image(imgs[i], caption=f"{sims[i]:.0%} match", use_column_width=True)
            st.caption("Doodles from Google's Quick, Draw! dataset (CC BY 4.0), ranked by visual similarity to yours.")
    with t2:
        if not settings.show_photos:
            st.info("Turn on “Real-world photos” in the sidebar.")
        else:
            photos = cache.cached_photos(names[0], config.PHOTO_COUNT)
            if not photos:
                st.info("No photos available right now (offline or rate-limited).")
            for start in range(0, len(photos), 3):
                cols = st.columns(3)
                for col, ph in zip(cols, photos[start:start + 3]):
                    col.image(ph["thumb"], use_column_width=True)
                    col.caption(f"[{ph['title'][:40]}]({ph['link']}) · {ph['by']} · {ph['license']}")
    with t3:
        w = r["wiki"]
        if w.get("extract"):
            a, b = st.columns([1, 3])
            if w.get("thumbnail"):
                a.image(w["thumbnail"], use_column_width=True)
            b.markdown(f"**{names[0].title()}**\n\n{w['extract']}")
            if w.get("url"):
                b.markdown(f"[Read more on Wikipedia]({w['url']})")
        else:
            st.info("No encyclopedia entry found.")
