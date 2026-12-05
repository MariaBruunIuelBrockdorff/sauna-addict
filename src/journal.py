"""Journal articles, moved from Squarespace with the same URLs and the original text."""
from lib import *
import json, os
with open(os.path.join(ROOT, "src", "photo_credits.json"), encoding="utf-8") as _f:
    CREDITS = json.load(_f)

ARTICLES = {
    "/most-scenic-saunas-scandinavia": dict(
        title="The 12 wildest saunas in the Nordics",
        seo="The 12 Most Scenic & Wildest Saunas in Scandinavia | Sauna Addict",
        desc="Our pick of the 12 most scenic and wildest saunas in Scandinavia and the Nordics: from Helsinki's waterfront to the Lule River, the Arctic harbour of Tromsø and Iceland's geothermal lagoons.",
        dek="From the Baltic Sea to the Arctic Circle: the twelve saunas we think are worth the journey.",
        image="dock-sunset", cat="Nordic sauna guide",
        blocks=[
            ("p", "Sauna is how we travel. On family trips and business travel across the Nordics, we plan the route around the heat: a harbour sauna before a meeting, a river spa at the end of a long drive north, a geothermal bath on a stopover in Iceland."),
            ("p", "Over the years we have tried many. These are the twelve we keep coming back to, chosen for the setting, the quality of the heat and the cold water waiting outside. We will visit each of them again and write in more depth along the way."),
            ("cta",),
            ("h2", "1. Löyly, Helsinki, Finland", "loyly"),
            ("photo", "loyly"),
            ("p", "If you only have one evening in Helsinki, spend it here. Löyly sits on the Hernesaari waterfront, wrapped in a faceted timber shell designed by Avanto Architects. Inside are wood-burning saunas and a traditional smoke sauna, and outside the Baltic Sea is your cold plunge, also in winter. Come for the heat, stay for the terrace and the light over the water."),
            ("facts", [("Where", "Hernesaari, Helsinki"), ("Best for", "A city sauna with real sea swimming")]),
            ("h2", "2. Allas Sea Pool, Helsinki, Finland", "allas"),
            ("photo", "allas"),
            ("p", "Right in the harbour next to Market Square, Allas floats between the ferries and the old town. Saunas, warm outdoor pools and a seawater pool for the cold dip make it the easiest way to feel Finnish sauna culture in the middle of a city day. Go at dusk, when the harbour lights come on."),
            ("facts", [("Where", "South Harbour, Helsinki"), ("Best for", "Sauna between meetings and sightseeing")]),
            ("h2", "3. Kulttuurisauna, Helsinki, Finland", "kulttuurisauna"),
            ("photo", "kulttuurisauna"),
            ("p", "A small, quiet public sauna by the sea in Merihaka, created by two architects as a love letter to the Finnish bathing tradition. The wood-fired heat is soft and deep, and the mood is calm and almost meditative. This is the place to understand why Finns treat sauna as something close to sacred."),
            ("facts", [("Where", "Merihaka, Helsinki"), ("Best for", "A slow, quiet sauna ritual")]),
            ("h2", "4. Rajaportti Sauna, Tampere, Finland", "rajaportti"),
            ("photo", "rajaportti"),
            ("p", "Finland's oldest public sauna still in use, opened in 1906 in the Pispala district. No design statement, no spa menu: just a wood-heated sauna, a yard to cool off in and locals who have bathed here for decades. Tampere calls itself the sauna capital of the world, and Rajaportti is the reason to believe it."),
            ("facts", [("Where", "Pispala, Tampere"), ("Best for", "Authentic, old-school Finnish sauna")]),
            ("h2", "5. Arctic Bath, Harads, Sweden", "arcticbath"),
            ("p", "Far up in Swedish Lapland, Arctic Bath rests on the Lule River in a ring of timber that looks like a gathering of floating logs. In summer it floats, in winter the river freezes around it. Saunas, an open cold bath in the centre and silence all around. The wildest sauna on our list, and the one we dream about most."),
            ("facts", [("Where", "Lule River, Harads, Swedish Lapland"), ("Best for", "A once-in-a-lifetime sauna stay")]),
            ("h2", "6. Lithium Crystal Sauna, Skellefteå, Sweden", "lithium"),
            ("p", "The newest and boldest sauna on our list. Artist duo Bigert & Bergström shaped it after a lithium crystal and clad it in pink, mirror-polished steel that reflects the forest, the river and the sky. It opened in May 2026 in WasteLand, a new climate park on former industrial land in Skellefteå, and runs on batteries, including used electric car batteries. Inside it is all warm wood, stone and hexagonal benches, and private groups of up to 12 can book it. Art, climate and heat in one."),
            ("facts", [("Where", "WasteLand climate park, Skellefteå"), ("Best for", "Sauna as art and design")]),
            ("cta",),
            ("h2", "7. Solar Egg, Kiruna, Sweden", "solaregg"),
            ("photo", "solaregg"),
            ("p", "A golden egg in the far north. Bigert & Bergström created the Solar Egg as a symbol of Kiruna, the mining town that is moving its whole centre to make way for the mine. Its gold-plated steel shell reflects the snow, the sky and the town, and inside a wood-burning stove shaped like a human heart warms the room. After years of travelling, it is back home in Kiruna, at Tuollavaara with a view over the city, and can be booked as a public sauna."),
            ("facts", [("Where", "Tuollavaara, Kiruna, Swedish Lapland"), ("Best for", "Art, Arctic light and a story you will retell")]),
            ("h2", "8. Ribersborgs Kallbadhus, Malmö, Sweden", "ribersborg"),
            ("photo", "ribersborg"),
            ("p", "Just across the bridge from Copenhagen, this cold bath house from 1898 stands on a pier out in the Øresund. Wood-fired saunas, wooden decks and a ladder straight into the sea all year round. Easy to reach, full of character and a perfect day trip for anyone in Copenhagen."),
            ("facts", [("Where", "Ribersborg beach, Malmö"), ("Best for", "A historic sea bath close to Copenhagen")]),
            ("h2", "9. SALT, Oslo, Norway", "salt"),
            ("photo", "salt"),
            ("p", "Part sauna, part art and culture venue on the Oslo waterfront. SALT mixes several saunas with concerts, talks and food, and the fjord is right outside for the cold dip. It feels less like a spa and more like a festival built around heat, which is exactly why we love it."),
            ("facts", [("Where", "Oslo waterfront"), ("Best for", "Sauna with culture and a crowd")]),
            ("h2", "10. Pust, Tromsø, Norway", "pust"),
            ("p", "A floating sauna in Tromsø harbour, far north of the Arctic Circle. In winter the sun barely rises, and you sit in the heat looking out over the dark water and the mountains, hoping for the northern lights. Then you climb down into the Arctic sea. Few sauna moments feel more Nordic than this."),
            ("facts", [("Where", "Tromsø harbour"), ("Best for", "Northern lights and Arctic water")]),
            ("h2", "11. Sky Lagoon, Kópavogur, Iceland", "skylagoon"),
            ("photo", "skylagoon"),
            ("p", "Just outside Reykjavík, Sky Lagoon opens onto the North Atlantic with a geothermal lagoon and an infinity edge that seems to spill into the ocean. The sauna is part of a bathing ritual that moves between warm water, cold plunge, heat and steam, with a huge window looking out over the sea."),
            ("facts", [("Where", "Kópavogur, near Reykjavík"), ("Best for", "A full ritual on an Iceland stopover")]),
            ("h2", "12. Fontana, Laugarvatn, Iceland", "fontana"),
            ("p", "On the Golden Circle, by Lake Laugarvatn, Fontana's steam baths are built over natural hot springs, so the steam rising from the ground heats the rooms. Warm pools, the lake for a cold swim, and a long Icelandic tradition of bathing in the earth's own heat."),
            ("facts", [("Where", "Laugarvatn, Golden Circle"), ("Best for", "Natural geothermal steam on a road trip")]),
            ("h2", "Bonus: the dream sauna you cannot book (yet)"),
            ("p", "Big Branzino is the sauna we daydream about. Thomas Sandell and Johan Strandlund of Sandellsandberg designed it as a small timber boat with an arched roof, hand-built at Kungsör shipyard, that cruises the Stockholm archipelago at a gentle pace. Rugged pine outside, red cedar inside, a brass steering wheel, a glass-sided stove so you can watch the fire, and a roof terrace for cooling off between islands. It was built for a private owner, so you cannot book it. But it shows where Nordic sauna design is heading: out on the water, wherever the sea takes you."),
            ("facts", [("Where", "Stockholm archipelago (private)"), ("Best for", "Inspiration")]),
            ("h2", "Plan your own sauna journey"),
            ("p", "We keep adding new places to our Nordic sauna guide as we travel. Join the Sauna Addict Club to get new spots and articles first, and if you want the same quality closer to home, we can arrange a guided saunagus in Copenhagen for your team or group."),
            ("cta",),
        ],
        related=["/best-sauna-destinations-copenhagen", "/worldwide-sauna-culture", "/sauna-culture"]),

    "/sauna-culture": dict(
        title="Nordic Sauna Culture in Copenhagen",
        seo="Nordic Sauna Culture in Copenhagen: Saunagus, Cold Plunges & Bathing Traditions",
        desc="Discover Nordic sauna culture in Copenhagen: guided saunagus, cold plunges, contrast therapy, breathwork and waterfront bathing traditions.",
        dek="Discover the rituals, traditions and modern Nordic sauna culture shaping Copenhagen's wellness scene.",
        image="waterfront", cat="Sauna culture",
        blocks=[
            ("p", "From cold water immersion and guided saunagus rituals to waterfront bathing culture and Scandinavian recovery traditions, Sauna Addict explores the growing sauna movement across Copenhagen."),
            ("p", "Over the last decade, Copenhagen has evolved into one of Europe's leading Nordic wellness destinations. The city's sauna culture combines Scandinavian bathing traditions with modern wellness architecture, guided saunagus experiences and cold water rituals deeply connected to the harbor and coastline."),
            ("h2", "The rise of sauna culture in Copenhagen"),
            ("p", "Sauna culture in Copenhagen has evolved from a niche wellness activity into a central part of modern Nordic lifestyle culture. Across the city, waterfront saunas, guided saunagus ceremonies and cold water rituals have become deeply connected to wellness, architecture and social recovery experiences."),
            ("p", "Inspired by Scandinavian bathing traditions and Finnish sauna heritage, Copenhagen's sauna movement blends minimalist design, contrast therapy and community rituals. From floating saunas and harbor bathing to luxury wellness spaces, the culture reflects a modern approach to recovery, mindfulness and intentional living."),
            ("h2", "Cold plunges & contrast therapy"),
            ("p", "Cold water immersion has become one of the defining elements of Copenhagen's sauna culture. The combination of intense sauna heat followed by cold plunges into the harbor or ice baths supports circulation, nervous system recovery and mental clarity."),
            ("p", "Contrast therapy is deeply rooted in Nordic wellness traditions and has gained popularity through modern saunagus rituals and recovery-focused wellness communities across Copenhagen."),
            ("img", "cold-plunge", "Cold plunge ritual in Copenhagen connected to Nordic sauna culture"),
            ("h2", "Breathwork & nervous system recovery"),
            ("p", "Breathwork has become an essential part of Copenhagen's modern sauna experiences. Guided breathing techniques combined with heat exposure and cold water immersion help regulate the nervous system, reduce stress and support deeper relaxation."),
            ("p", "Many saunagus ceremonies integrate intentional breathing practices inspired by Nordic wellness rituals, mindfulness traditions and recovery-focused therapies. The combination of breath, heat and cold creates a grounding experience focused on recovery and mental clarity."),
            ("h2", "Nordic bathing traditions"),
            ("p", "Nordic bathing traditions have deep roots across Scandinavia, where heat, cold water and nature have long been connected to physical recovery and social rituals. In Copenhagen, these traditions have evolved into modern waterfront wellness experiences centered around harbor bathing, saunagus ceremonies and community wellness spaces."),
            ("p", "The connection between water, seasonal living and recovery continues to shape Copenhagen's growing sauna culture and modern Nordic lifestyle movement."),
            ("img", "bathing", "Nordic bathing traditions on the Copenhagen waterfront"),
        ],
        related=["/best-sauna-destinations-copenhagen", "/why-young-people-are-obsessed-with-saunagus", "/worldwide-sauna-culture"]),

    "/wellness-recovery": dict(
        title="Wellness & Recovery in Copenhagen",
        seo="Wellness & Recovery in Copenhagen: Sauna, Cold Plunge & Nordic Rituals",
        desc="Wellness and recovery in Copenhagen: sauna, saunagus, cold plunges, breathwork and Nordic wellness rituals for deep relaxation and nervous system recovery.",
        dek="Carefully curated Nordic wellness experiences, recovery rituals and sauna destinations designed for deep relaxation, nervous system recovery and intentional slow living.",
        image="nordic-wellness", cat="Wellness & recovery",
        blocks=[
            ("p", "Sauna Addict explores premium wellness spaces, guided sauna rituals, cold water therapy and recovery experiences across Copenhagen. From floating saunas and spa environments to breathwork, aromatherapy and modern Nordic wellness culture, we curate destinations and rituals designed for restoration and balance."),
            ("h2", "Nordic wellness culture"),
            ("p", "Nordic wellness culture is rooted in simplicity, ritual and recovery. Copenhagen's modern sauna environments combine heat therapy, cold immersion and intentional relaxation to create restorative experiences for both body and mind."),
            ("h2", "Cold water therapy"),
            ("p", "Cold water immersion has become an essential part of Scandinavian wellness rituals. Alternating between sauna heat and cold plunges helps stimulate circulation, improve recovery and create a deep sense of mental clarity and calm."),
            ("img", "cold-plunge", "Cold plunge after sauna in Copenhagen"),
            ("h2", "Recovery spaces"),
            ("p", "Premium wellness destinations across Copenhagen are redefining modern recovery culture. From waterfront saunas to immersive spa environments, these spaces focus on nervous system regulation, relaxation and intentional self-care rituals."),
            ("h2", "Rituals & self care"),
            ("p", "Modern sauna rituals often combine aromatherapy, guided breathwork and mindfulness practices. These immersive experiences create a deeper connection between wellness, recovery and everyday slow living."),
            ("img", "dock-sunset", "Saunagus, aromatherapy and breathwork ritual in Copenhagen"),
        ],
        related=["/sauna-culture", "/the-rise-of-nordic-recovery-culture", "/best-sauna-destinations-copenhagen"]),

    "/worldwide-sauna-culture": dict(
        title="Why Sauna Culture Is Exploding Worldwide",
        seo="Why Sauna Culture Is Exploding Worldwide | Sauna Addict",
        desc="Why sauna culture, saunagus, cold plunges and Nordic wellness have become a global trend, from Finland and Copenhagen to London, Berlin and New York.",
        dek="From Finland to Australia: why sauna has become one of the world's fastest-growing wellness movements.",
        image="sauna-sea-view", cat="Sauna culture",
        blocks=[
            ("p", "Over the last few years, sauna culture has evolved from an old Nordic tradition into a global wellness movement. What was once mainly associated with Finland and Scandinavian winter rituals is now becoming part of modern lifestyle culture in cities like Copenhagen, London, Berlin and New York."),
            ("h2", "A worldwide wellness trend"),
            ("p", "Sauna culture is no longer limited to traditional Nordic countries. Cities like Copenhagen, Berlin, London, New York and Los Angeles have embraced heat therapy, cold plunges and guided wellness rituals as part of a new lifestyle movement."),
            ("p", "The modern sauna experience combines recovery, mindfulness, architecture and social connection. What once felt niche is now becoming integrated into fashion, hospitality, fitness and luxury wellness culture worldwide."),
            ("quote", "The sauna is no longer just about heat. It has become a social wellness movement."),
            ("h2", "Why people are drawn to sauna rituals"),
            ("p", "Sauna culture has evolved into a global movement centered around recovery, connection, architecture and mindful living. As more people seek slower and more intentional lifestyles, sauna rituals continue shaping the future of modern wellness culture worldwide."),
        ],
        related=["/the-rise-of-nordic-recovery-culture", "/the-hottest-sauna-sessions-in-copenhagen-right-now", "/why-copenhagen-became-europes-sauna-capital"]),

    "/best-sauna-destinations-copenhagen": dict(
        title="Best Sauna Destinations in Copenhagen",
        seo="Best Saunas in Copenhagen: Floating Saunas & Saunagus Destinations | Sauna Addict",
        desc="The best sauna destinations in Copenhagen: floating saunas, waterfront wellness spaces, cold plunges and guided saunagus rituals, curated by Sauna Addict.",
        dek="Carefully curated sauna destinations, floating saunas and Nordic wellness spaces across Copenhagen.",
        image="ladder", cat="Destinations",
        blocks=[
            ("p", "From modern waterfront saunas and cold plunge experiences to guided sauna rituals and Scandinavian recovery culture, Sauna Addict explores the city's most inspiring sauna destinations."),
            ("h2", "Why Copenhagen is a global sauna destination"),
            ("p", "Copenhagen has become one of Europe's leading destinations for modern sauna culture. The combination of waterfront architecture, cold water immersion, Nordic wellness traditions and social sauna rituals has created a unique recovery culture across the city."),
            ("p", "From floating saunas and harbor baths to guided saunagus experiences and minimalist wellness spaces, Copenhagen blends Scandinavian design with deep relaxation and modern wellbeing."),
            ("h2", "Social Sauna, Papirøen"),
            ("p", "Located in the heart of Copenhagen's waterfront district, Social Sauna at Papirøen has become one of the city's leading destinations for modern Nordic sauna culture and guided saunagus rituals. The experience combines waterfront cold plunges, heat therapy, community and recovery-focused sauna ceremonies in a contemporary architectural setting directly by the harbor."),
            ("p", "Social Sauna stands out for combining modern Scandinavian wellness culture with authentic sauna rituals and social recovery experiences. It is one of the most accessible and visually inspiring sauna destinations for both locals and international visitors."),
            ("facts", [("Location", "Papirøen, Copenhagen"), ("Experience", "Guided saunagus & waterfront recovery"), ("Best for", "Cold plunges, social sauna rituals and Nordic wellness experiences")]),
            ("img", "social-sauna", "Social Sauna Papirøen on the Copenhagen waterfront"),
            ("h2", "Waterfront sauna luxury at Glaecier"),
            ("p", "Glaecier Sauna combines modern Nordic architecture with immersive waterfront wellness in Copenhagen. Located directly by the harbor, the floating sauna experience blends heat therapy, cold plunges and panoramic sunset views into one of the city's most aesthetic sauna destinations."),
            ("p", "Glaecier stands out for its unique floating sauna experience and strong connection to Copenhagen's waterfront culture. Natural wood interiors, open water surroundings and carefully designed recovery spaces create a refined Scandinavian wellness atmosphere."),
            ("facts", [("Location", "Copenhagen waterfront"), ("Experience", "Floating sauna, cold plunges & Nordic wellness rituals"), ("Best for", "Luxury sauna experiences, waterfront recovery and modern Scandinavian wellness")]),
            ("h2", "Scandic CPH Strandpark spa & sauna"),
            ("p", "Located just outside central Copenhagen by the coastline, Scandic CPH Strandpark offers a peaceful Nordic spa and sauna experience focused on relaxation, wellness and recovery. The hotel combines Scandinavian hospitality with modern wellness facilities, sea views and calming spa environments inspired by Nordic bathing culture."),
            ("p", "The sauna facilities are designed for relaxation and recovery, making the destination ideal for guests searching for wellness weekends, spa escapes and restorative sauna experiences near the city."),
            ("facts", [("Location", "Scandic CPH Strandpark, Copenhagen coastline"), ("Experience", "Nordic spa, sauna & wellness retreat"), ("Best for", "Spa weekends, sauna relaxation and Scandinavian wellness experiences")]),
            ("img", "scandic", "Nordic spa and sauna at Scandic CPH Strandpark"),
            ("h2", "The Water House, Papirøen"),
            ("p", "Located on Copenhagen's Paper Island waterfront, The Water House offers a modern wellness destination centered around heat therapy, cold water immersion and Scandinavian bathing culture. Minimalist Nordic architecture and panoramic harbor views combine luxury spa experiences with calm social wellness rituals in the heart of the city."),
            ("p", "It is one of Copenhagen's most visually inspiring wellness destinations and ideal for visitors seeking a calm, luxurious and design-driven sauna experience close to the city center."),
            ("facts", [("Location", "Paper Island (Papirøen), Copenhagen waterfront"), ("Experience", "Luxury spa, sauna rituals & cold water recovery"), ("Best for", "Nordic wellness, relaxation, design lovers and waterfront recovery rituals")]),
            ("img", "water-house", "The Water House on Paper Island, Copenhagen"),
        ],
        related=["/why-copenhagen-became-europes-sauna-capital", "/the-hottest-sauna-sessions-in-copenhagen-right-now", "/sauna-culture"]),

    "/why-copenhagen-became-europes-sauna-capital": dict(
        title="Why Copenhagen Became Europe's Sauna Capital",
        seo="Why Copenhagen Became Europe's Sauna Capital | Sauna Addict",
        desc="Why Copenhagen has become one of Europe's leading sauna cities: waterfront saunas, cold plunges, Nordic wellness culture and modern saunagus rituals.",
        dek="Waterfront living, Nordic architecture, cold water immersion and guided saunagus rituals in one city.",
        image="floating", cat="Sauna culture",
        blocks=[
            ("p", "Copenhagen has rapidly become one of Europe's leading destinations for modern sauna culture. The city combines waterfront living, Nordic architecture, cold water immersion and guided saunagus rituals into a unique wellness experience attracting both locals and international visitors."),
            ("quote", "Copenhagen transformed sauna culture into an urban lifestyle movement."),
            ("h2", "Nordic wellness culture"),
            ("p", "Copenhagen's sauna culture is deeply connected to the city's waterfront lifestyle and Nordic approach to wellbeing. Across the city, modern floating saunas, harbor baths and cold plunge rituals have transformed recovery into a daily social activity rather than a luxury reserved for spas."),
            ("p", "The combination of cold water immersion, guided saunagus rituals and minimalist Scandinavian design has created a new wellness movement attracting both locals and international visitors."),
            ("p", "Unlike traditional spa culture, Copenhagen's sauna scene feels social, urban and deeply integrated into everyday life. Many people use sauna rituals for nervous system recovery, stress reduction and digital detox while also connecting with community."),
            ("img", "hero-swim", "Sea dip after saunagus in Copenhagen"),
            ("h2", "Why saunagus became so popular"),
            ("p", "Saunagus has evolved from a traditional heat ritual into a modern sensory wellness experience. In Copenhagen, guided sauna sessions often combine aromatherapy, music, breathwork and intense heat transitions designed to regulate the nervous system and create deep physical recovery."),
            ("p", "The experience has especially resonated with younger generations seeking alternatives to nightlife and overstimulation. Sauna rituals now function as social spaces where people gather around intentional wellness experiences instead of alcohol-centered environments."),
            ("p", "This shift reflects a broader global wellness trend where recovery, mindfulness and cold exposure are becoming central parts of modern lifestyle culture."),
        ],
        related=["/the-rise-of-nordic-recovery-culture", "/why-young-people-are-obsessed-with-saunagus", "/the-hottest-sauna-sessions-in-copenhagen-right-now"]),

    "/the-rise-of-nordic-recovery-culture": dict(
        title="The Rise of Nordic Recovery Culture",
        seo="The Rise of Nordic Recovery Culture: Sauna, Cold Plunges & Slow Living | Sauna Addict",
        desc="How Nordic recovery culture turned sauna rituals, cold plunges and nervous system recovery into a global lifestyle movement.",
        dek="How cold plunges, sauna rituals and nervous system recovery became part of modern Scandinavian lifestyle culture.",
        image="sauna-sea-view", cat="Wellness & recovery",
        blocks=[
            ("p", "Over the last decade, Nordic recovery culture has evolved from a local Scandinavian tradition into a global wellness movement. What was once associated with winter bathing clubs and traditional Finnish saunas is now becoming part of modern lifestyle culture across Copenhagen, Stockholm, Berlin, London and New York."),
            ("p", "The movement centers around nervous system recovery, cold water immersion, heat therapy and intentional wellness rituals designed to reduce stress and reconnect people with slower living."),
            ("h2", "Why people are seeking recovery"),
            ("p", "Modern lifestyles are increasingly dominated by overstimulation, screens and stress. Sauna rituals and cold plunges offer a physical contrast to fast-paced urban living by creating intentional moments of silence, heat and discomfort."),
            ("p", "Many people now use sauna culture as a form of mental recovery. The combination of intense heat and cold exposure helps regulate the nervous system while creating a meditative physical experience."),
            ("p", "Unlike traditional luxury wellness, Nordic recovery culture feels accessible, social and connected to nature."),
            ("quote", "Recovery has become the new luxury."),
            ("h2", "The social side of sauna culture"),
            ("p", "Sauna culture is no longer only about physical recovery. Across Scandinavia and especially in Copenhagen, saunas have become modern social spaces where people gather around intentional experiences rather than nightlife and alcohol."),
            ("p", "Floating saunas, guided saunagus rituals and community cold plunges are creating new forms of connection centered around wellbeing and mindfulness. For many younger generations, sauna culture represents balance, presence and modern ritual in an otherwise overstimulated world."),
        ],
        related=["/why-copenhagen-became-europes-sauna-capital", "/why-young-people-are-obsessed-with-saunagus", "/wellness-recovery"]),

    "/why-young-people-are-obsessed-with-saunagus": dict(
        title="Why Young People Are Obsessed With Saunagus",
        seo="Why Young People Are Obsessed With Saunagus | Sauna Addict",
        desc="Why saunagus rituals attract younger generations through wellness, music, recovery and community, and why sauna is replacing nightlife.",
        dek="Why sauna rituals are becoming the new social movement replacing nightlife and overstimulation.",
        image="heat-red", cat="Sauna culture",
        blocks=[
            ("p", "Across Copenhagen and major European cities, saunagus has rapidly evolved into one of the most talked-about wellness experiences among younger generations."),
            ("p", "What was once seen as a traditional Nordic heat ritual is now attracting creatives, wellness seekers and urban communities searching for alternatives to nightlife culture. Modern saunagus sessions combine aromatherapy, music, guided heat rituals and cold plunges into immersive sensory experiences focused on recovery and presence."),
            ("h2", "From nightlife to wellness culture"),
            ("p", "Many younger people are replacing overstimulating nightlife environments with wellness-focused social experiences. Sauna rituals offer community, music and atmosphere while also supporting physical and mental wellbeing."),
            ("p", "In Copenhagen, social saunas and floating wellness spaces have become gathering points where people connect through intentional experiences centered around recovery rather than consumption. This shift reflects broader lifestyle trends prioritizing mindfulness, health and nervous system regulation."),
            ("quote", "Saunagus has become the new social ritual."),
            ("h2", "The rise of immersive sauna experiences"),
            ("p", "Modern saunagus is increasingly inspired by music, performance and sensory design. Sessions often include techno music, ambient soundscapes, breathwork and theatrical heat rituals designed to create emotional intensity and deep relaxation."),
            ("p", "This new wave of sauna culture has transformed traditional heat therapy into immersive wellness experiences attracting international attention."),
            ("img", "heat-party", "Immersive saunagus session with coloured light and steam"),
        ],
        related=["/the-hottest-sauna-sessions-in-copenhagen-right-now", "/the-rise-of-nordic-recovery-culture", "/why-copenhagen-became-europes-sauna-capital"]),

    "/the-hottest-sauna-sessions-in-copenhagen-right-now": dict(
        title="The Hottest Sauna Sessions in Copenhagen Right Now",
        seo="The Hottest Sauna Sessions in Copenhagen: Techno Gus & Waterfront Rituals | Sauna Addict",
        desc="Copenhagen's most popular sauna rituals right now: immersive techno gus, waterfront saunagus sessions and modern Nordic wellness experiences.",
        dek="From immersive techno gus to waterfront rituals: Copenhagen's most talked-about sauna experiences.",
        image="techno-gus", cat="Destinations",
        blocks=[
            ("p", "Copenhagen has rapidly become one of Europe's leading cities for modern sauna culture. Across the harbor, floating saunas and guided wellness rituals are redefining how people experience recovery, community and social wellness."),
            ("p", "From immersive techno gus sessions to minimalist Nordic rituals, the city now offers a wide range of sauna experiences attracting both locals and international visitors."),
            ("h2", "Techno gus & immersive heat rituals"),
            ("p", "One of the fastest-growing trends within Copenhagen's sauna culture is the rise of immersive saunagus experiences combining music, lighting and performance-based rituals."),
            ("p", "Sessions inspired by techno culture and sensory wellness are creating entirely new interpretations of traditional sauna ceremonies. Intense heat transitions, synchronized music and guided aromatherapy transform the sauna into a deeply atmospheric experience."),
            ("h2", "Waterfront wellness experiences"),
            ("p", "Copenhagen's harbor environment plays a central role in the city's sauna identity. Many sauna spaces are located directly on the waterfront, allowing guests to transition between intense heat and cold sea plunges within seconds."),
            ("p", "The combination of Nordic architecture, open water and recovery rituals creates a wellness atmosphere unique to the city."),
            ("quote", "Copenhagen has transformed sauna culture into a modern lifestyle movement."),
            ("h2", "The future of sauna culture"),
            ("p", "Sauna culture in Copenhagen continues to evolve beyond traditional wellness spaces. Modern sauna rituals are increasingly becoming part of cultural events, social gatherings and creative communities focused on recovery and connection."),
            ("p", "As global interest in Nordic wellness grows, Copenhagen is positioning itself as one of the world's leading destinations for contemporary sauna experiences."),
        ],
        related=["/why-copenhagen-became-europes-sauna-capital", "/why-young-people-are-obsessed-with-saunagus", "/best-sauna-destinations-copenhagen"]),
}


def _blocks(blocks):
    out = ""
    for b in blocks:
        t = b[0]
        if t == "p":
            out += f"<p>{e(b[1])}</p>"
        elif t == "h2":
            aid = f' id="{b[2]}"' if len(b) > 2 else ""
            out += f"<h2{aid}>{e(b[1])}</h2>"
        elif t == "quote":
            out += f"<blockquote>{e(b[1])}</blockquote>"
        elif t == "img":
            out += f'<figure><img src="{img(b[1])}" alt="{e(b[2])}" loading="lazy"></figure>'
        elif t == "photo":
            c = CREDITS[b[1]]
            out += f'<figure><img src="{img("spot-" + b[1], 960)}" alt="" loading="lazy"><figcaption class="credit">Photo: <a href="{c["page"]}" rel="nofollow noopener" target="_blank">{e(c["artist"])}, {e(c["license"])}</a></figcaption></figure>'
        elif t == "cta":
            out += cta_box()
        elif t == "facts":
            out += '<dl class="facts">' + "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in b[1]) + "</dl>"
    return out


def teaser(path):
    a = ARTICLES[path]
    return (a["title"], a["dek"], path, a["image"])


def article(path):
    a = ARTICLES[path]
    body = f'''<article class="article">
<section class="pagehead band pad"><div class="narrow"><div class="crumbs"><a href="/">Home</a> / <a href="/sauna-guide">Sauna guide</a> / {e(a["cat"])}</div><h1>{e(a["title"])}</h1><p class="dek" style="color:#c9d4d2">{e(a["dek"])}</p></div></section>
<div class="pad"><div class="wrap" style="margin-top:-1px"><img src="{img(a["image"], 2500)}" alt="" style="width:100%;max-height:620px;object-fit:cover"></div></div>
<section class="band pad"><div class="narrow prose">{_blocks(a["blocks"])}
<div class="notice" style="margin-top:48px"><b>Bring your team or group to a guided saunagus.</b> We find the venue and sauna master. <a href="/corporate-sauna-copenhagen">Corporate wellness</a> · <a href="/saunagus-copenhagen">Private saunagus</a></div>
</div></section></article>'''
    body += teasers("Related reading", "More from the Sauna Addict journal.", [teaser(r) for r in a["related"]], cls="warm")
    schema = [{"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
               "image": img(a["image"]) if img(a["image"]).startswith("http") else SITE + img(a["image"]),
               "author": {"@type": "Organization", "name": "Sauna Addict"}, "publisher": {"@id": SITE + "/#org"},
               "mainEntityOfPage": SITE + path},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                  {"@type": "ListItem", "position": 2, "name": "Sauna guide", "item": SITE + "/sauna-guide"},
                  {"@type": "ListItem", "position": 3, "name": a["title"], "item": SITE + path}]}]
    return page(path, a["seo"], a["desc"], body, og_image=a["image"], schema=schema)


def guide():
    p = "/sauna-guide"
    body = pagehead("The Sauna Guide",
                    "Nordic sauna culture, cold plunges, contrast therapy, breathwork, recovery rituals and the best sauna destinations in Copenhagen.")
    order = ["/most-scenic-saunas-scandinavia", "/best-sauna-destinations-copenhagen", "/why-copenhagen-became-europes-sauna-capital", "/the-hottest-sauna-sessions-in-copenhagen-right-now",
             "/sauna-culture", "/wellness-recovery", "/the-rise-of-nordic-recovery-culture",
             "/why-young-people-are-obsessed-with-saunagus", "/worldwide-sauna-culture"]
    body += teasers("Latest guides", "Created as an editorial wellness platform, the guide combines Scandinavian bathing traditions with modern recovery culture.", [teaser(x) for x in order])
    body += teasers("Sauna at work", "Guides for companies and teams.", [
        ("Sauna team building", "A different way to connect your team.", "/team-building-sauna-copenhagen", "teambuilding"),
        ("Employee wellbeing", "Why more companies offer sauna as an employee benefit.", "/employee-wellbeing", "wellbeing"),
        ("Executive wellness", "Why leaders need recovery too.", "/executive-wellness-copenhagen", "executive")], cls="warm")
    return page(p, "The Sauna Guide: Saunagus, Cold Plunges & Best Saunas in Copenhagen | Sauna Addict",
                "Guides to Nordic sauna culture, saunagus, cold plunges, contrast therapy and the best sauna destinations in Copenhagen.",
                body, og_image="floating")


PAGES = [guide] + [(lambda p=p: article(p)) for p in ARTICLES]
