"""Page content. Edit here, then run: python3 tools/build.py

Amazon work is described in generic terms only: no internal project, system, partner,
business or marketplace names, and no metrics.
"""

GITHUB = "https://github.com/homeo26"
LINKEDIN = "https://linkedin.com/in/homeo"
CODEFORCES = "https://codeforces.com/profile/homeo"
LEETCODE = "https://leetcode.com/u/homeo/"
EMAIL = "homam.manasra26@gmail.com"

HERO_STATS = [
    ("10M+", 10, "M+", "Customers served by my work"),
    ("100+", 100, "+", "Features & projects shipped"),
    ("3+", 3, "+", "Years building software"),
    ("2nd", 2, "nd", "Of 5,000+ in a coding contest"),
]
ROLE_TITLE = "Software Development Engineer"
TAGLINE = "I deliver software solutions, from backend services to Android, iOS and web apps. At Amazon, I build payment systems."
LOCATION = "Amman, Jordan"

# Logos that circle the portrait.
ORBIT = ["openjdk", "kotlin", "typescript", "react", "python", "springboot", "aws", "android", "cplusplus", "firebase"]

EXPERIENCE = [
    {
        "art": "pay",
        "dates": ("2024-05", "May 2024", None, "Present"),
        "role": "Software Development Engineer",
        "org": "Amazon",
        "where": "Amman, Jordan · Full-time",
        "summary": "Payments engineering across the checkout stack: backend payment services, payment data, "
                   "and the payment UI customers see on web and in the app.",
        "years": {
            "2026": [
                "Built a centralized payment-data system: the SDK, event processors that stay correct under concurrent "
                "writes and duplicate or out-of-order delivery, backfill tooling, dashboards and alarms. Its data feeds "
                "payment-method recommendations at checkout.",
                "Built an internal console for exploring payment data, with an LLM-powered analyzer that summarizes any "
                "record on demand.",
                "Shipped new payment-method patterns on a cross-platform payments UI: an auto-applied method that customers "
                "can't toggle, and bank accounts with SWIFT/BIC capture, each through design review with the platform team.",
                "Built an MCP server that turns change-management authoring into a natural-language workflow for the team.",
            ],
            "2025": [
                "Moved add-a-card and payment-selection experiences onto a new cross-platform payments UI across desktop, "
                "mobile web and the native app.",
                "Added right-to-left (Arabic) support to the platform's web and native widgets.",
                "Designed marketplace-aware card-brand detection for co-branded and local card networks; the platform "
                "adopted the design.",
                "Rolled out contactless NFC card features and wrote the rollout runbooks other marketplaces reuse.",
                "Added local card-network support for central-bank requirements, inline CVV collection, and a logging "
                "migration to CloudWatch.",
            ],
            "2024": [
                "Led an end-to-end security review of a payments application handling critical data, including "
                "cryptography upgrades with an external partner.",
                "Launched card-on-file checkout and risk-based 3DS authentication for new businesses.",
                "Rebuilt customer payment emails on a new notification platform and templating system.",
                "Added new banks to bank-transfer payments, and wrote the team's first consolidated documentation for a "
                "payments area it took over.",
            ],
        },
        "also": "Throughout: on-call for live payment systems, code reviews, and mentoring teammates and interns.",
        "tags": ["openjdk", "kotlin", "typescript", "reactnative", "aws", "dynamodb"],
    },
    {
        "art": "ci",
        "dates": ("2023-07", "Jul 2023", "2024-01", "Jan 2024"),
        "role": "Software Development Engineer Intern",
        "org": "Amazon",
        "where": "Amman, Jordan",
        "summary": "Joined the payments team while finishing my degree, and returned full-time after graduating. "
                   "Worked on CI/CD pipelines, integration testing and operational monitoring on AWS.",
        "tags": ["openjdk", "aws", ("stream", "CI/CD")],
    },
    {
        "art": "phone",
        "dates": ("2020-10", "Oct 2020", "2023-06", "Jun 2023"),
        "role": "Support Engineer",
        "org": "Hi Phone Cooperation",
        "where": "Irbid, Jordan",
        "summary": "Built the accessories inventory database (Python, SQLite) and the company's repair-services website. "
                   "Ran Google and Facebook ad campaigns that raised qualified leads by 20%.",
        "tags": ["python", "sqlite", "html5", "css"],
    },
    {
        "art": "cap",
        "dates": ("2020-10", "Oct 2020", "2024-09", "Sep 2024"),
        "role": "B.Sc. Software Engineering",
        "org": "Jordan University of Science and Technology",
        "where": "Irbid, Jordan",
        "summary": "Member of the JUST Programming Chapter. Delivered competitive programming training to 100+ students.",
        "tags": ["cplusplus", "openjdk", "python", ("tree", "Algorithms")],
    },
]

FOCUS = [
    ("card", "f-pay", "Payments", "Card, bank-transfer, refund and wallet flows. Third-party gateway integrations, 3DS "
     "authentication, local card networks."),
    ("stream", "f-stream", "Event-driven data", "Idempotent, concurrency-safe processing of high-volume event streams, "
     "with ordering and duplicate delivery handled explicitly."),
    ("shield", "f-shield", "Security", "Security reviews, threat modeling and cryptography for money-movement flows."),
    ("devices", "f-devices", "Full-stack & mobile", "Java and TypeScript services, React and React Native frontends, "
     "native Android, infrastructure as code."),
]

FEATURED = {
    "title": "Robou3 Al-Naserah",
    "kicker": "Business platform · Web + iOS + Android",
    "desc": "Online catalog for a packaging-supply business in Amman. An Arabic right-to-left website, a customer app "
            "and an admin app share one Firestore database, with no backend server; Firestore security rules do the "
            "authorization.",
    "points": [
        ("globe", "Website", "Vanilla TypeScript, server-rendered product pages, hosted on Netlify."),
        ("phone", "Customer app", "React Native with Expo: catalog, cart, push notifications, dark mode."),
        ("lock", "Admin app", "Product and category management with drag-to-reorder, plus a notification composer."),
    ],
    "tags": ["typescript", "reactnative", "expo", "firebase", "netlify", "html5"],
    "site": "https://nasrapack.com",
    "fallback": "https://lawazempack.netlify.app",  # used if the custom domain doesn't answer
    "logo": "assets/logo-robou3.webp",
    "desktop": ("assets/shots/nasrapack-desktop.webp", 1200, 750, "Robou3 Al-Naserah website on desktop"),
    "phones": [
        ("assets/shots/nasrapack-phone.webp", 360, 779, "Website on a phone"),
        ("assets/shots/lzapp-home.webp", 360, 802, "Customer app home"),
        ("assets/shots/lzapp-products.webp", 360, 802, "Customer app product list"),
        ("assets/shots/lzadmin-products.webp", 360, 802, "Admin app product management"),
    ],
}

# media: ("art", name) | ("phones", [(src, w, h, alt), ...]) | ("browser", (src, w, h, alt))
PROJECTS = [
    {"repo": "byd-split-launcher", "icon": "assets/icon-bydsplit.webp", "cat": "android", "kicker": "Android · Automotive",
     "desc": "Side-by-side split-screen for BYD DiLink car head units. No root, no laptop, about 16 KB.",
     "tags": ["openjdk", "android", ("devices", "Multi-window")],
     "showcase": {"video": (["assets/clips/splitlauncher.webm", "assets/clips/splitlauncher.mp4"],
                            "assets/clips/splitlauncher-poster.webp", 960, 540,
                            "On an Android 9 emulator: picking Calculator for the left, Clock for the right, then Launch Split opens both side by side"),
                  "url": None,
                  "overlay": ("assets/shots/splitlauncher-picker.webp", 1200, 675, "The picker on an Android 9 emulator: Left and Right cards, Launch Split and the app grid")},
     "media": ("browser", ("assets/shots/splitlauncher-result.webp", 1200, 675,
                           "Launch Split on an Android 9 emulator: Calculator on the left half, Clock on the right"), None)},
    {"repo": "byd-dashvoice", "icon": "assets/icon-dashvoice.webp", "cat": "android", "kicker": "Android · Automotive",
     "desc": "Offline English voice control for the BYD climate system. Vosk speech recognition drives the car's "
             "hardware API directly, with no root and no platform signature.",
     "tags": ["openjdk", "android", ("mic", "Vosk")],
     "showcase": {"video": (["assets/clips/dashvoice.webm", "assets/clips/dashvoice.mp4"],
                            "assets/clips/dashvoice-poster.webp", 960, 540,
                            "DashVoice on an Android 9 emulator: switching the mic-button hook, then scrolling the command reference"),
                  "url": None,
                  "overlay": ("assets/shots/dashvoice-commands.webp", 1200, 675, "What you can say: AC, comfort and temperature commands")},
     "media": ("browser", ("assets/shots/dashvoice-main.webp", 1200, 675,
                           "DashVoice on an Android 9 emulator: microphone and offline speech model ready; the car's climate API is absent off the car"), None)},
    {"repo": "vid-shrink", "icon": "assets/icon-vidshrink.webp", "cat": "android", "kicker": "Android",
     "desc": "Shrinks large videos in place with the phone's hardware HEVC encoder. Verified replacement, idempotent "
             "re-runs, no Gradle, about 66 KB.",
     "tags": ["openjdk", "android", ("film", "MediaCodec")],
     "showcase": {"phones": [("assets/shots/vidshrink-main.webp", 360, 801, "vid-shrink main screen"), ("assets/shots/vidshrink-scan.webp", 360, 801, "vid-shrink scanning for large videos"),
                             ("assets/shots/vidshrink-progress.webp", 360, 801, "vid-shrink encoding progress")]},
     "media": ("phones", [("assets/shots/vidshrink-main.webp", 360, 801, "vid-shrink main screen"),
                          ("assets/shots/vidshrink-scan.webp", 360, 801, "vid-shrink scanning for large videos"),
                          ("assets/shots/vidshrink-progress.webp", 360, 801, "vid-shrink encoding progress")])},
    {"repo": "vac", "glyph": "terminal", "cat": "tools", "kicker": "CLI · PyPI · Homebrew",
     "desc": "Cleans, prunes, archives and repairs AI coding-agent session logs for Kiro CLI and Claude Code, fixing "
             "sessions wedged by oversized payloads.",
     "tags": ["python", "pypi", "homebrew", "githubactions"],
     "showcase": {"video": (["assets/clips/vac-doctor-clean.webm", "assets/clips/vac-doctor-clean.mp4"],
                            "assets/clips/vac-doctor-clean-poster.webp", 960, 358,
                            "vac doctor flags a sample session at risk, the fix it prints removes 21 images, and doctor then finds none"),
                  "url": None,
                  "overlay": ("assets/shots/vac-list.webp", 1200, 502, "vac list: seven sample Kiro CLI and Claude Code sessions with size, images, age and title")},
     "media": ("browser", ("assets/shots/vac-list.webp", 1200, 502,
                           "vac list: seven sample Kiro CLI and Claude Code sessions with size, images, age and title"), None)},
    {"repo": "coup-game", "icon": "assets/icon-coup.webp", "cat": "mobile", "kicker": "iOS · Android",
     "desc": "The bluffing card game Coup, online for 2–6 players with 4-letter room codes, plus offline bots. Arabic "
             "and English, no server.",
     "tags": ["reactnative", "expo", "firebase", "typescript"],
     "showcase": {"phones": [("assets/shots/coup-home.webp", 360, 801, "Coup home screen"), ("assets/shots/coup-lobby.webp", 360, 801, "Coup lobby with a room code"),
                             ("assets/shots/coup-table.webp", 360, 801, "Coup game table"), ("assets/shots/coup-arabic.webp", 360, 801, "Coup in Arabic")]},
     "media": ("phones", [("assets/shots/coup-home.webp", 360, 801, "Coup home screen"),
                          ("assets/shots/coup-table.webp", 360, 801, "Coup game table"),
                          ("assets/shots/coup-arabic.webp", 360, 801, "Coup in Arabic")])},
    {"repo": "roojifeel", "icon": "assets/icon-rooji.webp", "cat": "mobile", "kicker": "iOS · Android",
     "desc": "A private feelings journal built on the feelings wheel. Entries stay on the device.",
     "tags": ["reactnative", "expo", "sqlite", "typescript"],
     "showcase": {"phones": [("assets/shots/rooji-wheel.webp", 360, 780, "Feelings wheel"), ("assets/shots/rooji-home.webp", 360, 780, "Journal home"),
                             ("assets/shots/rooji-stats.webp", 360, 780, "Mood statistics"), ("assets/shots/rooji-log.webp", 360, 780, "Logging a feeling")]},
     "media": ("phones", [("assets/shots/rooji-wheel.webp", 360, 780, "Feelings wheel"),
                          ("assets/shots/rooji-home.webp", 360, 780, "Journal home"),
                          ("assets/shots/rooji-stats.webp", 360, 780, "Mood statistics")])},
    {"repo": "green-branch", "icon": "assets/icon-greenbranch.webp", "cat": "web", "kicker": "Web · Arabic RTL",
     "desc": "Arabic agriculture content platform: categorized guides, a video library that pulls the latest channel "
             "videos automatically, and consultation requests.",
     "tags": ["nextdotjs", "typescript", "tailwindcss", "framer"], "live": "https://greenbranchs.com",
     "fallback": "https://greenbranchs.netlify.app",
     "showcase": {"desktop": ("assets/shots/greenbranch-desktop.webp", 1200, 750, "Green Branch website on desktop"), "url": "greenbranchs.com",
                  "phones": [("assets/shots/greenbranch-phone.webp", 360, 779, "Green Branch home on a phone"),
                             ("assets/shots/greenbranch-articles-phone.webp", 360, 779, "Green Branch articles on a phone"),
                             ("assets/shots/greenbranch-videos-phone.webp", 360, 779, "Green Branch video library on a phone")]},
     "media": ("site", (("assets/shots/greenbranch-desktop.webp", 1200, 750, "Green Branch website on desktop"),
                        ("assets/shots/greenbranch-phone.webp", 360, 779, "Green Branch website on a phone")))},
    {"repo": "mashoora", "glyph": "users", "cat": "web", "kicker": "Web · Legal tech",
     "desc": "Legal consultation platform: paid private chat with lawyers, public legal Q&A, an AI legal chatbot and "
             "provider ratings.",
     "tags": ["springboot", "flask", "postgresql", "firebase"],
     "media": ("browser", ("assets/shots/mashoora-question.webp", 1200, 501,
                           "Mashoora's API returning a sample legal question with a lawyer's answer"), "localhost:8080/api/swagger-ui"),
     "showcase": {"desktop": ("assets/shots/mashoora-question.webp", 1200, 501, "Mashoora's API returning a sample legal question with a lawyer's answer"),
                  "url": "localhost:8080/api/swagger-ui",
                  "overlay": ("assets/shots/mashoora-diagram.webp", 1400, 801, "Mashoora class diagram")}},
    {"repo": "engagement-carpool", "glyph": "car", "cat": "web", "kicker": "Web · Local-first",
     "desc": "Plans event carpools: assign guests to cars, track confirmations, export to PDF. Auto-saves to YAML, no "
             "database.",
     "tags": ["javascript", "yaml", ("pdf", "PDF export")],
     "showcase": {"video": (["assets/clips/carpool-assign.webm", "assets/clips/carpool-assign.mp4"],
                            "assets/clips/carpool-assign-poster.webp", 960, 600,
                            "Adding a sample guest to a car: the seat count and the live counters update as you type"),
                  "url": "localhost:8765",
                  "overlay": ("assets/shots/carpool-pdf.webp", 1200, 848, "The exported PDF: counters and car cards, without the editors")},
     "media": ("browser", ("assets/shots/carpool-seats.webp", 1200, 988,
                           "Live view with sample guests: counters, three cars with their seats and the people groups"), "localhost:8765")},
    {"repo": "bloomberg-data-warehouse-progresssoft", "glyph": "dynamodb", "name": "fx-data-warehouse", "cat": "data", "kicker": "Backend · Data",
     "desc": "FX deals warehouse modeled on Bloomberg's. Validates each row, rejects duplicate imports and persists "
             "without rollback.",
     "tags": ["springboot", "postgresql", "docker"],
     "showcase": {"desktop": ("assets/shots/fx-console.webp", 1200, 572, "FX data warehouse console output"), "url": "github.com/homeo26/fx-data-warehouse",
                  "overlay": ("assets/shots/fx-test1.webp", 900, 548, "FX data warehouse test case")},
     "media": ("browser", ("assets/shots/fx-banner.webp", 1200, 262, "FX data warehouse banner"))},
    {"repo": "Machine-learning-on-online-education-", "glyph": "chart", "name": "grade-prediction", "cat": "data", "kicker": "Machine learning",
     "desc": "Predicts student grades on an online education platform from 20+ features, with cleaning, encoding, "
             "scaling and sampling.",
     "tags": ["python", "pandas", "scikitlearn", "jupyter"],
     "showcase": {"video": (["assets/clips/grades-notebook.webm", "assets/clips/grades-notebook.mp4"],
                            "assets/clips/grades-notebook-poster.webp", 960, 600,
                            "Scrolling the notebook: the survey table, the encoded features, the density plot and the model accuracy"),
                  "url": "Machine_Learning_.ipynb",
                  "overlay": ("assets/shots/grades-density.webp", 1200, 589, "Notebook output: density of the 19 encoded survey features")},
     "media": ("browser", ("assets/shots/grades-density.webp", 1200, 589,
                           "Notebook output: density of the 19 encoded survey features"), "Machine_Learning_.ipynb")},
    {"repo": "levelic-tree-cipher", "glyph": "tree", "cat": "data", "kicker": "Algorithms",
     "desc": "A cipher that encodes text into a perfect tree; the key is the number of children per node.",
     "tags": ["cplusplus", ("tree", "Trees")],
     "showcase": {"desktop": ("assets/shots/ltc-keys.webp", 1200, 673,
                              "The same sample sentence encrypted with keys 2, 3 and 5, each recovered by decryption"), "url": None},
     "media": ("browser", ("assets/shots/ltc-example.webp", 1200, 331,
                           "Compiling the cipher and running its example: plaintext, ciphertext and the recovered text"), None)},
    {"repo": "roji-world", "icon": "assets/icon-rojiworld.webp", "cat": "web", "kicker": "Web · 3D game",
     "desc": "A 3D browser game for two, built with three.js and no build step: an island of weekend stops, a town of "
             "15 places to walk into, 27 minigames, live Amman weather and online play with a room code.",
     "tags": ["threedotjs", "javascript", "firebase", ("devices", "Desktop + phone")],
     "live": "https://homeo26.github.io/roji-world/",
     "showcase": {"video": (["assets/clips/rojiworld-gameplay.webm", "assets/clips/rojiworld-gameplay.mp4"],
                            "assets/clips/rojiworld-gameplay-poster.webp", 960, 646,
                            "Roji World gameplay: walking and a double jump, a kart race, a horse race, driving, football, a ski "
                            "race, a roller coaster, a swim race, bumper cars, a dance and the wardrobe"),
                  "url": "homeo26.github.io/roji-world",
                  "overlay": ("assets/shots/rojiworld-collage.webp", 1200, 567, "Twelve scenes from Roji World: the town, the home and the games")},
     "media": ("browser", ("assets/shots/rojiworld-collage.webp", 1200, 567, "Twelve scenes from Roji World: the town, the home and the games"))},
]

# Order of the auto-advancing project spotlight (Robou3 Al-Naserah is always first).
# Roji World is a side project, so it comes last rather than leading the list.
SPOTLIGHT = ["green-branch", "coup-game", "roojifeel", "vid-shrink", "byd-split-launcher", "byd-dashvoice", "vac", "mashoora",
             "engagement-carpool", "bloomberg-data-warehouse-progresssoft", "Machine-learning-on-online-education-",
             "levelic-tree-cipher", "roji-world"]

FILTERS = [("all", "All"), ("android", "Android"), ("mobile", "Mobile"), ("web", "Web"), ("tools", "Tools"), ("data", "Data")]

SKILLS = [
    ("Languages", ["openjdk", "kotlin", "typescript", "javascript", "python", "cplusplus", "apachegroovy", "ruby", "gnubash"]),
    ("Frontend & Mobile", ["react", "reactnative", "expo", "nextdotjs", "android", "tailwindcss", "framer", "html5", "css"]),
    ("Backend & Data", ["springboot", "nodedotjs", "flask", "postgresql", "mysql", "sqlite", "dynamodb", "firebase", "pandas"]),
    ("Cloud & Tooling", ["aws", "googlecloud", "docker", "kubernetes", "githubactions", "gradle", "git", "github", "linux",
                         "modelcontextprotocol"]),
]
# Resume skills that aren't tools, grouped. Together with SKILLS above they cover the whole resume skills list.
SKILL_TOPICS = [
    ("tree", "Software Design", ["Object-oriented programming", "Data structures", "Algorithms", "Design patterns",
                                 "Software design", "Code optimization", "Problem solving"]),
    ("stream", "Systems & Scale", ["System design", "Distributed systems", "Scalability", "Concurrency", "Multithreading",
                                   "Performance engineering", "Database internals", "Operating systems", "Computer networks"]),
    ("server", "APIs & Delivery", ["RESTful APIs", "SOAP", "Unit testing", "TDD", "CI/CD", "Version control", "Agile"]),
    ("shield", "Data & Security", ["SQL", "NoSQL", "Data analysis", "Machine learning", "AI", "Security", "Secure connections"]),
]

CONTESTS = [
    {"num": "2nd", "count": 2, "suffix": "nd", "of": "of 5,000+", "name": "Amazon internal coding competition",
     "year": "2023", "logo": "trophy", "ahead": 99.96},
    {"num": "5th", "count": 5, "suffix": "th", "of": "overall", "name": "JUST Programming Contest", "year": "2023",
     "logo": "trophy"},
    {"num": "319th", "count": 319, "suffix": "th", "of": "of 6,000+ worldwide", "name": "IEEExtreme 16", "year": "2022",
     "logo": "ieee", "ahead": 94.7},
    {"num": "23rd", "count": 23, "suffix": "rd", "of": "ICPC qualifier", "name": "Jordanian Collegiate Programming Contest",
     "year": "2022", "logo": "trophy"},
    {"num": "Top 20%", "count": 20, "suffix": "%", "prefix": "Top", "of": "of 30,000+, round 2", "name": "Facebook Hacker Cup",
     "year": "2022", "logo": "facebook", "ahead": 80},
    {"num": "100+", "count": 100, "suffix": "+", "of": "students trained", "name": "JUST Programming Chapter",
     "year": "2021–2024", "logo": "cap"},
]

CONTACT_LINE = "I can build the software you need: a website, an iOS or Android app, a desktop app, or the backend behind them."
PLATFORMS = [("globe", "Websites"), ("apple", "iOS"), ("android", "Android"), ("desktop", "Desktop"), ("server", "Backend & cloud")]
