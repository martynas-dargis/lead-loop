"""First net: regular expressions.

A post is a lead when it asks for help (NEED) with something we build (TOPIC)
and does not read like someone selling their own services (OFFER).
SKIP holds requests we never take, whatever the wording.

Every pattern here started as a missed post or a false hit, and each of those
posts is kept as a case in tests/test_rules.py.
"""
import re

NEED = re.compile(
    r"looking for|i need|we need|need (a|an|someone|somebody|help)|anyone (who )?can|"
    r"can (anyone|someone|somebody)|who can|recommend (a|an|someone)|"
    # Lithuanian
    r"ieškau|ieškome|ieškom|reikalingas|reikalinga|kas galėtų|gal kas nors|norėčiau padaryti",
    re.I,
)

TOPIC = re.compile(
    r"website|web ?site|web ?design|web ?develop|landing page|online ?shop|webshop|e-?commerce|"
    r"shopify|wordpress|woocommerce|elementor|webflow|squarespace|"
    r"\bapp\b|android|iphone|automation|chat ?bot|integration|\bapi\b|\bcrm\b|zapier|n8n|"
    # Lithuanian
    r"svetain|tinklalap|internet\w* puslap|el\.? ?parduotuv|e-?parduotuv|programėl|automatiz|integracij",
    re.I,
)

OFFER = re.compile(
    r"i will build|i'?ll build|i build|i create|i design|i offer|we offer|we build|"
    r"my services|our services|dm me|hire me|contact me|i can help you|portfolio|"
    r"does anyone need a website|"
    # Lithuanian
    r"siūlau|siūlome|kuriu svetain|kuriame svetain|sukursiu|teikiame|mūsų darbai",
    re.I,
)

SKIP = re.compile(
    r"safe ?exam ?browser|lockdown browser|respondus|proctor|exam (bypass|hack|cheat)",
    re.I,
)


def regex_verdict(text):
    """True if the post looks like someone hiring, False otherwise."""
    if SKIP.search(text) or OFFER.search(text):
        return False
    return bool(NEED.search(text) and TOPIC.search(text))
