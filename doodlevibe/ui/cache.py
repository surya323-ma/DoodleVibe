"""Cached heavy resources and network lookups."""
import numpy as np
import streamlit as st

from doodlevibe import config
from doodlevibe.core import recognizer
from doodlevibe.services import openverse, quickdraw, wikipedia


@st.cache_resource(show_spinner="Loading the CLIP vision model (first run downloads ~600 MB)…")
def load_rec():
    return recognizer.Recognizer()


@st.cache_data(show_spinner=False, ttl=config.CACHE_TTL)
def doodle_bank(label, n, _rec):
    imgs = quickdraw.fetch_quickdraw(label, n)
    return imgs, (_rec.embed_images(imgs) if imgs else np.zeros((0, 1)))


@st.cache_data(show_spinner=False, ttl=config.CACHE_TTL)
def cached_wiki(label):
    return wikipedia.wiki_info(label)


@st.cache_data(show_spinner=False, ttl=config.CACHE_TTL)
def cached_photos(label, n):
    return openverse.openverse_photos(label, n)
