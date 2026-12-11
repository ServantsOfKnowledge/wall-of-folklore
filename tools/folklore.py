"""Hand-picked list of language, folklore and oral-history archives for the Wall. Writes data/folklore.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are city or building level. Event months are the usual month; `when` is only set where a dated
announcement was checked. Ongoing ways to take part have no month.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

OPEN = E('Open to researchers and listeners', 'open')
LISTEN = E('Listen to recordings online', 'online')
MUSEUM = E('Open to visitors', 'open')

A = [
 # South Asia
 ('ciil', 'Central Institute of Indian Languages', 'language', 'Mysuru', 'India', SA, 12.3134, 76.6283, 1969, 'https://www.ciil.org',
  'India’s national institute for its many languages, with a mandate to document the smaller and endangered ones.', [OPEN, E('Bharatavani: books and dictionaries in Indian languages', 'online', u='https://bharatavani.in')]),
 ('kjv', 'Karnataka Janapada Vishwavidyalaya', 'folklore', 'Gotagodi', 'India', SA, 14.7900, 75.3900, 2011, None,
  'A university devoted to folklore, in Gotagodi near Shiggaon, teaching and recording the folk arts of Karnataka.', [OPEN]),
 ('janapada-loka', 'Janapada Loka', 'museum', 'Ramanagara', 'India', SA, 12.7000, 77.2700, None, None,
  'An open-air folk museum on the Bengaluru–Mysuru road, set up by the Karnataka Janapada Parishat, with tools, masks, puppets and a folk theatre.', [MUSEUM, E('Folk performances on festival days', 'festival')]),
 ('rrc', 'Regional Resources Centre for Folk Performing Arts', 'folklore', 'Udupi', 'India', SA, 13.3409, 74.7421, 1982, None,
  'An archive of Tulu and Kannada folk epics, Yakshagana and spirit-worship rituals at MGM College, Udupi.', [OPEN]),
 ('nfsc', 'National Folklore Support Centre', 'folklore', 'Chennai', 'India', SA, 13.0330, 80.2500, 1997, 'https://www.indianfolklore.org',
  'A folklore library, archive and publisher in Chennai that works with folk artists and scholars across India.', [OPEN, E('Indian Folklife journal online', 'online')]),
 ('arce', 'Archives and Research Centre for Ethnomusicology', 'music', 'Gurugram', 'India', SA, 28.4600, 77.0300, 1982, None,
  'The American Institute of Indian Studies’ sound archive: field recordings of Indian music, ritual and oral epic.', [OPEN, LISTEN]),
 ('ignca', 'IGNCA Janapada Sampada', 'folklore', 'New Delhi', 'India', SA, 28.6150, 77.2140, 1987, 'https://ignca.gov.in',
  'The division of the Indira Gandhi National Centre for the Arts that records folk and tribal life, alongside its cultural archives.', [OPEN, E('Exhibitions and talks', 'exhibition')]),
 ('sna', 'Sangeet Natak Akademi Archive', 'music', 'New Delhi', 'India', SA, 28.6230, 77.2340, 1952, 'https://www.sangeetnatak.gov.in',
  'India’s national academy of music, dance and drama, with decades of audio and video of folk and classical performers.', [OPEN]),
 ('rupayan', 'Rupayan Sansthan', 'folklore', 'Jodhpur', 'India', SA, 26.2389, 73.0243, 1960, None,
  'The Rajasthan Institute of Folklore, started by Komal Kothari with the poet Vijaydan Detha to record the songs and stories of Rajasthan.', [OPEN]),
 ('bhasha', 'Bhasha Research and Publication Centre', 'language', 'Vadodara', 'India', SA, 22.3072, 73.1812, 1996, None,
  'Started by Ganesh Devy to work with Adivasi and nomadic communities; it led the People’s Linguistic Survey of India.', [OPEN]),
 ('adivasi-academy', 'Adivasi Academy', 'community', 'Tejgadh', 'India', SA, 22.3000, 74.0200, 1999, None,
  'A learning centre run with Adivasi communities in eastern Gujarat, with a museum of tribal life and a school of tribal languages.', [MUSEUM]),
 ('kfa', 'Kerala Folklore Academy', 'folklore', 'Kannur', 'India', SA, 11.8745, 75.3704, 1995, None,
  'Kerala’s state academy for folk arts, close to the home of Theyyam, with a folklore museum.', [MUSEUM, E('Theyyam season in north Kerala', 'festival', 12)]),
 ('pari', 'People’s Archive of Rural India', 'digital', 'Mumbai', 'India', SA, 19.0760, 72.8777, 2014, 'https://ruralindiaonline.org',
  'A living journal and archive of rural India started by P. Sainath, written, filmed and recorded in many Indian languages.', [E('Read, watch and listen online', 'online'), E('Write, film or translate for PARI', 'volunteer')]),
 ('imp', 'Indian Memory Project', 'oral', 'Bengaluru', 'India', SA, 12.9716, 77.5946, 2010, 'https://www.indianmemoryproject.com',
  'An online archive of family photographs and letters, each with the story behind it, told by the families themselves.', [E('Send in a family photograph and its story', 'volunteer')]),
 ('aim', 'Archive of Indian Music', 'music', 'Bengaluru', 'India', SA, 12.9716, 77.5946, None, 'https://archiveofindianmusic.org',
  'A digital archive of early Indian gramophone records, restored and free to listen to.', [LISTEN]),
 ('dbcic', 'Don Bosco Centre for Indigenous Cultures', 'museum', 'Shillong', 'India', SA, 25.5700, 91.8900, None, None,
  'A seven-floor museum of the peoples of Northeast India, their languages, crafts and ways of life.', [MUSEUM]),
 ('lokvirsa', 'Lok Virsa', 'museum', 'Islamabad', 'Pakistan', SA, 33.6900, 73.0700, 1974, 'https://lokvirsa.gov.pk',
  'Pakistan’s National Institute of Folk and Traditional Heritage, with a heritage museum and an archive of folk music.', [MUSEUM, E('Lok Mela, the folk festival', 'festival', 10)]),
 ('bangla-academy', 'Bangla Academy Folklore Archive', 'folklore', 'Dhaka', 'Bangladesh', SA, 23.7330, 90.3980, 1955, 'https://banglaacademy.gov.bd',
  'The academy born of the Bengali language movement, with a folklore division that has collected Bengali tales and songs since the 1950s.', [E('Amar Ekushey Book Fair, around Language Movement Day', 'festival', 2)]),
 # East and Southeast Asia
 ('minpaku', 'National Museum of Ethnology', 'museum', 'Suita', 'Japan', EA, 34.8110, 135.5330, 1974, 'https://www.minpaku.ac.jp',
  'Minpaku, a museum and research institute of the world’s peoples in Expo ’70 Commemorative Park, with a large sound and video library.', [MUSEUM]),
 ('upopoy', 'Upopoy National Ainu Museum', 'language', 'Shiraoi', 'Japan', EA, 42.5550, 141.3550, 2020, 'https://ainu-upopoy.jp',
  'A national museum and park of the Ainu people on Lake Poroto, where the Ainu language comes first on every sign.', [MUSEUM, E('Ainu song and dance performances', 'festival')]),
 # Europe
 ('nfc', 'National Folklore Collection', 'folklore', 'Dublin', 'Ireland', EU, 53.3080, -6.2230, 1935, 'https://www.ucd.ie/irishfolklore',
  'The archive of the Irish Folklore Commission at University College Dublin: tales, songs, customs and lore from every parish in Ireland.', [OPEN, E('Dúchas: read the collections online and help transcribe', 'volunteer', u='https://www.duchas.ie')]),
 ('sss', 'School of Scottish Studies Archives', 'folklore', 'Edinburgh', 'United Kingdom', EU, 55.9440, -3.1880, 1951, 'https://www.ed.ac.uk/information-services/library-museum-gallery/crc/collections/sssa',
  'Recordings of Gaelic, Scots and Northern Isles songs and stories, gathered by fieldworkers at the University of Edinburgh since 1951.', [OPEN, E('Tobar an Dualchais: listen online', 'online', u='https://www.tobarandualchais.co.uk')]),
 ('bl-sound', 'British Library Sound Archive', 'music', 'London', 'United Kingdom', EU, 51.5299, -0.1277, 1955, 'https://sounds.bl.uk',
  'One of the largest sound archives in the world, with wildlife, oral history, dialect and world-music recordings.', [OPEN, LISTEN]),
 ('st-fagans', 'St Fagans National Museum of History', 'museum', 'Cardiff', 'United Kingdom', EU, 51.4867, -3.2717, 1948, 'https://museum.wales/stfagans',
  'An open-air museum of Welsh life, with buildings rebuilt from across Wales and an archive of Welsh dialect and folk recordings.', [MUSEUM]),
 ('ulster', 'Ulster Folk Museum', 'museum', 'Cultra', 'United Kingdom', EU, 54.6490, -5.8130, 1958, 'https://www.nmni.com',
  'Farms, cottages and a whole town street from Ulster around 1900, rebuilt in the grounds of Cultra Manor.', [MUSEUM]),
 ('phonogrammarchiv', 'Phonogrammarchiv, Austrian Academy of Sciences', 'music', 'Vienna', 'Austria', EU, 48.2100, 16.3700, 1899, 'https://www.oeaw.ac.at/phonogrammarchiv',
  'The oldest sound archive in the world, founded to record languages, dialects and music before they changed.', [OPEN]),
 ('berlin-phon', 'Berlin Phonogramm-Archiv', 'music', 'Berlin', 'Germany', EU, 52.5180, 13.4020, 1900, 'https://www.smb.museum',
  'Wax-cylinder recordings of music and speech from all over the world, kept by the Ethnological Museum of Berlin.', [OPEN]),
 ('elar', 'Endangered Languages Archive', 'language', 'Berlin', 'Germany', EU, 52.5140, 13.3920, 2002, 'https://www.elararchive.org',
  'A digital archive of recordings of endangered languages made by linguists and communities, begun at SOAS London.', [LISTEN]),
 ('grimmwelt', 'GRIMMWELT Kassel', 'museum', 'Kassel', 'Germany', EU, 51.3110, 9.4920, 2015, 'https://www.grimmwelt.de',
  'A museum of the Brothers Grimm, their fairy tales and their great German dictionary, on the Weinberg in Kassel.', [MUSEUM]),
 ('tla', 'The Language Archive', 'language', 'Nijmegen', 'Netherlands', EU, 51.8180, 5.8570, None, 'https://archive.mpi.nl',
  'The Max Planck Institute for Psycholinguistics’ archive of recordings of languages from around the world, many of them endangered.', [LISTEN]),
 ('sks', 'Finnish Literature Society Archives', 'folklore', 'Helsinki', 'Finland', EU, 60.1700, 24.9500, 1831, 'https://www.finlit.fi',
  'The society that published the Kalevala, with one of the world’s largest folklore archives.', [OPEN, E('Kalevala Day (28 February)', 'festival', 2)]),
 ('efa', 'Estonian Folklore Archives', 'folklore', 'Tartu', 'Estonia', EU, 58.3800, 26.7200, 1927, 'https://www.folklore.ee',
  'Runic songs, tales and beliefs collected since the 19th century, at the Estonian Literary Museum in Tartu.', [OPEN]),
 ('nfs', 'Norwegian Folklore Archives', 'folklore', 'Oslo', 'Norway', EU, 59.9400, 10.7200, 1914, None,
  'Norsk folkeminnesamling at the University of Oslo, built on the tales gathered by Asbjørnsen and Moe.', [OPEN]),
 ('norsk-folkemuseum', 'Norsk Folkemuseum', 'museum', 'Oslo', 'Norway', EU, 59.9070, 10.6850, 1894, 'https://norskfolkemuseum.no',
  'An open-air museum on Bygdøy with farmsteads from every part of Norway and a stave church from Gol.', [MUSEUM]),
 ('isof', 'Institute for Language and Folklore', 'language', 'Uppsala', 'Sweden', EU, 59.8586, 17.6389, 2006, 'https://www.isof.se',
  'Sweden’s state agency for its languages, dialects, place-names and folklore, with archives going back a century.', [OPEN, E('Read the folk tale archive online', 'online')]),
 ('skansen', 'Skansen', 'museum', 'Stockholm', 'Sweden', EU, 59.3260, 18.1040, 1891, 'https://skansen.se',
  'Houses and farms from all over Sweden, brought to Djurgården by Artur Hazelius.', [MUSEUM, E('Midsummer at Skansen', 'festival', 6)]),
 ('pushkin-house', 'Phonogram Archive, Pushkin House', 'music', 'Saint Petersburg', 'Russia', EU, 59.9440, 30.3000, None, None,
  'The Institute of Russian Literature’s archive of folk song and speech on wax cylinders and tape.', [OPEN]),
 # North America
 ('afc', 'American Folklife Center', 'folklore', 'Washington', 'United States', NA, 38.8887, -77.0047, 1976, 'https://www.loc.gov/folklife',
  'The Library of Congress centre for folklife, home of the Archive of Folk Culture and of the Veterans History Project.', [OPEN, LISTEN, E('Record a veteran’s story', 'volunteer', u='https://www.loc.gov/programs/veterans-history-project')]),
 ('smithsonian-folklife', 'Smithsonian Center for Folklife and Cultural Heritage', 'music', 'Washington', 'United States', NA, 38.8880, -77.0260, 1967, 'https://folklife.si.edu',
  'Runs the Ralph Rinzler Archives and Smithsonian Folkways Recordings, and puts on a folklife festival on the National Mall.', [E('Smithsonian Folklife Festival, National Mall', 'festival', 6), E('Smithsonian Folkways: listen online', 'online', u='https://folkways.si.edu')]),
 ('storycorps', 'StoryCorps', 'oral', 'New York', 'United States', NA, 40.6900, -73.9900, 2003, 'https://storycorps.org',
  'Two people, a microphone and forty minutes: conversations recorded across the United States and kept at the Library of Congress.', [E('Record a conversation with the StoryCorps app', 'volunteer')]),
 ('ailla', 'Archive of the Indigenous Languages of Latin America', 'language', 'Austin', 'United States', NA, 30.2850, -97.7340, 2001, 'https://ailla.utexas.org',
  'Recordings and texts in Indigenous languages of Latin America, at the University of Texas at Austin.', [LISTEN]),
 ('anla', 'Alaska Native Language Archive', 'language', 'Fairbanks', 'United States', NA, 64.8570, -147.8200, None, 'https://www.uaf.edu/anla',
  'Records of all twenty Alaska Native languages at the University of Alaska Fairbanks, gathered since the 1960s.', [OPEN]),
 ('sfc', 'Southern Folklife Collection', 'music', 'Chapel Hill', 'United States', NA, 35.9100, -79.0500, 1989, 'https://library.unc.edu/wilson/sfc',
  'Blues, country, gospel and old-time recordings and papers at the University of North Carolina.', [OPEN]),
 ('kahaka', 'Ka Haka ʻUla O Keʻelikōlani College of Hawaiian Language', 'language', 'Hilo', 'United States', NA, 19.7000, -155.0800, 1997, 'https://hilo.hawaii.edu/khuok',
  'A college taught in Hawaiian, part of the movement that brought the language back from the edge.', [OPEN]),
 ('wikitongues', 'Wikitongues', 'digital', 'New York', 'United States', NA, 40.7128, -74.0060, 2014, 'https://wikitongues.org',
  'A volunteer project recording people speaking every language in the world, with oral histories in hundreds of languages.', [E('Record a speaker of your language', 'volunteer'), E('Watch the videos online', 'online')]),
 ('elp', 'Endangered Languages Project', 'digital', 'Honolulu', 'United States', NA, 21.3000, -157.8200, 2012, 'https://www.endangeredlanguages.com',
  'An online catalogue of the world’s endangered languages, kept with the University of Hawaiʻi at Mānoa.', [E('Find a language and add what you know', 'volunteer')]),
 ('living-tongues', 'Living Tongues Institute for Endangered Languages', 'language', 'Salem', 'United States', NA, 44.9400, -123.0300, 2005, 'https://livingtongues.org',
  'Helps speakers of endangered languages make their own dictionaries and recordings, with partners in India and elsewhere.', [E('Talking Dictionaries online', 'online')]),
 ('partition-archive', '1947 Partition Archive', 'oral', 'Berkeley', 'United States', NA, 37.8716, -122.2727, 2010, 'https://www.1947partitionarchive.org',
  'Thousands of eyewitness stories of the 1947 Partition of India, recorded by volunteers around the world.', [E('Record a grandparent’s story', 'volunteer')]),
 ('munfla', 'Memorial University of Newfoundland Folklore and Language Archive', 'folklore', 'St. John’s', 'Canada', NA, 47.5730, -52.7330, 1968, 'https://www.mun.ca/folklore/munfla',
  'Songs, tales and the English and French dialects of Newfoundland and Labrador.', [OPEN]),
 # Latin America
 ('fonoteca', 'Fonoteca Nacional', 'music', 'Mexico City', 'Mexico', LA, 19.3500, -99.1600, 2008, 'https://www.fonotecanacional.gob.mx',
  'Mexico’s national sound archive, in a colonial house in Coyoacán, with recordings in Indigenous languages.', [OPEN, LISTEN]),
 ('edison-carneiro', 'Museu de Folclore Edison Carneiro', 'museum', 'Rio de Janeiro', 'Brazil', LA, -22.9260, -43.1760, 1968, None,
  'Brazil’s folklore museum, next to the Catete Palace, with festival costumes, toys, instruments and a folklore library.', [MUSEUM]),
 # Africa and the Middle East
 ('ilam', 'International Library of African Music', 'music', 'Makhanda', 'South Africa', AF, -33.3100, 26.5200, 1954, 'https://www.ru.ac.za/ilam',
  'Hugh Tracey’s collection of African music at Rhodes University, with instruments and a teaching programme.', [OPEN, LISTEN]),
 ('ifa', 'Israel Folktale Archives', 'folklore', 'Haifa', 'Israel', AF, 32.7610, 35.0190, 1955, None,
  'Tales told by people from every community that came to Israel, at the University of Haifa, named after Dov Noy.', [OPEN]),
 # Oceania
 ('paradisec', 'PARADISEC', 'language', 'Sydney', 'Australia', OC, -33.8880, 151.1900, 2003, 'https://www.paradisec.org.au',
  'The Pacific and Regional Archive for Digital Sources in Endangered Cultures: old field tapes saved and put online, in more than a thousand languages.', [LISTEN]),
 ('aiatsis', 'AIATSIS', 'language', 'Canberra', 'Australia', OC, -35.2930, 149.1210, 1964, 'https://aiatsis.gov.au',
  'The Australian Institute of Aboriginal and Torres Strait Islander Studies, keeper of a vast collection of recordings, films and languages.', [OPEN]),
 ('nga-taonga', 'Ngā Taonga Sound & Vision', 'music', 'Wellington', 'New Zealand', OC, -41.2900, 174.7800, 2014, 'https://www.ngataonga.org.nz',
  'New Zealand’s archive of radio, television, film and sound, with Māori recordings cared for with their families.', [LISTEN]),
 ('tttirm', 'Te Taura Whiri i te Reo Māori', 'language', 'Wellington', 'New Zealand', OC, -41.2865, 174.7762, 1987, 'https://www.tetaurawhiri.govt.nz',
  'The Māori Language Commission, set up when te reo Māori became an official language.', [E('Te Wiki o te Reo Māori, Māori Language Week', 'festival', 9)]),
]

# Run by a government, public university or public body; everything else is private (foundations, trusts, families, non-profits, companies).
GOV = {'ciil', 'kjv', 'rrc', 'ignca', 'sna', 'kfa', 'lokvirsa', 'bangla-academy', 'minpaku', 'upopoy', 'nfc', 'sss', 'bl-sound', 'st-fagans', 'ulster',
       'phonogrammarchiv', 'berlin-phon', 'tla', 'efa', 'nfs', 'isof', 'pushkin-house', 'afc', 'smithsonian-folklife', 'ailla', 'anla', 'sfc', 'kahaka', 'elp',
       'munfla', 'fonoteca', 'edison-carneiro', 'ilam', 'ifa', 'paradisec', 'aiatsis', 'tttirm'}

# Days for languages, stories and recordings everywhere.
DAYS = [
 E('International Mother Language Day (21 February)', 'day', 2, None, 'https://www.unesco.org/en/days/mother-language'),
 E('World Storytelling Day (20 March)', 'day', 3),
 E('International Day of the World’s Indigenous Peoples (9 August)', 'day', 8),
 E('World Folklore Day (22 August)', 'day', 8),
 E('International Translation Day (30 September)', 'day', 9),
 E('World Day for Audiovisual Heritage (27 October)', 'day', 10),
 E('International Decade of Indigenous Languages, 2022–2032', 'day'),
]

# One thing each archive keeps that a visitor would not expect: shown on the Treasures deck, Archive of the day and the back of each card.
TREASURE = {
    'nfc': 'The Schools’ Collection: stories and lore written down by some 50,000 schoolchildren from their elders in 1937–39.',
    'sks': 'The notes Elias Lönnrot made on his journeys to the rune singers, from which he made the Kalevala.',
    'phonogrammarchiv': 'Some of the earliest field recordings ever made, on its own Archiv-Phonograph, from 1899 on.',
    'berlin-phon': 'Some 16,000 wax cylinders recorded around the world from 1893 on, on UNESCO’s Memory of the World register.',
    'grimmwelt': 'The Grimms’ own copies of their fairy tales, full of handwritten notes, on UNESCO’s Memory of the World register.',
    'afc': 'Alan Lomax’s own collection of field recordings, made across the world from the 1930s on.',
    'pari': 'The Grindmill Songs: over 100,000 songs sung by women at the grinding stone in rural Maharashtra and Karnataka.',
    'ilam': 'Hugh Tracey’s field recordings, made across sub-Saharan Africa from the 1920s to the 1970s.',
    'rupayan': 'Komal Kothari’s recordings of Manganiyar and Langa musicians and of Rajasthan’s oral epics.',
    'skansen': 'It is the first open-air museum in the world, opened in 1891.',
    'ifa': 'Over 20,000 tales, each kept with the name of the teller and the land they came from.',
    'storycorps': 'Hundreds of thousands of recorded conversations, all kept at the Library of Congress.',
}

APPROX = {'imp': 'city', 'aim': 'city', 'wikitongues': 'city', 'elp': 'city', 'pari': 'city', 'kjv': 'city', 'janapada-loka': 'city', 'adivasi-academy': 'city'}

def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert not (set(GOV) - set(ids)), set(GOV) - set(ids)
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (set(TREASURE) - set(ids)), set(TREASURE) - set(ids)
    assert not (set(APPROX) - set(ids)), set(APPROX) - set(ids)
    kinds = {'language', 'oral', 'folklore', 'music', 'museum', 'digital', 'community'}  # = KINDS in app.js
    for r in rows:
        assert r['kind'] in kinds, r['id']
        if r['id'] in APPROX: r['approx'] = APPROX[r['id']]
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert (r['lat'] is None) == (r['lon'] is None) and (r['lat'] is None or (-90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180)), r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
    json.dump({'folklore': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'folklore archives', len({r['country'] for r in rows}), 'countries')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/folklore.json')
