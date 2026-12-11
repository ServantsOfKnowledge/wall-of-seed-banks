"""Hand-picked list of seed banks, gene banks and biobanks for the Wall. Writes data/seed-banks.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are city or building level. Event months are the usual month; `when` is only set where a dated
announcement was checked. Ongoing ways to visit or take part have no month. A url of None is filled from
Wikidata (P856) by tools/photos.py in the weekly refresh.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

KINDS = ('global', 'national', 'wild', 'community', 'biobank')
SWAP = E('Seed swaps and seed-saving workshops', 'workshop')
ORDER = E('Order or request seed online', 'online')
A = [
 # South Asia
 ('nbpgr', 'National Genebank, ICAR-NBPGR', 'national', 'New Delhi', 'India', SA, 28.6380, 77.1650, 1976, 'https://www.nbpgr.ernet.in',
  'India’s national genebank on the Pusa campus, keeping seeds of the country’s crops and their wild relatives in cold vaults, as a base collection for every Indian breeder.',
  [E('National Science Day open house at ICAR institutes', 'talks', 2)]),
 ('icrisat', 'ICRISAT Genebank', 'global', 'Patancheru', 'India', SA, 17.5110, 78.2760, 1979, 'https://www.icrisat.org',
  'The international genebank for the crops of the dry tropics: sorghum, pearl millet, chickpea, pigeonpea, groundnut and the small millets, shared free with farmers and breeders.',
  [E('Request seed samples for research and breeding', 'online')]),
 ('chang-la', 'Chang La Seed Vault', 'national', 'Chang La', 'India', SA, 34.0500, 77.9300, 2010, None,
  'A permafrost seed vault high on a Ladakh pass, set up by DRDO and NBPGR, where the cold keeps seeds without power.',
  []),
 ('navdanya', 'Navdanya Seed Bank and Biodiversity Farm', 'community', 'Dehradun', 'India', SA, 30.2700, 77.8400, 1987, 'https://navdanya.org',
  'The farm in the Doon valley where Navdanya keeps thousands of farmers’ varieties of rice, wheat, millets and pulses, and the hub of a network of community seed banks across India.',
  [SWAP, E('Courses at Bija Vidyapeeth, the earth university on the farm', 'workshop')]),
 ('dds', 'Deccan Development Society seed banks', 'community', 'Zaheerabad', 'India', SA, 17.6800, 77.6100, 1983, 'https://ddsindia.com',
  'Dalit women farmers’ community seed banks in the villages around Zaheerabad, keeping millets and pulses that the Green Revolution left behind.',
  [E('Mobile Biodiversity Festival, travelling through the villages with bullock carts of seed', 'festival', 1)]),
 ('bba', 'Beej Bachao Andolan', 'community', 'Jardhargaon', 'India', SA, 30.3700, 78.4000, None, None,
  'The Save the Seeds movement of Tehri Garhwal, started by farmers who went village to village to bring back the hill crops of barahnaja, twelve grains grown together.',
  [SWAP]),
 ('sahaja', 'Sahaja Samrudha', 'community', 'Bengaluru', 'India', SA, 12.9716, 77.5946, None, 'https://sahajasamrudha.org',
  'An organic farmers’ collective in Karnataka that runs community seed banks and seed fairs for native rice, millets, vegetables and tubers.',
  [E('Seed and food melas for native rice, millets and tubers', 'festival'), SWAP]),
 ('basudha', 'Basudha seed bank', 'community', 'Kerandiguda', 'India', SA, 19.1700, 83.4100, 1997, None,
  'A farm in the hills of Rayagada where ecologist Debal Deb and farmers grow out more than a thousand folk rice varieties every year and give the seed away.',
  []),
 ('nbagr', 'ICAR-National Bureau of Animal Genetic Resources', 'biobank', 'Karnal', 'India', SA, 29.7000, 76.9800, 1984, 'https://nbagr.icar.gov.in',
  'India’s animal gene bank, which records the country’s native breeds of cattle, buffalo, goats, sheep and poultry and freezes their semen and embryos.',
  []),
 ('lacones', 'LaCONES, CCMB', 'biobank', 'Hyderabad', 'India', SA, 17.3600, 78.4300, 1998, None,
  'The Laboratory for the Conservation of Endangered Species, which keeps a frozen gene bank of India’s wild animals and helps breed endangered ones.',
  []),
 ('ubinig', 'Nayakrishi Seed Wealth Centre', 'community', 'Tangail', 'Bangladesh', SA, 24.2500, 89.9200, 1990, 'https://ubinig.org',
  'The seed hut of Nayakrishi Andolon, the new agriculture movement of Bangladesh, where farming women keep and share thousands of local varieties.',
  [SWAP]),
 ('nagrc', 'National Agriculture Genetic Resources Centre', 'national', 'Lalitpur', 'Nepal', SA, 27.6500, 85.3200, 2010, None,
  'Nepal’s national genebank at Khumaltar, which also backs up the community seed banks in the hills.',
  []),
 ('pgrc-lk', 'Plant Genetic Resources Centre', 'national', 'Peradeniya', 'Sri Lanka', SA, 7.2700, 80.6000, 1988, None,
  'Sri Lanka’s genebank at Gannoruwa, keeping the island’s traditional rices, vegetables and their wild relatives.',
  []),
 # East and Southeast Asia
 ('kunming', 'Germplasm Bank of Wild Species', 'wild', 'Kunming', 'China', EA, 25.1400, 102.7400, 2007, None,
  'China’s bank for wild plants, at the Kunming Institute of Botany, collecting seeds from the most plant-rich corner of the country.',
  []),
 ('caas', 'National Crop Genebank of China', 'national', 'Beijing', 'China', EA, 39.9600, 116.3300, 1986, None,
  'The national long-term genebank of the Chinese Academy of Agricultural Sciences, one of the largest crop collections in the world.',
  []),
 ('naro', 'NARO Genebank', 'national', 'Tsukuba', 'Japan', EA, 36.0300, 140.1000, 1985, 'https://www.gene.affrc.go.jp',
  'Japan’s national genebank for plants, microbes and animals in the science city of Tsukuba.',
  [ORDER]),
 ('baekdudaegan', 'Baekdudaegan Global Seed Vault', 'global', 'Bonghwa', 'South Korea', EA, 36.9500, 128.9100, 2015, None,
  'A tunnel vault under a mountain at the Baekdudaegan National Arboretum, keeping back-up seeds of wild plants from around the world.',
  [E('The arboretum around it is open to visitors', 'open')]),
 ('rda', 'National Agrobiodiversity Center', 'national', 'Jeonju', 'South Korea', EA, 35.8300, 127.0600, None, None,
  'South Korea’s national crop genebank, run by the Rural Development Administration.',
  []),
 ('irri', 'International Rice Genebank, IRRI', 'global', 'Los Baños', 'Philippines', EA, 14.1700, 121.2500, 1977, 'https://www.irri.org',
  'The world’s largest collection of rice, from farmers’ fields and wild relatives in every rice-growing country, shared free with breeders.',
  [E('Request rice seed samples for research', 'online')]),
 ('worldveg', 'World Vegetable Center Genebank', 'global', 'Shanhua', 'Taiwan', EA, 23.1100, 120.3000, 1971, 'https://avrdc.org',
  'The largest public collection of vegetable seed in the world: tomatoes, peppers, eggplants, beans, gourds and leafy greens.',
  [ORDER]),
 # Europe
 ('svalbard', 'Svalbard Global Seed Vault', 'global', 'Longyearbyen', 'Norway', EU, 78.2360, 15.4910, 2008, 'https://www.seedvault.no',
  'The back-up of last resort for the world’s genebanks, dug into a mountain on an Arctic island where the permafrost keeps the seeds cold even if the power fails.',
  [E('Seed deposits a few times a year, shared online', 'online')]),
 ('msb', 'Millennium Seed Bank', 'wild', 'Ardingly', 'United Kingdom', EU, 51.0700, -0.0900, 2000, 'https://www.kew.org/wakehurst',
  'Kew’s seed bank for wild plants at Wakehurst, with partners in about a hundred countries. Visitors watch the scientists at work through the windows.',
  [E('Open daily with Wakehurst gardens; labs seen through the windows', 'open')]),
 ('vir', 'N. I. Vavilov All-Russian Institute of Plant Genetic Resources', 'national', 'Saint Petersburg', 'Russia', EU, 59.9330, 30.3080, 1894, 'https://www.vir.nw.ru',
  'The oldest seed bank in the world, built up by Nikolai Vavilov, who travelled five continents to collect crops and their wild relatives.',
  []),
 ('ipk', 'IPK Gatersleben Genebank', 'national', 'Gatersleben', 'Germany', EU, 51.8200, 11.2900, 1943, 'https://www.ipk-gatersleben.de',
  'Germany’s federal genebank, one of the largest in Europe, which still grows out its old wheats, barleys and beans in the fields every year.',
  [ORDER]),
 ('nordgen', 'NordGen', 'national', 'Alnarp', 'Sweden', EU, 55.6600, 13.0800, 1979, 'https://www.nordgen.org',
  'The shared genebank of the five Nordic countries, which also looks after the Svalbard Global Seed Vault.',
  [ORDER]),
 ('cgn', 'Centre for Genetic Resources, the Netherlands', 'national', 'Wageningen', 'Netherlands', EU, 51.9800, 5.6600, 1985, 'https://www.wur.nl/cgn',
  'The Dutch national genebank, with large collections of lettuce, potato, tomato and cabbage relatives.',
  [ORDER]),
 ('upm', 'César Gómez Campo Germplasm Bank', 'wild', 'Madrid', 'Spain', EU, 40.4400, -3.7300, 1966, None,
  'One of the first seed banks in the world for wild plants, started in 1966 at the Polytechnic University of Madrid.',
  []),
 ('hsl', 'Heritage Seed Library, Garden Organic', 'community', 'Ryton-on-Dunsmore', 'United Kingdom', EU, 52.3600, -1.4200, 1975, 'https://www.gardenorganic.org.uk',
  'A library of heirloom vegetables that can no longer be sold, kept alive by seed guardians who grow them out in their gardens and send seed to members.',
  [E('Become a seed guardian and grow out a rare variety', 'volunteer'), ORDER]),
 ('kokopelli', 'Kokopelli', 'community', 'Alès', 'France', EU, 44.1300, 4.0800, 1999, 'https://kokopelli-semences.fr',
  'An association that keeps and sells open-pollinated seeds of thousands of vegetables, and sends free seed to farming communities in poorer countries.',
  [ORDER]),
 ('arche-noah', 'Arche Noah', 'community', 'Schiltern', 'Austria', EU, 48.5200, 15.6300, 1990, 'https://www.arche-noah.at',
  'Austria’s Noah’s Ark for crops: a seed archive of thousands of old varieties and a show garden in Lower Austria.',
  [E('Show garden open in the growing season', 'open'), SWAP]),
 ('psr', 'ProSpecieRara', 'community', 'Basel', 'Switzerland', EU, 47.5500, 7.5900, 1982, 'https://www.prospecierara.ch',
  'A Swiss foundation that keeps rare breeds of animals and old varieties of fruit, vegetables and grain alive with a network of growers.',
  [E('Seedling markets each spring', 'festival', 5)]),
 ('frozen-ark', 'The Frozen Ark', 'biobank', 'Nottingham', 'United Kingdom', EU, 52.9400, -1.2000, 2004, 'https://www.frozenark.org',
  'A network that freezes DNA and living cells of endangered animals in zoos, museums and universities, so that their genes are not lost.',
  []),
 ('ukbiobank', 'UK Biobank', 'biobank', 'Stockport', 'United Kingdom', EU, 53.3900, -2.2000, 2006, 'https://www.ukbiobank.ac.uk',
  'Blood, urine and DNA samples and health records of half a million volunteers, open to researchers everywhere working on common diseases.',
  []),
 ('dsmz', 'DSMZ', 'biobank', 'Braunschweig', 'Germany', EU, 52.2700, 10.5300, 1969, 'https://www.dsmz.de',
  'The Leibniz Institute’s collection of microorganisms and cell cultures, one of the largest biological resource centres in the world.',
  [ORDER]),
 ('westerdijk', 'Westerdijk Fungal Biodiversity Institute', 'biobank', 'Utrecht', 'Netherlands', EU, 52.0900, 5.1700, 1904, 'https://wi.knaw.nl',
  'The world’s largest collection of living fungi, started in 1904 and named after Johanna Westerdijk, the first woman professor in the Netherlands.',
  [ORDER]),
 # North America
 ('nlgrp', 'National Laboratory for Genetic Resources Preservation', 'national', 'Fort Collins', 'United States', NA, 40.5700, -105.0800, 1958, None,
  'The US Department of Agriculture’s back-up vault for crops and livestock, with seeds, pollen, plant tissue and animal semen in liquid nitrogen.',
  []),
 ('sse', 'Seed Savers Exchange', 'community', 'Decorah', 'United States', NA, 43.3600, -91.8400, 1975, 'https://www.seedsavers.org',
  'A seed library of heirloom vegetables kept on Heritage Farm in Iowa, with a yearbook where members swap seed with each other.',
  [E('Conference and campout at Heritage Farm', 'festival', 7), E('Heritage Farm visitor centre and gardens', 'open'), ORDER]),
 ('nss', 'Native Seeds/SEARCH', 'community', 'Tucson', 'United States', NA, 32.2200, -110.9700, 1983, 'https://www.nativeseeds.org',
  'A seed bank of the crops of the American Southwest and northwest Mexico, grown for centuries by Native peoples, given free to Native farmers.',
  [ORDER]),
 ('frozen-zoo', 'Frozen Zoo, San Diego Zoo Wildlife Alliance', 'biobank', 'Escondido', 'United States', NA, 33.1000, -116.9900, 1975, 'https://science.sandiegozoo.org',
  'Frozen living cells of more than a thousand kinds of animals, kept in liquid nitrogen since 1975.',
  []),
 ('pgrc', 'Plant Gene Resources of Canada', 'national', 'Saskatoon', 'Canada', NA, 52.1300, -106.6300, 1970, None,
  'Canada’s national seed genebank, with large collections of cereals, oilseeds and their wild relatives.',
  []),
 ('cimmyt', 'CIMMYT Wheat and Maize Germplasm Bank', 'global', 'Texcoco', 'Mexico', NA, 19.5300, -98.8500, 1966, 'https://www.cimmyt.org',
  'The world’s largest collection of maize and wheat, at the research centre where Norman Borlaug bred the dwarf wheats of the Green Revolution.',
  [E('Request seed samples for research and breeding', 'online')]),
 # Latin America
 ('cip', 'International Potato Center Genebank', 'global', 'Lima', 'Peru', LA, -12.0800, -76.9500, 1971, 'https://cipotato.org',
  'The world’s largest collection of potatoes and sweet potatoes, kept as seed, in test tubes and frozen, and sent back to Andean farmers who lost their own.',
  []),
 ('potato-park', 'Parque de la Papa', 'community', 'Pisac', 'Peru', LA, -13.3700, -71.8600, 1998, 'https://parquedelapapa.org',
  'The Potato Park, where six Quechua communities in the Sacred Valley look after about 1,300 native potatoes in their fields and a community seed bank.',
  [E('Visits and agro-tourism with the communities', 'open')]),
 ('future-seeds', 'Future Seeds, Alliance Bioversity-CIAT', 'global', 'Palmira', 'Colombia', LA, 3.5000, -76.3600, 2022, 'https://alliancebioversityciat.org',
  'A genebank building opened in 2022 for the world’s largest collections of beans, cassava and tropical forages, with windows for visitors.',
  [E('Visitor gallery along the genebank', 'open')]),
 ('cenargen', 'Embrapa Genetic Resources and Biotechnology', 'national', 'Brasília', 'Brazil', LA, -15.7300, -47.9000, 1974, 'https://www.embrapa.br',
  'Brazil’s national genebank, keeping crops and wild plants of the Amazon, the Cerrado and the rest of the country, plus a frozen animal bank.',
  []),
 # Africa and the Middle East
 ('ebi', 'Ethiopian Biodiversity Institute', 'national', 'Addis Ababa', 'Ethiopia', AF, 9.0300, 38.7600, 1976, None,
  'Ethiopia’s genebank, guarding the home country of coffee, teff and many barleys and wheats, and backing a network of community seed banks.',
  []),
 ('icarda', 'ICARDA Genebank', 'global', 'Terbol', 'Lebanon', AF, 33.8200, 35.9900, 1977, 'https://www.icarda.org',
  'The international genebank for wheat, barley, lentils and chickpeas of the dry areas, rebuilt in Lebanon and Morocco after the Syrian war cut it off from Aleppo.',
  []),
 ('iita', 'IITA Genebank', 'global', 'Ibadan', 'Nigeria', AF, 7.5000, 3.9000, 1967, 'https://www.iita.org',
  'The genebank of the International Institute of Tropical Agriculture, with cowpea, yam, cassava, soybean and banana from across Africa.',
  []),
 ('kenya-ngb', 'National Genebank of Kenya', 'national', 'Muguga', 'Kenya', AF, -1.2200, 36.6300, 1988, None,
  'Kenya’s national genebank at KALRO Muguga, for crops and the wild plants of the country’s forests and grasslands.',
  []),
 ('sadc', 'SADC Plant Genetic Resources Centre', 'national', 'Lusaka', 'Zambia', AF, -15.3900, 28.3200, 1989, None,
  'The shared genebank of the Southern African Development Community, backing up the national genebanks of its member countries.',
  []),
 # Oceania
 ('cepact', 'Centre for Pacific Crops and Trees', 'global', 'Suva', 'Fiji', OC, -18.1400, 178.4400, None, 'https://lrd.spc.int',
  'The Pacific Community’s genebank for taro, yams, breadfruit, bananas and other island crops, kept in test tubes because their seeds do not store.',
  []),
 ('plantbank', 'The Australian PlantBank', 'wild', 'Mount Annan', 'Australia', OC, -34.0700, 150.7600, 2013, 'https://www.botanicgardens.org.au',
  'A seed bank and research lab for Australia’s wild plants at the Australian Botanic Garden, with a public walkway into the building.',
  [E('Public walkway and garden open daily', 'open')]),
 ('agg', 'Australian Grains Genebank', 'national', 'Horsham', 'Australia', OC, -36.7200, 142.2000, 2014, None,
  'Australia’s national genebank for grains, holding wheats, barleys, pulses and oilseeds from around the world.',
  []),
]

GOV = {'nbpgr', 'chang-la', 'nbagr', 'lacones', 'nagrc', 'pgrc-lk', 'kunming', 'caas', 'naro', 'baekdudaegan', 'rda',
       'svalbard', 'msb', 'vir', 'ipk', 'nordgen', 'cgn', 'upm', 'nlgrp', 'pgrc', 'cenargen', 'ebi', 'kenya-ngb', 'sadc', 'plantbank', 'agg'}

TREASURE = {
    'nbpgr': 'One of the largest national genebanks in the world, with seed samples of hundreds of thousands of Indian crops.',
    'icrisat': 'Seeds sent back to Indian and African farmers after droughts and floods wiped out their own.',
    'chang-la': 'A vault cold enough without machines, high on a Himalayan pass.',
    'navdanya': 'Hundreds of kinds of rice in one field, each grown out so its seed stays alive.',
    'dds': 'Women farmers who keep their seed in earthen pots sealed with neem leaves and ash.',
    'bba': 'Barahnaja: twelve grains, pulses and greens sown together in one hill field.',
    'basudha': 'A rice with two grains in each husk, one of over a thousand varieties grown here.',
    'irri': 'More than a hundred thousand kinds of rice in one genebank.',
    'svalbard': 'A door into the mountain, lit by a light artwork, behind which sit more than a million seed samples.',
    'msb': 'Seeds from tens of thousands of wild plant species, in vaults built to survive a bomb.',
    'vir': 'Staff who starved during the siege of Leningrad rather than eat the seeds they guarded.',
    'ipk': 'Old wheats and barleys sown again in the fields every few years so their seed stays alive.',
    'hsl': 'Heirloom vegetables that cannot be sold in shops, shared only with members.',
    'westerdijk': 'Living fungi collected over more than a century, many still the reference for their species.',
    'sse': 'White Park cattle and an orchard of old apple trees on the farm around the seed vault.',
    'nss': 'Seeds of crops that grow in the desert heat: tepary beans, Hopi blue corn and devil’s claw.',
    'frozen-zoo': 'Cells frozen in 1980 that gave the world a cloned Przewalski’s horse in 2020.',
    'cimmyt': 'Maize of every colour, from the land where it was first grown.',
    'cip': 'Thousands of kinds of potato, many kept alive as tiny plantlets in test tubes.',
    'potato-park': 'About 1,300 kinds of potato grown in one valley.',
    'icarda': 'The first seeds ever taken back out of the Svalbard vault, in 2015, to rebuild the collection lost to war.',
    'ebi': 'Teff, the tiny grain of injera, in its many local kinds.',
    'cepact': 'Taro and breadfruit from across the Pacific, kept in test tubes.',
    'plantbank': 'Wattle and eucalyptus seeds stored for a future fire or drought.',
}

# Days observed by seed savers and genebanks everywhere.
DAYS = [
 E('National Seed Swap Day in the United States (last Saturday of January)', 'day', 1),
 E('World Pulses Day (10 February)', 'day', 2),
 E('International Day of Women and Girls in Science (11 February)', 'day', 2),
 E('International Seed Day (26 April)', 'day', 4),
 E('International Day for Biological Diversity (22 May)', 'day', 5),
 E('World Environment Day (5 June)', 'day', 6),
 E('World Food Day (16 October)', 'day', 10, None, 'https://www.fao.org/world-food-day'),
 E('World Soil Day (5 December)', 'day', 12),
 E('Kisan Diwas, National Farmers’ Day in India (23 December)', 'day', 12),
]

def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert not (set(GOV) - set(ids)), set(GOV) - set(ids)
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (set(TREASURE) - set(ids)), set(TREASURE) - set(ids)
    for r in rows:
        assert r['kind'] in tuple(KINDS), r['id']
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert -90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180, r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
    json.dump({'banks': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'places', len({r['country'] for r in rows}), 'countries')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/seed-banks.json')
