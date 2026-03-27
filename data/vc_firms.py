"""Top VC firms to monitor for commerce, payments, and agentic AI investments."""

VC_FIRMS = [
    # Tier 1 — Global generalist (large enough to back any commerce/payments company)
    {"name": "Sequoia Capital",            "website": "sequoiacap.com",          "blog": "https://www.sequoiacap.com/stories/",              "commerce_focus": False},
    {"name": "Andreessen Horowitz",        "website": "a16z.com",                "blog": "https://a16z.com/",                                "commerce_focus": False},
    {"name": "Accel",                      "website": "accel.com",               "blog": "https://www.accel.com/noteworthy",                 "commerce_focus": False},
    {"name": "General Catalyst",           "website": "generalcatalyst.com",     "blog": "https://www.generalcatalyst.com/perspectives/",    "commerce_focus": False},
    {"name": "Benchmark",                  "website": "benchmark.com",           "blog": None,                                              "commerce_focus": False},
    {"name": "Kleiner Perkins",            "website": "kleinerperkins.com",      "blog": "https://www.kleinerperkins.com/stories/",          "commerce_focus": False},
    {"name": "Lightspeed Venture Partners","website": "lsvp.com",               "blog": "https://lsvp.com/stories/",                       "commerce_focus": False},
    {"name": "Coatue Management",          "website": "coatue.com",              "blog": None,                                              "commerce_focus": False},
    {"name": "Tiger Global Management",    "website": "tigerglobal.com",         "blog": None,                                              "commerce_focus": False},
    {"name": "Insight Partners",           "website": "insightpartners.com",     "blog": "https://www.insightpartners.com/ideas/",           "commerce_focus": True},

    # Commerce and fintech focused
    {"name": "Ribbit Capital",             "website": "ribbitcap.com",           "blog": None,                                              "commerce_focus": True},
    {"name": "QED Investors",              "website": "qedinvestors.com",        "blog": "https://qedinvestors.com/blog/",                   "commerce_focus": True},
    {"name": "Bessemer Venture Partners",  "website": "bvp.com",                 "blog": "https://www.bvp.com/blog/",                       "commerce_focus": True},
    {"name": "Index Ventures",             "website": "indexventures.com",       "blog": "https://www.indexventures.com/perspectives/",      "commerce_focus": True},
    {"name": "Spark Capital",              "website": "sparkcapital.com",        "blog": "https://www.sparkcapital.com/blog",                "commerce_focus": False},
    {"name": "Founders Fund",              "website": "foundersfund.com",        "blog": None,                                              "commerce_focus": False},
    {"name": "GV (Google Ventures)",       "website": "gv.com",                  "blog": "https://www.gv.com/updates/",                     "commerce_focus": False},
    {"name": "Khosla Ventures",            "website": "khoslaventures.com",      "blog": "https://www.khoslaventures.com/khosla-perspective/","commerce_focus": False},
]

VC_NAMES = [f["name"] for f in VC_FIRMS]
COMMERCE_FOCUSED_VCS = [f["name"] for f in VC_FIRMS if f["commerce_focus"]]
