"""Look and feel: CSS and the hero banner."""
import streamlit as st

from doodlevibe import config

CSS = """
<style>
.block-container{padding-top:1.4rem;max-width:1250px}
.hero{padding:1.4rem 1.6rem;border-radius:20px;margin-bottom:1rem;
 background:linear-gradient(120deg,#6d4aff 0%,#b04bff 50%,#ff6ba6 100%);color:#fff}
.hero h1{margin:0;font-size:2.1rem;letter-spacing:-.5px}
.hero p{margin:.3rem 0 0;opacity:.92;font-size:1.02rem}
.card{border:1px solid rgba(255,255,255,.10);background:rgba(255,255,255,.04);border-radius:16px;padding:1rem 1.2rem;margin-bottom:.8rem}
.kicker{font-size:.8rem;text-transform:uppercase;letter-spacing:.12em;opacity:.65}
.pred-label{font-size:2.4rem;font-weight:800;line-height:1.1;text-transform:capitalize;
 background:linear-gradient(90deg,#a78bfa,#f472b6);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.pred-conf{opacity:.8;margin-top:.15rem}
.bar-row{display:flex;align-items:center;gap:.6rem;margin:.32rem 0;font-size:.92rem}
.bar-row span{width:34%;text-transform:capitalize;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bar{flex:1;height:9px;border-radius:9px;background:rgba(255,255,255,.1);overflow:hidden}
.bar i{display:block;height:100%;border-radius:9px;background:linear-gradient(90deg,#7c5cff,#ff6ba6)}
.bar-row b{width:3rem;text-align:right}
.placeholder{text-align:center;padding:3rem 1rem;opacity:.75}
.placeholder .big{font-size:3rem}
.challenge{border-radius:14px;padding:.7rem 1rem;margin-bottom:.8rem;background:rgba(255,200,60,.12);border:1px solid rgba(255,200,60,.4)}
div[data-testid="stImage"] img{border-radius:12px}
canvas{border-radius:14px}
</style>
"""


def inject():
    st.markdown(CSS, unsafe_allow_html=True)


def hero():
    st.markdown(f'<div class="hero"><h1>{config.APP_ICON} {config.APP_NAME}</h1>'
                f'<p>{config.TAGLINE} {config.HERO_TEXT}</p></div>', unsafe_allow_html=True)
