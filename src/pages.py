"""Core pages: home, corporate cluster, private, brand activations, events, partnerships, about, contact."""
from lib import *

ORG = {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org", "name": "Sauna Addict",
       "url": SITE + "/", "email": EMAIL, "telephone": PHONE_TEL, "areaServed": "Copenhagen",
       "sameAs": ["https://www.instagram.com/sauna.addict/", "https://www.youtube.com/@Certifiedsaunaaddict",
                  "https://dk.pinterest.com/infosaunaaddict/"]}


def service(name, path, desc):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
            "url": SITE + path, "provider": {"@id": SITE + "/#org"},
            "areaServed": {"@type": "City", "name": "Copenhagen"}}


def crumbs(*items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}


INCLUDED = [
    ("Direct access to cold water", "Sea dips, cold water immersion or cold plunge facilities at every venue."),
    ("Exceptional sauna masters", "Guided sessions focused on atmosphere, presence, aromatherapy and heat."),
    ("Premium facilities", "Changing rooms, showers, relaxation areas and comfortable spaces for recovery."),
    ("Warmth before and after", "Time to slow down with refreshments, tea or recovery-focused moments."),
]

CORP_JOURNAL = [
    ("Sauna team building", "Why sauna creates better team connections.", "/team-building-sauna-copenhagen", "teambuilding"),
    ("Employee wellbeing", "Why more companies offer sauna as an employee benefit.", "/employee-wellbeing", "wellbeing"),
    ("Executive wellness", "Why leaders need recovery too.", "/executive-wellness-copenhagen", "executive"),
]


def home():
    body = hero("Bringing people together through heat.",
                "Book a guided gus at Copenhagen's most unique saunas, usually reserved for members and hotel guests. The best gus masters, on the day and time that suits you.",
                "hero-swim", "Guest raising her arms during a sea dip after saunagus in Copenhagen",
                [("Book a gus", "#contact"), ("Corporate wellness", "/corporate-sauna-copenhagen")])
    body += '''<section class="strip pad" aria-label="Why Sauna Addict"><div class="wrap band tight">
<div><b>Exclusive saunas.</b><span>Access to unique Copenhagen saunas that normally require a membership or a hotel stay.</span></div>
<div><b>The best gus masters.</b><span>Guaranteed quality, and the same gus master every time if you wish.</span></div>
<div><b>Your day, your time.</b><span>Book freely on the day and time that suits you, near you or at a partner sauna.</span></div>
</div></section>'''
    body += steps("Book a gus in three steps", "No membership, no hotel stay. Just send an enquiry.", [
        ("Choose the experience", "Corporate session, team building, client event or a private gus for your group."),
        ("Tell us when and how many", "The day and time you prefer, and roughly how many you are. We find the right sauna near you."),
        ("Get your proposal", "We send price, location and facilities. When you say yes, we book the sauna and your gus master."),
    ], cls="")
    body += '<div class="pad" style="margin-top:-40px;padding-bottom:40px"><div class="wrap"><a class="btn hot" href="#contact">Get a proposal</a></div></div>'
    body += split("Saunagus for companies in Copenhagen", [
        "Finding the right sauna venue, coordinating bookings and arranging hosts can be time-consuming. Sauna Addict simplifies the entire process by giving companies access to Copenhagen's most unique sauna destinations through one trusted partner.",
        "Whether you are looking for weekly employee wellness sessions, leadership sessions or team-building experiences, we create customised solutions that fit your organisation. A full-service package, hosted by some of Denmark's most experienced gus masters."],
        "corporate-sauna", "Colleagues relaxing together in a wooden sauna during a corporate saunagus session",
        btn=("Explore corporate wellness", "/corporate-sauna-copenhagen"))
    body += cards("Experiences for teams, brands and guests",
                  "One-time events or recurring programmes. Every experience is tailored to your group size, goal and preferred atmosphere.", [
        ("Corporate wellness", "Weekly, bi-weekly or monthly sauna sessions for employees, designed to reduce stress and strengthen company culture.", ("Corporate wellness", "/corporate-sauna-copenhagen")),
        ("Team building", "Meaningful shared experiences that strengthen relationships, communication and company culture.", ("Sauna team building", "/team-building-sauna-copenhagen")),
        ("Leadership & executive sessions", "Focused recovery and reflection sessions for founders, managers and leadership teams.", ("Executive wellness", "/executive-wellness-copenhagen")),
        ("Brand activations & launches", "PR events, product launches and brand activations built around a guided sauna ritual.", ("Brand activations", "/brand-activations")),
        ("Events & group bookings", "Corporate recovery days, company events and group bookings at selected sauna destinations.", ("Events", "/sauna-events-copenhagen")),
        ("Private saunagus", "Birthdays, bachelor and bachelorette parties, anniversaries or simply a memorable day with friends.", ("Private experiences", "/saunagus-copenhagen")),
    ], cls="", anchor="services")
    body += includes("Every experience is a complete ritual", "Not just time inside the sauna. The whole experience around it.",
                     INCLUDED, "sea-dip", "Sea dip from a waterfront sauna in Copenhagen")
    body += split("Saunas you can't usually book", [
        "We collaborate with unique saunas in Copenhagen where you would normally need a membership or a hotel room to use the sauna. Through Sauna Addict, your team or group gets access on the day and time that suits you.",
        "Tell us where your team or group is based, anywhere in Denmark or the Nordics, and we will recommend the best sauna near you. Every venue is chosen for atmosphere, direct access to cold water and premium facilities."],
        "floating", "Guests jumping into the sea from a floating sauna in Copenhagen", flip=True, cls="warm", btn=("Book a gus", "#contact"))
    body += grid4("Hospitality partnerships",
                  "We bring curated sauna rituals to existing venues rather than running our own.", [
        ("Hotels", "Saunagus for guests, events and wellness weekends."),
        ("Wellness facilities", "Hosted rituals that add an experience to your space."),
        ("Sauna clubs", "Guest sauna masters and themed sessions."),
        ("Event agencies", "A ready-made sauna concept for your client events."),
    ], cls="")
    body += guide_strip()
    body += teasers("From the journal", "Guides to Nordic sauna culture, recovery and the best saunas in Copenhagen.", [
        ("The 12 wildest saunas in the Nordics", "From the Baltic Sea to the Arctic Circle: the saunas worth the journey.", "/most-scenic-saunas-scandinavia", "dock-sunset"),
        ("Best sauna destinations in Copenhagen", "Our curated guide to the city's waterfront saunas.", "/best-sauna-destinations-copenhagen", "ladder"),
        ("Why Copenhagen became Europe's sauna capital", "Waterfront living, Nordic wellness and immersive rituals.", "/why-copenhagen-became-europes-sauna-capital", "floating"),
        ("Sauna team building", "A different way to connect your team.", "/team-building-sauna-copenhagen", "teambuilding"),
    ])
    body += enquiry()
    return page("/", "Saunagus for Companies & Sauna Events in Copenhagen | Sauna Addict",
                "Corporate saunagus, team building, recovery days and brand activations at Copenhagen's best waterfront saunas. One contact, multiple venues. Private saunagus too.",
                body, overlay=True, schema=[ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": "Sauna Addict", "url": SITE + "/"}])


def corporate():
    p = "/corporate-sauna-copenhagen"
    body = hero("Corporate sauna & wellness experiences in Copenhagen",
                "Book a guided gus for your team at Copenhagen's most unique saunas, usually reserved for members and hotel guests. You choose day, time and frequency. We bring the best gus masters, the same one every time if you wish.",
                "corporate-sauna", "Colleagues in a wooden sauna during a corporate saunagus session",
                [("Book a gus for your team", "#contact"), ("See what's included", "#included")], kicker="Corporate Wellness", short=True)
    body += split("One contact. Multiple venues.", [
        "Finding the right sauna venue, coordinating bookings and arranging hosts can be time-consuming.",
        "Sauna Addict simplifies the entire process by giving companies access to Copenhagen's most unique sauna destinations through one trusted partner.",
        "Whether you are looking for weekly employee wellness sessions, leadership sessions or team-building experiences, we create customised solutions that fit your organisation."],
        "wellbeing", "Employees relaxing after a guided sauna session", lead="Why companies choose Sauna Addict.")
    body += cards("Corporate packages",
                  "Choose a fixed format or let us tailor a programme for your organisation." + todo("Maria: navn, varighed, gruppestørrelse og pris pr. pakke"), [
        ("Fixed sauna memberships", "Weekly, bi-weekly or monthly sauna sessions for employees." + todo("Pakkedetaljer mangler"), ("Employee wellbeing", "/employee-wellbeing")),
        ("Team building experiences", "Meaningful experiences designed to strengthen relationships and company culture." + todo("Pakkedetaljer mangler"), ("Sauna team building", "/team-building-sauna-copenhagen")),
        ("Leadership & executive sessions", "Focused recovery and reflection sessions for founders, managers and leadership teams." + todo("Pakkedetaljer mangler"), ("Executive wellness", "/executive-wellness-copenhagen")),
        ("Wellness & recovery programmes", "Combining sauna, breathwork, cold water therapy and guided recovery practices." + todo("Pakkedetaljer mangler"), ("Corporate recovery days", "/sauna-events-copenhagen")),
        ("Client events", "Invite clients or partners to a guided sauna ritual instead of another dinner." + todo("Maria bekræfter"), ("Enquire", "#contact")),
        ("Brand activations", "PR events, product launches and brand activations built around heat and ritual.", ("Brand activations", "/brand-activations")),
    ])
    body += f'<div id="included"></div>' + includes("Included in every corporate experience",
        "We'll help you create a memorable wellness experience tailored to your team.", [
        ("Exclusive partner saunas", "Saunas that normally require a membership or a hotel stay, near you or across Copenhagen."),
        ("The same gus master", "Guaranteed quality, and the same gus master every time if you wish."),
        ("Planning and coordination", "One contact for bookings, timing and practical details."),
        ("Sauna hosts", "Experienced sauna masters guide the ritual."),
        ("Cold water therapy", "Sea dips, cold water immersion or a cold plunge."),
        ("Optional breathwork", "Guided breathing to deepen recovery."),
        ("Your day, your time", "Single events or weekly, bi-weekly and monthly sessions on the days that suit you."),
    ], "sea-dip-2", "Sea dip after saunagus in Copenhagen", btn=("Request a proposal", "#contact"))
    body += steps("How it works", "From first enquiry to your team's first sea dip.", [
        ("Tell us what you need", "Group size, goal, preferred day, time and frequency."),
        ("Receive a proposal", "We suggest venue, sauna master and format for your organisation."),
        ("We handle the rest", "Booking, host and ritual. Your team simply shows up."),
    ])
    body += teasers("Read more about corporate sauna", "Ideas and arguments for bringing sauna into your workplace.", CORP_JOURNAL)
    body += guide_strip()
    body += enquiry("Get a proposal for your team", LEAD,
                    preselect="Corporate wellness (recurring sessions)")
    return page(p, "Corporate Wellness & Saunagus for Companies in Copenhagen | Sauna Addict",
                "Saunagus for companies in Copenhagen: recurring employee sauna sessions, team building, leadership sessions and recovery programmes. One contact, multiple venues.",
                body, overlay=True, og_image="corporate-sauna",
                schema=[service("Corporate wellness and saunagus for companies", p, "Recurring sauna sessions, team building and recovery programmes for companies in Copenhagen."),
                        crumbs(("Home", "/"), ("Corporate Wellness", p))])


def teambuilding():
    p = "/team-building-sauna-copenhagen"
    body = hero("Team building through sauna experiences",
                "A different way to connect your team. Move beyond traditional team-building activities and create meaningful connections through shared sauna and wellness experiences.",
                "teambuilding", "Colleagues sharing a sauna team-building experience",
                [("Book a team experience", "#contact"), ("Call us", f"tel:{PHONE_TEL}")], kicker="Team Building", short=True)
    body += split("Why sauna creates better team connections", [
        "Traditional team-building activities often feel forced and disconnected from everyday work life.",
        "Sauna offers a different environment. Without phones, laptops and meeting rooms, people naturally become more present and engaged. Conversations flow differently, hierarchies disappear and employees connect on a more human level.",
        "The combination of heat, recovery and shared experience creates an atmosphere where trust develops naturally.",
        "For many companies, sauna has become an effective way to strengthen relationships across departments, encourage collaboration and create a stronger sense of belonging within the organisation."],
        "steam-house", "Steam rising from a waterfront bathhouse")
    body += split("Team building beyond traditional activities", [
        "Many organisations are searching for alternatives to the standard team-building formula. Employees are increasingly looking for meaningful experiences rather than activities that feel mandatory or overly structured.",
        "Sauna experiences offer a balance between wellness, social connection and relaxation. Whether it's a team celebration, company event or quarterly gathering, sauna creates memorable experiences that employees genuinely enjoy participating in."],
        "teambuilding-2", "Team sauna session", flip=True, cls="warm")
    body += split("Workshops, offsites and sauna", [
        "Today, organisations are prioritising wellbeing, recovery and meaningful experiences alongside strategy sessions and workshops.",
        "Sauna fits naturally into this approach. Many leadership teams use sauna sessions before or after workshops to create space for reflection, idea generation and informal discussions.",
        "The relaxed setting encourages open dialogue and often leads to more productive conversations than those held in traditional meeting rooms."],
        "executive-2", "Quiet moment of reflection after sauna")
    body += split("Building company culture through shared experiences", [
        "Strong company cultures are built through shared experiences rather than policies alone. When employees participate in experiences together, they create memories that strengthen relationships and reinforce company values.",
        "Sauna experiences create opportunities for employees to connect in a setting that feels genuine and inclusive. Whether through weekly wellness sessions or special events, shared recovery experiences can become a valuable part of company culture."],
        "community", "Group enjoying saunagus together in Copenhagen", flip=True, cls="warm")
    body += includes("Why choose Sauna Addict?",
                     "We work with some of Copenhagen's most unique sauna destinations and create tailored experiences for companies looking to strengthen wellbeing and team culture.", [
        ("Venue sourcing", ""), ("Planning and coordination", ""), ("Sauna hosts", ""),
        ("Optional breathwork", ""), ("Cold water therapy", ""), ("One-off events or recurring programmes", "")],
        "sea-dip", "Sea dip after a team sauna session", btn=("Book a team experience", "#contact"))
    body += teasers("Related reading", "More on sauna at work.", [
        ("Corporate wellness", "Tailor-made sauna programmes for companies.", "/corporate-sauna-copenhagen", "corporate-sauna"),
        CORP_JOURNAL[1], CORP_JOURNAL[2]])
    body += enquiry("Ready to create a unique team experience?", "Tell us about your team and the occasion. We'll suggest venue, host and format.", preselect="Team building")
    return page(p, "Sauna Team Building in Copenhagen | Saunagus for Teams | Sauna Addict",
                "Team building with guided saunagus and sea dips in Copenhagen. Strengthen collaboration and company culture. Venue, sauna host and planning included.",
                body, overlay=True, og_image="teambuilding",
                schema=[service("Sauna team building", p, "Team building through guided saunagus and cold water therapy in Copenhagen."),
                        crumbs(("Home", "/"), ("Corporate Wellness", "/corporate-sauna-copenhagen"), ("Team Building", p))])


def wellbeing():
    p = "/employee-wellbeing"
    body = pagehead("Why more companies are offering sauna as an employee benefit",
                    "At Sauna Addict, we partner with Copenhagen's leading sauna destinations to create tailored wellbeing experiences for companies seeking meaningful employee benefits.",
                    [("Home", "/"), ("Corporate Wellness", "/corporate-sauna-copenhagen")])
    body += split("The business case for workplace recovery", [
        "Employee wellbeing has become one of the most important priorities for modern organisations. As workplaces continue to evolve, companies are moving beyond traditional perks and investing in experiences that genuinely support mental and physical wellbeing.",
        "Sauna sessions offer employees a chance to disconnect from screens, reduce stress and recover from the demands of everyday work life. Unlike one-time wellness initiatives, sauna creates a sustainable ritual that employees can look forward to regularly.",
        "High performance requires recovery. Organisations that prioritise recovery often experience better employee engagement, improved focus and lower levels of burnout. Sauna sessions provide a structured opportunity for employees to slow down, reset and return to work with renewed energy."],
        "sauna-sea-view", "Colleagues relaxing in a wooden sauna with a sea view")
    body += split("How sauna supports mental wellbeing at work", [
        "Mental wellbeing has become a central topic in workplace culture. Sauna offers a calm environment where employees can reduce stress, improve focus and enjoy moments of reflection away from digital distractions.",
        "Regular sauna sessions can become a powerful tool for supporting long-term wellbeing."],
        "mirror", "Guest preparing for a sauna session", flip=True, cls="warm")
    body += split("Employee retention starts with wellbeing", [
        "Employees increasingly seek workplaces that invest in their wellbeing. Offering meaningful wellness experiences demonstrates a commitment to employee satisfaction and can strengthen retention and workplace culture."],
        "wellbeing-2", "Employee sauna wellness session", btn=("Set up recurring sessions", "#contact"))
    body += teasers("Related reading", "More on sauna at work.", [CORP_JOURNAL[0], CORP_JOURNAL[2],
        ("Corporate wellness", "Tailor-made sauna programmes for companies.", "/corporate-sauna-copenhagen", "corporate-sauna")], cls="warm")
    body += enquiry("Offer sauna as an employee benefit", "Weekly, bi-weekly or monthly sessions. Tell us about your team.", preselect="Corporate wellness (recurring sessions)")
    return page(p, "Sauna as an Employee Benefit | Employee Wellbeing in Copenhagen | Sauna Addict",
                "Why companies offer sauna as an employee benefit: recovery, mental wellbeing and retention. Recurring saunagus sessions for teams in Copenhagen.",
                body, og_image="wellbeing", schema=[crumbs(("Home", "/"), ("Corporate Wellness", "/corporate-sauna-copenhagen"), ("Employee Wellbeing", p))])


def executive():
    p = "/executive-wellness-copenhagen"
    body = pagehead("Leadership & executive wellness",
                    "Leadership comes with constant decision-making, responsibility and pressure. Recovery is essential for maintaining focus, creativity and resilience.",
                    [("Home", "/"), ("Corporate Wellness", "/corporate-sauna-copenhagen")])
    body += split("Why leaders need recovery too", [
        "Sauna offers leaders a dedicated space to step away from daily demands and recharge."],
        "executive-2", "Quiet reflection after a sauna session")
    body += split("Sauna and strategic thinking", [
        "Some of the best ideas emerge away from desks and meetings.",
        "Sauna creates an environment where leaders can think clearly, reflect and gain new perspectives."],
        "executive", "Two women laughing on a sauna bench", flip=True, cls="warm")
    body += split("Executive wellness trends", [
        "The future of leadership is shifting towards sustainable performance. Wellness practices such as sauna, breathwork and cold water therapy are becoming increasingly popular among executives.",
        "Traditional networking often takes place in restaurants or conference rooms. Sauna is emerging as a more authentic environment where meaningful conversations and relationships can develop naturally."],
        "mirror", "Guest preparing for a sauna session", btn=("Book a leadership session", "#contact"))
    body += teasers("Related reading", "More on sauna at work.", [CORP_JOURNAL[0], CORP_JOURNAL[1],
        ("Corporate wellness", "Tailor-made sauna programmes for companies.", "/corporate-sauna-copenhagen", "corporate-sauna")], cls="warm")
    body += enquiry("Plan a leadership or executive session", "For founders, managers and leadership teams. Tell us what you need.", preselect="Leadership & executive session")
    return page(p, "Executive Wellness & Leadership Sauna Sessions in Copenhagen | Sauna Addict",
                "Sauna, breathwork and cold water sessions for founders, managers and leadership teams in Copenhagen. Recovery, reflection and better conversations.",
                body, og_image="executive", schema=[service("Leadership and executive sauna sessions", p, "Recovery and reflection sauna sessions for leadership teams in Copenhagen."),
                                                   crumbs(("Home", "/"), ("Corporate Wellness", "/corporate-sauna-copenhagen"), ("Executive Wellness", p))])


def private():
    p = "/saunagus-copenhagen"
    body = hero("Private saunagus in Copenhagen",
                "Sauna Addict creates tailor-made sauna experiences at carefully selected waterfront venues across Copenhagen. We take care of the venue, sauna host and experience.",
                "private-saunagus", "Private saunagus session in Copenhagen",
                [("Plan a private experience", "#contact"), ("Corporate wellness", "/corporate-sauna-copenhagen")], kicker="Private Sauna Experiences", short=True)
    body += split("Celebrate with heat, steam and the sea", [
        "Celebrate life's special moments with a private sauna experience. Perfect for birthdays, bachelor and bachelorette parties, anniversaries or simply a memorable day with friends.",
        "Every event is tailored to your group. Depending on your group size, preferred atmosphere and desired experience, we'll recommend the venue that best matches your event."],
        "dock-sunset", "Two friends on a dock at sunset after sauna", btn=("Plan a private sauna experience", "#contact"))
    body += '<section class="band pad" style="padding-top:0"><div class="wrap"><div class="row3">'
    for k, a, c in [("ladder", "Guest climbing out of the harbour after a cold dip", "Heat, cold, repeat"),
                    ("community", "Group enjoying saunagus together", "Shared rituals"),
                    ("hero-swim", "Sea dip after saunagus", "Sea dips included")]:
        body += f'<figure><img src="{img(k, 1000)}" alt="{e(a)}" loading="lazy"><figcaption>{e(c)}</figcaption></figure>'
    body += "</div></div></section>"
    body += cards("What makes it a Sauna Addict experience", "More than a sauna session: the whole ritual around it.", [
        ("Cold water therapy", "All Sauna Addict experiences include the opportunity for sea dips and cold water immersion. The combination of heat and cold exposure is central to Nordic sauna culture."),
        ("Sauna rituals", "We collaborate with experienced sauna masters and hosts who create guided rituals focused on aromatherapy, heat, breathwork and recovery."),
        ("Wellness spaces", "We only collaborate with sauna destinations that offer high facility standards, including changing rooms, showers, lounge areas and comfortable recovery spaces."),
        ("Sauna recovery", "Before and after each experience, guests can unwind in calm surroundings with warmth, refreshments and comfortable recovery spaces."),
        ("Community", "Whether joining a public event or a private gathering, every experience is designed to inspire presence, conversation and a lasting sense of community."),
        ("Tailored to your group", "Group size, atmosphere, timing and occasion. Tell us what you are celebrating." + todo("Maria: priser/gruppestørrelser for private events")),
    ], cls="warm")
    body += teasers("Before your first saunagus", "Guides from the Sauna Addict journal.", [
        ("Best sauna destinations in Copenhagen", "Our curated guide to the city's waterfront saunas.", "/best-sauna-destinations-copenhagen", "ladder"),
        ("Nordic sauna culture", "Rituals, cold plunges and bathing traditions.", "/sauna-culture", "waterfront"),
        ("Why young people are obsessed with saunagus", "Sauna as the new social ritual.", "/why-young-people-are-obsessed-with-saunagus", "heat-red")])
    body += enquiry("Plan a private sauna experience", "Tell us what you're celebrating, how many you are and when. We'll suggest a venue and format.", preselect="Private saunagus")
    return page(p, "Private Saunagus in Copenhagen | Sauna Experiences for Groups | Sauna Addict",
                "Book a private saunagus in Copenhagen for birthdays, bachelor parties, anniversaries and groups. Guided rituals, sea dips and waterfront venues.",
                body, overlay=True, og_image="private-saunagus",
                schema=[service("Private saunagus", p, "Private guided saunagus experiences for groups and celebrations in Copenhagen."),
                        crumbs(("Home", "/"), ("Private Sauna Experiences", p))])


def brand():
    p = "/brand-activations"
    body = hero("Brand activations through heat",
                "PR events, product launches and brand activations built around a curated sauna ritual. A setting people remember, photograph and talk about.",
                "techno-gus", "Atmospheric saunagus session with red light in Copenhagen",
                [("Discuss your activation", "#contact"), ("Corporate wellness", "/corporate-sauna-copenhagen")], kicker="Brand Activations", short=True)
    body += grid4("We handle the entire activation", "From the first idea to the last guest leaving. You share the vision, we take care of everything else.", [
        ("The right location", "We find the perfect setting for your brand, including unique Copenhagen saunas that normally require a membership or a hotel stay."),
        ("The right gus master", "Some of Denmark's most experienced gus masters, matched to your audience and the mood of your event."),
        ("Concept & ritual", "Scent, sound, story and flow designed around your brand and products."),
        ("Production on the day", "Set-up, styling, sampling, goodie bags, booking and coordination. Your team simply shows up."),
    ], cls="")
    gal = [("ba-goodiebags", "Branded tote bags with towels ready for guests at a seaside sauna activation"),
           ("ba-skincare", "Skincare products styled on a plinth at a sauna brand event"),
           ("ba-towels", "Striped branded sauna towels stacked by the water"),
           ("ba-juices", "Fresh juices with custom event labels served after the sauna"),
           ("ba-oils", "Sauna aroma oils on a towel overlooking the sea"),
           ("ba-towels-drinks", "Functional drinks and a branded towel on a wooden sauna bench")]
    figs = "".join(f'<figure><img src="{img(k, 1000)}" alt="{e(a)}" loading="lazy"></figure>' for k, a in gal)
    body += f'''<section class="band pad warm"><div class="wrap"><div class="head"><h2>Selected activations</h2><p>Brand moments we have created around heat, water and ritual: branded towels, sampling, curated products and details guests take home.</p></div><div class="gallery">{figs}</div></div></section>'''
    body += split("Any brief. One team that handles it all.", [
        "We take on every kind of assignment, from an intimate press ritual to a large-scale brand event.",
        "We find the right location for your brand, the right gus master for your guests, and we manage the entire booking based on your wishes. You share the vision. We take care of the rest."],
        "heat-party", "Immersive saunagus event with coloured light and steam", flip=True, btn=("Discuss your activation", "#contact"))
    body += split("Why sauna works for brands", [
        "Sauna culture has evolved into a global wellness movement, and Copenhagen is one of its centres. Modern saunagus combines aromatherapy, music, breathwork and heat into an immersive sensory experience.",
        "For brands in wellness, beauty, fashion, hospitality and lifestyle, a guided sauna ritual creates an intimate, phone-free setting where guests experience the brand rather than just hear about it."],
        "heat-red", "Guests in a red-lit sauna during an immersive session")
    body += cards("Formats", "Every activation is designed around your brand, guests and goals.", [
        ("PR events", "Invite press and creators to a guided sauna ritual hosted around your story."),
        ("Product launches", "Launch skincare, wellness or lifestyle products in the setting they belong to."),
        ("Brand activations", "Branded sauna sessions, scent and sound design, and sampling before and after the sauna."),
        ("Client & partner events", "A memorable alternative to the usual dinner or reception."),
    ], cls="warm", two=True)
    body += steps("How we work", "From idea to a finished experience.", [
        ("Brief", "Tell us about the brand, guests, timing and what success looks like."),
        ("Concept", "We find the right location and propose ritual, gus master and the flow of the event."),
        ("Execution", "We handle booking, set-up and hosting on the day, so you can focus on your guests."),
    ], cls="")
    body += enquiry("Discuss your brand activation", "Share your idea, guest count and preferred dates.", preselect="Brand activation / PR event / product launch")
    return page(p, "Sauna Brand Activations, PR Events & Product Launches in Copenhagen | Sauna Addict",
                "Brand activations, PR events and product launches built around a guided saunagus ritual in Copenhagen. Venue, sauna master and coordination.",
                body, overlay=True, og_image="techno-gus",
                schema=[service("Sauna brand activations and PR events", p, "Brand activations, PR events and product launches built around guided sauna rituals in Copenhagen."),
                        crumbs(("Home", "/"), ("Brand Activations", p))])


def events():
    p = "/sauna-events-copenhagen"
    body = hero("Sauna events, recovery days & group bookings",
                "Corporate recovery days, company events and group bookings at carefully selected sauna destinations in Copenhagen.",
                "floating", "Guests about to jump into the sea from a floating sauna",
                [("Plan an event", "#contact"), ("Team building", "/team-building-sauna-copenhagen")], kicker="Events", short=True)
    body += cards("Formats", "Tailored to your group, goal and season." + todo("Maria: indhold, varighed og priser"), [
        ("Corporate recovery days", "Combining sauna, breathwork, cold water therapy and guided recovery practices into a day away from screens and meeting rooms."),
        ("Company events", "A saunagus as the highlight of a summer party, Christmas event, kick-off or client evening."),
        ("Group bookings", "Saunagus for associations, clubs, networks and larger groups."),
        ("Seasonal events", "Themed sauna sessions through the year." + todo("Maria bekræfter")),
    ], two=True)
    body += split("Why recovery belongs on the agenda", [
        "Today, organisations are prioritising wellbeing, recovery and meaningful experiences alongside strategy sessions and workshops.",
        "Many leadership teams use sauna sessions before or after workshops to create space for reflection, idea generation and informal discussions."],
        "nordic-wellness", "Nordic wellness ritual by the sea", cls="warm")
    body += includes("Every experience is a complete ritual", "Not just time inside the sauna. The whole experience around it.",
                     INCLUDED, "cold-plunge", "Cold plunge in Copenhagen")
    body += enquiry("Plan an event or group booking", LEAD, preselect="Group booking or event")
    return page(p, "Sauna Events, Recovery Days & Group Bookings in Copenhagen | Sauna Addict",
                "Sauna events, corporate recovery days and group bookings in Copenhagen with guided saunagus, breathwork and cold water therapy.",
                body, overlay=True, og_image="floating",
                schema=[service("Sauna events and corporate recovery days", p, "Recovery days, company events and group sauna bookings in Copenhagen."),
                        crumbs(("Home", "/"), ("Events", p))])


def partnerships():
    p = "/hospitality-partnerships"
    body = pagehead("Hospitality partnerships",
                    "Sauna Addict brings curated sauna rituals to existing venues rather than running its own location. We work with hotels, wellness facilities, sauna clubs and event agencies.",
                    [("Home", "/")])
    body += grid4("Who we work with", "Partnerships are tailored to each venue." + todo("Maria: samarbejdsmodel og vilkår"), [
        ("Hotels", "Saunagus for guests, events and wellness weekends."),
        ("Wellness facilities", "Hosted rituals that add an experience to your space."),
        ("Sauna clubs", "Guest sauna masters and themed sessions."),
        ("Event agencies", "A ready-made sauna concept for your client events."),
    ], cls="")
    body += split("What a partnership can include", [
        "<ul class='checks'><li><div><b>Guided saunagus sessions</b>Experienced sauna masters running rituals at your venue.</div></li><li><div><b>Corporate and private groups</b>We bring groups to partner venues through our corporate and private experiences.</div></li><li><div><b>Events and activations</b>Themed sessions, brand activations and seasonal events.</div></li></ul>" + todo("Maria bekræfter punkterne")],
        "scandic", "Nordic spa sauna by the coast", cls="warm")
    body += guide_strip("")
    body += enquiry("Become a partner venue", "Tell us about your venue and what you have in mind.", preselect="Hospitality partnership")
    return page(p, "Hospitality Partnerships | Saunagus for Hotels & Wellness Venues | Sauna Addict",
                "Partner with Sauna Addict: guided saunagus and sauna events for hotels, wellness facilities, sauna clubs and event agencies in Copenhagen.",
                body, og_image="scandic", schema=[crumbs(("Home", "/"), ("Hospitality Partnerships", p))])


def about():
    p = "/about-us"
    body = pagehead("Among Denmark's finest gus masters",
                    "Sauna Addict is a full-service sauna experience from Copenhagen. Years of experience, the right sauna for every occasion, and one team that takes care of everything.")
    body += split("We find the sauna. We host the ritual.", [
        "We are some of Denmark's most experienced gus masters, with many years behind the heat. Companies, brands and private groups book us for events, celebrations and recurring sessions.",
        "Many people want the very best sauna experience from the start, but don't know where to go, which sauna to choose or who to contact. That is exactly what we do. We find the right sauna for you, often one that normally requires a membership or a hotel stay, and we host the entire ritual.",
        "Sauna Addict is a full-service package. Venue, gus master, timing and every detail in between: we take care of it all, so you can simply arrive."],
        "dock-sunset", "Two women on a dock at sunset with mist on the water", btn=("Get in touch", "/contact"))
    body += split("Larger events and brand experiences", [
        "Planning a larger event, a product launch or a brand activation? We help you find the right location and build the sauna experience around your brand and your guests.",
        "Tell us what you have in mind, and we will come back with a proposal."],
        "techno-gus", "Atmospheric saunagus session with red light", flip=True, cls="warm", btn=("Discuss your event", "/contact"))
    body += cards("What we do", "Four ways into Nordic sauna culture.", [
        ("Saunagus experiences", "Guided sauna rituals, immersive heat therapy sessions and curated wellness experiences across Copenhagen.", ("Private experiences", "/saunagus-copenhagen")),
        ("Private & corporate", "Private sauna events, recovery sessions, team building and modern wellness experiences for brands, hotels and companies.", ("Corporate wellness", "/corporate-sauna-copenhagen")),
        ("The sauna guide", "Nordic sauna culture, cold plunges, contrast therapy, breathwork, recovery rituals and the best sauna destinations in Copenhagen.", ("Sauna guide", "/sauna-guide")),
        ("Ritual care", "Nordic skincare, sauna oils, body care and ritual products inspired by Scandinavian wellness traditions.", ("Shop", "/shop")),
    ], cls="warm", two=True)
    body += split("Why Copenhagen", [
        "Copenhagen has become one of Europe's leading sauna destinations, known for its waterfront architecture, cold water immersion culture and modern Scandinavian wellness movement."],
        "floating", "Floating sauna in Copenhagen", flip=True, btn=("Book a sauna experience", "/contact"))
    return page(p, "About Sauna Addict | Experienced Gus Masters in Copenhagen",
                "Sauna Addict: some of Denmark's most experienced gus masters. Full-service saunagus for events, companies, brands and private groups. We find the right sauna and host it all.",
                body, og_image="dock-sunset", schema=[ORG, crumbs(("Home", "/"), ("About", p))])


def contact():
    p = "/contact"
    body = pagehead("Get a proposal", "Corporate sessions, team building, brand activations, partnerships or a private gus. Send a free, non-binding enquiry and we come back with price, location and facilities.")
    body += enquiry("Send an enquiry", LEAD, anchor="form")
    return page(p, "Contact & Booking | Sauna Addict Copenhagen",
                "Book saunagus for your company, team or private group in Copenhagen. Send an enquiry and we'll suggest venue, sauna master and format.",
                body, schema=[ORG, crumbs(("Home", "/"), ("Contact & Booking", p))])


def thanks():
    body = pagehead("Thank you", "Your enquiry has been sent. We will get back to you as soon as possible.")
    body += '<section class="band pad"><div class="wrap"><div class="acts"><a class="btn hot" href="/">Back to the front page</a><a class="btn" href="/sauna-guide">Read the sauna guide</a></div></div></section>'
    return page("/thank-you", "Thank you | Sauna Addict", "Thank you for your enquiry.", body, noindex=True)


def notfound():
    body = pagehead("Page not found", "The page you were looking for has moved or no longer exists.")
    body += '<section class="band pad"><div class="wrap"><div class="acts"><a class="btn hot" href="/">Front page</a><a class="btn" href="/corporate-sauna-copenhagen">Corporate wellness</a><a class="btn" href="/saunagus-copenhagen">Private saunagus</a></div></div></section>'
    return page("/404", "Page not found | Sauna Addict", "Page not found.", body, noindex=True)


def privacy():
    body = pagehead("Privacy & cookies", "How Sauna Addict handles personal data on this website." + todo("Udkast: Maria/rådgiver gennemgår før go-live"))
    body += f'''<section class="band pad"><div class="narrow prose">
<h2>Who is responsible</h2><p>Sauna Addict, Copenhagen. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.{todo("Maria: juridisk virksomhedsnavn og CVR")}</p>
<h2>What we collect</h2><p>When you send an enquiry, we receive the details you enter: name, company, email, phone, type of experience, group size, preferred dates and your message. When you sign up for the newsletter, we receive your email address.</p>
<h2>Why</h2><p>We use the details only to answer your enquiry, plan and deliver your experience, and send the newsletter you signed up for. The legal basis is your consent and our legitimate interest in answering enquiries.</p>
<h2>Who processes the data</h2><p>Enquiry forms are delivered to us by email through FormSubmit (formsubmit.co). The website is hosted by Cloudflare. We do not sell or share your details with anyone else.</p>
<h2>How long</h2><p>We keep enquiries for as long as needed to handle them and any resulting booking, and delete them when no longer needed.{todo("Maria: fast slettefrist")}</p>
<h2>Cookies</h2><p>This website does not use tracking or marketing cookies. Fonts are loaded from Google Fonts.</p>
<h2>Your rights</h2><p>You can ask to see, correct or delete your data at any time by writing to <a href="mailto:{EMAIL}">{EMAIL}</a>. You can also complain to Datatilsynet (the Danish Data Protection Agency).</p>
</div></section>'''
    return page("/privacy-policy", "Privacy & Cookies | Sauna Addict", "How Sauna Addict handles personal data and cookies.", body)


PAGES = [home, corporate, teambuilding, wellbeing, executive, private, brand, events, partnerships, about, contact, thanks, notfound, privacy]
