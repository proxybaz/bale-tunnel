"""
Bale Tunnel Configuration
=========================
Edit the values below before running iran_side.py or foreign_side.py.
"""

# ── Bale Bots ────────────────────────────────────────────────────────
# Two distinct bots are required: Bale's getUpdates does NOT return a
# bot's own outgoing messages, so each side must poll a bot that the
# OTHER side sends through. Both bots must be admins in both channels.
IRAN_BOT_TOKEN = "..."
FOREIGN_BOT_TOKEN = "..."

# Channel (or group) chat IDs. Both bots must be admins in both channels.
# Each channel now carries traffic in BOTH directions (forward + reverse);
# routing is done by conn_id inside each TunnelMessage.
UPSTREAM_CHAT_ID = 5941613343    # iran transmits, foreign reads
DOWNSTREAM_CHAT_ID = 5693632721  # foreign transmits, iran reads

BALE_API_BASE = "https://tapi.bale.ai"

# ── Emoji alphabet (256 unique single-codepoint emoji) ─────────────
# 1 byte ↔ 1 emoji. Built from four contiguous Unicode ranges that are
# fully assigned to single-codepoint emoji (no modifiers, no sequences).
ALPHABET = "".join(chr(cp) for cp in (
    list(range(0x1F600, 0x1F650))    # 80  emoticons (faces)
    + list(range(0x1F300, 0x1F321))  # 33  weather & sky
    + list(range(0x1F330, 0x1F380))  # 80  food & plants
    + list(range(0x1F400, 0x1F43F))  # 63  animals
))

# ── Tunnel tuning ────────────────────────────────────────────────────
# Max raw bytes per Bale message. With the 1-byte-per-emoji codec, the
# encoded payload is CHUNK_SIZE chars; plus a ~22-char header must fit
# in Bale's 4096-char message limit.
CHUNK_SIZE = 3500

# SOCKS5 proxy listen address (Iran side)
SOCKS_HOST = "127.0.0.1"
SOCKS_PORT = 1080

# Long-poll timeout for getUpdates (seconds)
POLL_TIMEOUT = 30

# Seconds to wait between send retries on transient errors
RETRY_DELAY = 1.0
MAX_RETRIES = 5
