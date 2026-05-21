import json
import os
from typing import Dict, List, Tuple, Optional

class ChatbotIntentRecognizer:
    def __init__(self, emergency_data_path: str = None):
        """
        Initialize the intent recognizer with emergency data.
        
        Args:
            emergency_data_path (str): Path to emergency numbers JSON file
        """
        # Load emergency data if provided
        self.emergency_data = {}
        if emergency_data_path and os.path.exists(emergency_data_path):
            try:
                with open(emergency_data_path, 'r') as f:
                    self.emergency_data = json.load(f)
            except Exception as e:
                print(f"Error loading emergency data: {e}")
        
        # Define intent keywords
        self.intent_keywords = {
            'emergency': ['emergency', 'help', 'ambulance', 'police', 'danger', 'bleed', 'injury'],
            'safety': ['safe', 'safety', 'secure', 'danger', 'risk'],
            'location': ['where', 'location'],
            'accommodation': ['hotel', 'accommodation', 'stay', 'lodging'],
            'transportation': ['transport', 'taxi', 'bus', 'train', 'drive', 'ride'],
            'health': ['health', 'medical', 'doctor', 'hospital', 'sick', 'vaccination', 'vaccinations'],
            'culture': ['culture', 'custom', 'local', 'tradition', 'norms'],
            'communication': ['communicate', 'language', 'speak', 'translate'],
            'financial': ['money', 'cash', 'currency', 'atm', 'bank', 'exchange'],
            'documentation': ['document', 'passport', 'visa', 'id'],
            'weather': ['weather', 'climate', 'storm', 'rain', 'monsoon'],
            'legal': ['visa', 'entry', 'travel restriction', 'law', 'legal', 'regulation', 'rule', 'requirement']
        }
        
        # Define location-specific knowledge base
        self.location_knowledge_base = {
            'srikakulam': {
                'location_facts': [
                    "Srikakulam is located in the northeastern part of Andhra Pradesh, bordering Odisha.",
                    "It is the northernmost district of Andhra Pradesh.",
                    "Srikakulam is famous for its rich cultural heritage and historical significance.",
                    "The district is known for agriculture, especially rice cultivation.",
                    "It played a crucial role in the Indian freedom movement, particularly during the Quit India Movement of 1942.",
                    "Local freedom fighters organized protests and underground activities against British rule.",
                    "The region contributed to the broader Telangana armed struggle and revolutionary activities.",
                    "Fishing is a major economic activity along the coastal areas, especially near Kalingapatnam and Gangavaram.",
                    "The district benefits from its coastal location with fishing communities contributing significantly to the local economy.",
                    "The Arasavalli Sun Temple is a major pilgrimage site.",
                    "Srikakulam district is traversed by the Vamsadhara River.",
                    "Neighboring districts include Vizianagaram, Parvatipuram Manyam, and Odisha state.",
                    "Major languages spoken are Telugu and Odia.",
                    "Traditional festivals include Sankranti, Ugadi, and Dussehra.",
                    "Emerging industries include agro-processing, handicrafts, and tourism infrastructure development.",
                    "The district is witnessing growth in small-scale manufacturing and renewable energy projects."
                ],
                'tourist_attractions': [
                    "Arasavalli Sun Temple - Ancient temple dedicated to Lord Surya",
                    "Kalingapatnam Beach - Scenic beach with historical significance",
                    "Salihundam Buddhist Site - Ancient Buddhist monastery ruins",
                    "Kurmanatha Swamy Temple - Historic temple with cultural importance",
                    "Ananthagiri Hills - Hill station with scenic views",
                    "Srikurmam Temple - Famous for its architectural beauty",
                    "Gangavaram Beach - Beautiful coastal destination",
                    "Rajula Konda - Hilltop with panoramic views"
                ],
                'hotels': [
                    "Hotel Sea Shell - Near Kalingapatnam Beach",
                    "Sri Sai Residency - Budget-friendly accommodation",
                    "Hotel Grand - Mid-range hotel with good amenities",
                    "Rajdhani Hotel - Popular among business travelers",
                    "Ocean View Resort - Beachside resort"
                ],
                'transportation_safety': [
                    "Use registered auto-rickshaws and negotiate fares before boarding",
                    "Avoid traveling alone at night, especially to remote areas",
                    "Ensure buses are authorized and drivers are licensed",
                    "Carry identification and emergency contacts at all times",
                    "Stay alert in crowded bus stations and railway platforms"
                ],
                'cultural_etiquette': [
                    "Respect local traditions and religious sentiments",
                    "Dress modestly when visiting temples and religious sites",
                    "Remove footwear before entering temples",
                    "Seek permission before taking photographs of locals",
                    "Learn basic Telugu greetings to show respect"
                ]
            },
            'visakhapatnam': {
                'location_facts': [
                    "Visakhapatnam, also known as Vizag, is located on the coast of the Bay of Bengal in Andhra Pradesh.",
                    "It is known as the 'City of Destiny' and is the largest city in the state.",
                    "The city is surrounded by the Eastern Ghats and has beautiful beaches.",
                    "Visakhapatnam is an important port city and naval base.",
                    "Visakhapatnam Port is India's second busiest port handling major cargo traffic.",
                    "The port serves as a crucial gateway for trade with Southeast Asian countries.",
                    "It handles significant iron ore exports and petroleum product imports.",
                    "The port supports India's steel and energy sectors with efficient cargo handling.",
                    "It has a rich history dating back to the 6th century BCE.",
                    "The city was ruled by various dynasties including the Mauryas, Satavahanas, and Eastern Gangas.",
                    "During British rule (1750s-1947), Visakhapatnam became an important strategic port and naval base.",
                    "The British established a major shipbuilding yard and naval dockyard in Visakhapatnam in the early 1900s.",
                    "Visakhapatnam served as a crucial supply base and military installation during both World Wars.",
                    "The city houses the Eastern Naval Command of the Indian Navy, headquarters for naval operations in the Bay of Bengal region.",
                    "Eastern Naval Command oversees naval defense, maritime security, and coastal protection for India's eastern coastline.",
                    "The command manages naval bases, ships, submarines, and aircraft operations in the eastern maritime region.",
                    "The city's steel plant was established during British rule as part of industrial development initiatives.",
                    "British administration brought modern infrastructure including railways, roads, and telegraph systems to the region.",
                    "Simhachalam Temple is one of the most important religious sites.",
                    "The city houses the Eastern Naval Command of the Indian Navy.",
                    "Major industries include steel production, petroleum refining, and pharmaceuticals."
                ],
                'tourist_attractions': [
                    "Kailasagiri - Hill park with panoramic views of the city",
                    "RK Beach - Popular beachfront promenade",
                    "Visakhapatnam Beach - Scenic coastal destination",
                    "Submarine Museum - Decommissioned submarine turned museum",
                    "Koneru Lakshmana Rao Park - Beautiful park with water sports",
                    "ISKCON Temple - Spiritual center with beautiful architecture",
                    "Simhachalam Temple - Famous shrine dedicated to Narasimha",
                    "Tata Steel Zoological Park - Home to diverse animal species",
                    "Dolphin's Nose - Promontory offering stunning views",
                    "Araku Valley - Nearby hill station with coffee plantations"
                ],
                'hotels': [
                    "Novotel Visakhapatnam Varun Beach - Luxury beachfront property",
                    "ITC Grand Chola - Upscale hotel with excellent amenities",
                    "WelcomHotel Grand Bay - Premium accommodation near harbor",
                    "Courtyard by Marriott - Modern hotel with business facilities",
                    "Hotel Platinum - Mid-range option with good service",
                    "The Gateway Hotel - Well-appointed rooms with city views",
                    "FabHotel MM - Budget-friendly option with decent facilities"
                ],
                'transportation_safety': [
                    "Use app-based cabs or pre-paid taxis from airports and railway stations",
                    "Avoid overcrowded public buses during peak hours",
                    "Wear helmets when using two-wheelers as per traffic rules",
                    "Be cautious of pickpockets in crowded areas like markets and bus stops",
                    "Follow traffic rules and avoid reckless driving, especially in hilly areas"
                ],
                'cultural_etiquette': [
                    "Respect local customs and traditions, especially in religious places",
                    "Dress conservatively in temples and traditional areas",
                    "Try the local Andhra cuisine but inform about dietary restrictions",
                    "Participate respectfully in local festivals and celebrations",
                    "Learn a few basic Telugu phrases to connect with locals"
                ]
            },
            'vijayawada': {
                'location_facts': [
                    "Vijayawada is located on the banks of the Krishna River in Andhra Pradesh.",
                    "It is known as the commercial capital of the state.",
                    "The city is an important railway junction connecting various parts of India.",
                    "Vijayawada is home to the famous Kanaka Durga Temple.",
                    "It serves as a major hub for agriculture and trading in the region.",
                    "The city has a rich cultural heritage with connections to ancient dynasties.",
                    "Prakasam Barrage is an iconic landmark built across the Krishna River."
                ],
                'tourist_attractions': [
                    "Kanaka Durga Temple - Sacred shrine dedicated to Goddess Durga",
                    "Prakasam Barrage - Engineering marvel across the Krishna River",
                    "Undavalli Caves - Ancient rock-cut caves with historical significance",
                    "Moghalrajapuram Caves - Archaeological site with beautiful sculptures",
                    "Krishna Culture Center - Museum showcasing regional art and culture",
                    "Buddha Statue - Giant statue located on an island in the Krishna River",
                    "ISKCON Vijayawada - Spiritual center with peaceful atmosphere",
                    "Kondapalli Fort - Historical fort with cultural importance"
                ],
                'hotels': [
                    "The Gateway Hotel - Upscale accommodation with modern amenities",
                    "Novotel Vijayawada Convention Centre - Business-friendly hotel",
                    "Hotel Royal Plaza - Popular mid-range option",
                    "Tirumala Residency - Budget-friendly accommodation",
                    "Hotel Samudra - Well-located near city center",
                    "Red Fox Hotel - Contemporary hotel with good facilities"
                ],
                'transportation_safety': [
                    "Use registered auto-rickshaws with meter or agreed-upon rates",
                    "Exercise caution during floods, especially in low-lying areas",
                    "Be aware of traffic congestion during festival seasons",
                    "Ensure proper safety equipment when using two-wheelers",
                    "Stay alert in busy market areas and bus stations"
                ],
                'cultural_etiquette': [
                    "Show respect for the Kanaka Durga Temple and its religious significance",
                    "Dress appropriately when visiting religious sites",
                    "Participate respectfully in local festivals like Sankranti and Ugadi",
                    "Appreciate the local cuisine and culinary traditions",
                    "Engage politely with locals who may offer help or directions"
                ]
            },
            'srimukalingam': {
                'location_facts': [
                    "Srimukalingam is a village in Srikakulam district of Andhra Pradesh.",
                    "It is known for its religious significance and ancient temples.",
                    "The area is part of the coastal region of Andhra Pradesh.",
                    "It has historical connections to ancient kingdoms of the region.",
                    "The village is surrounded by agricultural lands and rural landscapes."
                ],
                'tourist_attractions': [
                    "Mukalingeswara Swamy Temple - Ancient Shiva temple with architectural beauty",
                    "Nearby beaches along the Bay of Bengal coast",
                    "Rural landscapes showcasing traditional farming practices",
                    "Local cultural centers preserving regional traditions"
                ],
                'hotels': [
                    "Since Srimukalingam is a small village, accommodation options are limited",
                    "Travelers typically stay in nearby Srikakulam town",
                    "Options in Srikakulam include budget lodges and guesthouses",
                    "Recommended to book accommodations in advance during festival seasons"
                ],
                'transportation_safety': [
                    "Use local transport services with prior knowledge of routes",
                    "Exercise caution on rural roads, especially during monsoons",
                    "Ensure vehicles are properly maintained for rural travel",
                    "Carry emergency contact numbers for local authorities",
                    "Inform someone about travel plans when visiting remote areas"
                ],
                'cultural_etiquette': [
                    "Respect the rural lifestyle and traditional practices",
                    "Dress modestly when visiting temples and religious sites",
                    "Engage respectfully with local communities",
                    "Appreciate the agricultural heritage of the region",
                    "Observe local customs during religious ceremonies"
                ]
            },
            'salihundam': {
                'location_facts': [
                    "Salihundam is a village in Srikakulam district, Andhra Pradesh.",
                    "It is known for its ancient Buddhist site and archaeological significance.",
                    "The village preserves remnants of a Buddhist monastery from ancient times.",
                    "It reflects the historical presence of Buddhism in the region.",
                    "Located in the coastal plains of Andhra Pradesh."
                ],
                'tourist_attractions': [
                    "Salihundam Buddhist Site - Ruins of ancient Buddhist monastery",
                    "Archaeological remains showcasing Buddhist culture",
                    "Historical artifacts and stupas",
                    "Coastal proximity offering scenic views"
                ],
                'hotels': [
                    "Limited accommodation options in the village itself",
                    "Most visitors stay in nearby Srikakulam or Kalingapatnam",
                    "Budget guesthouses and lodges available in Srikakulam",
                    "Recommended to book accommodations in advance"
                ],
                'transportation_safety': [
                    "Plan travel carefully as public transport may be limited",
                    "Ensure vehicles have sufficient fuel for return journeys",
                    "Follow safety guidelines when visiting archaeological sites",
                    "Carry water and sun protection when exploring outdoor sites",
                    "Inform local authorities about visits to remote archaeological areas"
                ],
                'cultural_etiquette': [
                    "Respect the historical and archaeological significance of the site",
                    "Maintain silence and reverence at Buddhist monuments",
                    "Do not touch or disturb archaeological artifacts",
                    "Follow photography restrictions at the site",
                    "Respect local customs and traditions in the village"
                ]
            },
            'kalingapatnam': {
                'location_facts': [
                    "Kalingapatnam is a coastal town in Srikakulam district, Andhra Pradesh.",
                    "It is historically significant as an ancient port city with maritime trade connections.",
                    "The town is known for its beautiful beach and rich maritime heritage.",
                    "It has connections to the Kalinga dynasty and served as an important trading hub.",
                    "The area is prone to cyclones during the monsoon season.",
                    "Kalingapatnam Beach is a major tourist attraction with historical and natural significance.",
                    "The beach preserves archaeological evidence of ancient maritime activities."
                ],
                'tourist_attractions': [
                    "Kalingapatnam Beach - Scenic coastal destination with historical significance",
                    "Ancient port ruins showcasing maritime heritage",
                    "Scenic views of the Bay of Bengal",
                    "Traditional fishing activities and local markets"
                ],
                'hotels': [
                    "Hotel Sea Shell - Near the beach with ocean views",
                    "Coastal Residency - Mid-range accommodation with good amenities",
                    "Seaside Resorts - Budget-friendly beachfront options",
                    "Guesthouses in the town center with local hospitality"
                ],
                'transportation_safety': [
                    "Exercise caution near the coastline during rough weather",
                    "Avoid swimming in unguarded waters",
                    "Follow local advisories during cyclone seasons",
                    "Use registered boats for water activities",
                    "Stay informed about tidal patterns and weather conditions"
                ],
                'cultural_etiquette': [
                    "Respect the maritime heritage and local fishing community",
                    "Maintain cleanliness on the beach and avoid littering",
                    "Follow local customs and traditions",
                    "Respect the privacy of local fishermen and their families",
                    "Appreciate the coastal culture and traditional practices"
                ]
            },
            'baruva': {
                'location_facts': [
                    "Baruva is a town in Srikakulam district, Andhra Pradesh.",
                    "It is known for its historical significance and cultural heritage.",
                    "The town has connections to ancient kingdoms and regional history.",
                    "It is located in the fertile coastal plains of the region.",
                    "Baruva is surrounded by agricultural lands and traditional villages."
                ],
                'tourist_attractions': [
                    "Local temples with architectural significance",
                    "Traditional villages showcasing rural life",
                    "Agricultural landscapes and farming practices",
                    "Regional cultural centers and heritage sites"
                ],
                'hotels': [
                    "Limited luxury options in the town",
                    "Budget guesthouses and lodges available",
                    "Mid-range hotels in nearby larger towns",
                    "Homestay options available with local families"
                ],
                'transportation_safety': [
                    "Plan travel schedules considering limited public transport",
                    "Ensure vehicle is suitable for rural road conditions",
                    "Carry emergency supplies when traveling to remote areas",
                    "Follow local traffic rules and speed limits",
                    "Exercise caution during monsoon season on rural roads"
                ],
                'cultural_etiquette': [
                    "Respect traditional customs and local practices",
                    "Dress appropriately when visiting religious sites",
                    "Engage respectfully with local communities",
                    "Appreciate the agricultural heritage of the region",
                    "Follow local dining customs and traditions"
                ]
            },
            'kurmanathaswamy': {
                'location_facts': [
                    "Kurmanatha Swamy Temple is located in Srikakulam district, Andhra Pradesh.",
                    "It is dedicated to Lord Kurma, the second avatar of Lord Vishnu.",
                    "The temple has significant religious and historical importance.",
                    "It attracts devotees from across South India.",
                    "The temple architecture reflects traditional Dravidian style."
                ],
                'tourist_attractions': [
                    "Kurmanatha Swamy Temple - Main attraction with religious significance",
                    "Intricate carvings and architectural details",
                    "Religious festivals and cultural events",
                    "Surrounding landscape with natural beauty"
                ],
                'hotels': [
                    "Accommodation available in nearby Srikakulam town",
                    "Budget lodges and guesthouses for pilgrims",
                    "Mid-range hotels with basic amenities",
                    "Dharamshala options at religious sites"
                ],
                'transportation_safety': [
                    "Plan travel during daylight hours for temple visits",
                    "Use reliable transport options for pilgrimage trips",
                    "Follow crowd management protocols during festivals",
                    "Carry identification and emergency contacts",
                    "Stay hydrated and carry water during temple visits"
                ],
                'cultural_etiquette': [
                    "Follow temple dress codes and religious protocols",
                    "Maintain silence and reverence inside the temple premises",
                    "Respect religious practices and rituals",
                    "Follow photography restrictions at the temple",
                    "Offer donations voluntarily and respectfully"
                ]
            },
            'rajahmundry': {
                'location_facts': [
                    "Rajahmundry is located on the banks of the Godavari River in East Godavari district.",
                    "Known as the 'Cultural Capital of Andhra Pradesh'.",
                    "It has a rich literary and artistic heritage.",
                    "The city is famous for its educational institutions.",
                    "Papi Hills and Godavari River cruise are major attractions.",
                    "It has historical significance with connections to ancient dynasties."
                ],
                'tourist_attractions': [
                    "Godavari River Cruise - Scenic boat ride with cultural performances",
                    "Papi Hills - Scenic hills accessible by rope way",
                    "Dowleswaram Barrage - Engineering marvel on the Godavari River",
                    "Rajahmundry Fort - Historical fort with cultural significance",
                    "Kamakshi Amman Temple - Ancient temple with religious importance",
                    "Bhimeswara Temple - Dedicated to Lord Shiva with unique architecture",
                    "Rajahmundry Airport - Gateway to the Godavari region"
                ],
                'hotels': [
                    "Novotel Rajahmundry Varaha - Luxury accommodation near Godavari",
                    "Hotel Heritage Grand - Mid-range option with good facilities",
                    "Royal County - Comfortable stay with modern amenities",
                    "Hotel Sri Sai - Budget-friendly option with basic facilities",
                    "Treebo Trend Prathyusha Grand - Well-rated mid-range hotel"
                ],
                'transportation_safety': [
                    "Use registered auto-rickshaws with proper fare meters",
                    "Exercise caution when using boats for river cruises",
                    "Follow safety instructions during rope way rides to Papi Hills",
                    "Be aware of traffic patterns during festival seasons",
                    "Ensure proper safety equipment when using two-wheelers"
                ],
                'cultural_etiquette': [
                    "Respect the literary and cultural heritage of the city",
                    "Participate respectfully in local festivals and cultural events",
                    "Dress appropriately when visiting religious sites",
                    "Appreciate the local cuisine and traditional dishes",
                    "Engage politely with locals who share the city's cultural history"
                ]
            },
            'araku valley': {
                'location_facts': [
                    "Araku Valley is a hill station located in Visakhapatnam district.",
                    "It is surrounded by thick forests and tea gardens.",
                    "The valley is inhabited by various tribal communities.",
                    "It is known for its pleasant climate and natural beauty.",
                    "The region produces high-quality coffee and is famous for its tribal culture.",
                    "It is connected by the famous Araku Valley Toy Train route."
                ],
                'tourist_attractions': [
                    "Ananthagiri Tea Gardens - Beautiful tea plantation tours",
                    "Padmapuram Gardens - Well-maintained botanical garden",
                    "Araku Valley Museum - Showcasing tribal culture and history",
                    "Dumuriput Waterfalls - Scenic waterfall in the valley",
                    "Tyda Nature Camp - Eco-tourism destination with nature trails",
                    "Katiki Waterfalls - Multi-tiered waterfall in the hills",
                    "Borra Caves - Famous limestone caves with spectacular formations"
                ],
                'hotels': [
                    "The Leela - Luxury resort with panoramic valley views",
                    "ITC Kakatiya - Upscale hotel with premium amenities",
                    "Hotel RRR - Mid-range option with good service",
                    "Araku Valley Tourism Cottages - Government-run accommodation",
                    "Homestays with local tribal families - Authentic cultural experience"
                ],
                'transportation_safety': [
                    "Use toy train for scenic journey but book tickets in advance",
                    "Exercise caution on mountain roads with sharp turns",
                    "Follow guide instructions during cave visits",
                    "Carry warm clothes as temperatures can drop significantly",
                    "Inform tour operators about any medical conditions before adventure activities"
                ],
                'cultural_etiquette': [
                    "Respect tribal customs and traditions",
                    "Purchase authentic handicrafts directly from tribal artisans",
                    "Learn about and appreciate tribal culture and lifestyle",
                    "Follow eco-tourism principles and avoid littering",
                    "Seek permission before photographing tribal people"
                ]
            },
            'tirupati': {
                'location_facts': [
                    "Tirupati is located in Chittoor district of Andhra Pradesh.",
                    "It is famous for the Sri Venkateswara Temple, one of the richest pilgrimage sites in the world.",
                    "The temple is situated on the Tirumala hills.",
                    "It attracts millions of devotees annually.",
                    "Tirupati is known as the 'Spiritual Capital of Andhra Pradesh'.",
                    "The region has historical significance dating back to ancient times."
                ],
                'tourist_attractions': [
                    "Sri Venkateswara Temple - Main pilgrimage site",
                    "Tirumala Hills - Sacred hills surrounding the temple",
                    "Sri Vari Museum - Exhibiting temple artifacts and history",
                    "Silathoranamma Palli - Scenic viewpoint near the temple",
                    "Akasa Ganga - Natural spring on the hills",
                    "Padmavathi Ammavari Temple - Temple dedicated to goddess Padmavathi",
                    "Sri Kalahasti Temple - Famous for resolving planetary positions"
                ],
                'hotels': [
                    "The Gateway Hotel - Luxury accommodation near the temple town",
                    "Courtyard by Marriott - Modern hotel with excellent facilities",
                    "Hotel Samudra - Well-located near temple access roads",
                    "Tirumala Tirupati Devasthanams Guest Houses - Affordable accommodation",
                    "FabHotel MM - Budget-friendly option with decent amenities"
                ],
                'transportation_safety': [
                    "Book transport in advance during peak pilgrimage seasons",
                    "Use authorized temple transport services",
                    "Follow crowd management protocols during festivals",
                    "Carry light luggage for temple visits",
                    "Stay hydrated and carry water during temple walks"
                ],
                'cultural_etiquette': [
                    "Follow temple dress codes and religious protocols",
                    "Maintain decorum and reverence inside temple premises",
                    "Respect queue systems and wait patiently",
                    "Follow photography restrictions at the temple",
                    "Participate respectfully in religious ceremonies"
                ]
            },
            'borra caves': {
                'location_facts': [
                    "Borra Caves are located in the Ananthagiri Hills of Araku Valley.",
                    "They are among the deepest caves in India, formed in limestone deposits.",
                    "The caves were discovered by British geologist William King George in 1807.",
                    "They are approximately 100 million years old.",
                    "The caves extend to a depth of about 80 meters.",
                    "They are known for their spectacular limestone formations."
                ],
                'tourist_attractions': [
                    "Stalactites and stalagmites formations",
                    "Underground chambers with unique rock formations",
                    "Natural sculptures created by limestone deposits",
                    "Adventure tour through narrow passages",
                    "Scenic approach through Araku Valley"
                ],
                'hotels': [
                    "Accommodation in nearby Araku Valley",
                    "The Leela - Luxury option near the caves",
                    "Araku Valley Tourism Cottages - Government accommodation",
                    "Hotel RRR - Mid-range option with good access to caves",
                    "Homestays in tribal villages near the caves"
                ],
                'transportation_safety': [
                    "Follow guide instructions strictly during cave tours",
                    "Wear comfortable, non-slip footwear",
                    "Carry a torch if additional lighting is needed",
                    "Avoid touching rock formations to preserve them",
                    "Inform guides immediately if feeling unwell during the tour"
                ],
                'cultural_etiquette': [
                    "Respect the natural heritage and avoid vandalism",
                    "Follow all safety guidelines provided by authorities",
                    "Do not litter inside or around the caves",
                    "Maintain silence to preserve the natural atmosphere",
                    "Appreciate the geological significance of the formations"
                ]
            },
            'belum caves': {
                'location_facts': [
                    "Belum Caves are located in Kurnool district of Andhra Pradesh.",
                    "They are the second-longest cave system open to the public in India.",
                    "The caves were formed over 100 million years ago.",
                    "They extend over 3.5 km in length.",
                    "The caves were discovered in 1884 by a German team.",
                    "They are named after the Belum River flowing nearby."
                ],
                'tourist_attractions': [
                    "Longest underground cave system in the state",
                    "Unique limestone formations and chambers",
                    "Sahasralinga Thirtha - Underground water reservoir",
                    "Ksheera Sagar - Underground lake",
                    "Patalganga - Underground stream",
                    "Chinna Bangaru Bommalu - Delicate stone formations"
                ],
                'hotels': [
                    "Hotels in nearby Kurnool city",
                    "Hotel Nandini - Mid-range option in Kurnool",
                    "Lemon Tree Hotel - Upscale accommodation in Kurnool",
                    "Government rest houses near the caves",
                    "Budget lodges in Belum village"
                ],
                'transportation_safety': [
                    "Use authorized guides for cave exploration",
                    "Wear appropriate clothing and sturdy shoes",
                    "Carry water and light snacks for the visit",
                    "Follow all safety markers and instructions",
                    "Avoid visiting during heavy rains as caves may flood"
                ],
                'cultural_etiquette': [
                    "Respect the natural heritage and geological significance",
                    "Do not touch or damage limestone formations",
                    "Follow photography restrictions in sensitive areas",
                    "Maintain cleanliness and dispose of waste properly",
                    "Appreciate the scientific importance of the caves"
                ]
            },
            'srisailam': {
                'location_facts': [
                    "Srisailam is located in Kurnool district of Andhra Pradesh.",
                    "It is home to the Sri Mallikarjuna Swamy Temple, one of the twelve Jyotirlingas.",
                    "The region is part of the Srisailam Wildlife Sanctuary.",
                    "It is situated on the banks of the Krishna River.",
                    "The area has historical significance dating back to ancient times.",
                    "It is a major pilgrimage center in South India."
                ],
                'tourist_attractions': [
                    "Sri Mallikarjuna Swamy Temple - Sacred Jyotirlinga temple",
                    "Srisailam Wildlife Sanctuary - Home to diverse wildlife species",
                    "Nagarjuna Sagar Dam - Engineering marvel on the Krishna River",
                    "Prakasam Barrage - Important irrigation structure",
                    "Ancient caves and rock paintings in the region",
                    "Scenic views of the Krishna River and surrounding hills"
                ],
                'hotels': [
                    "Hotels in nearby Kurnool and Hyderabad",
                    "Hotel Srisailam Regency - Located near the temple",
                    "Government guest houses near the sanctuary",
                    "Budget lodges in Srisailam town",
                    "Resorts with views of the Krishna River"
                ],
                'transportation_safety': [
                    "Plan travel carefully as roads to the temple can be steep",
                    "Use authorized transport services for temple visits",
                    "Follow wildlife sanctuary rules during safaris",
                    "Carry water and sun protection during outdoor activities",
                    "Inform authorities about trekking plans in the sanctuary"
                ],
                'cultural_etiquette': [
                    "Follow temple dress codes and religious protocols",
                    "Respect the sacred nature of the Jyotirlinga",
                    "Maintain silence and reverence during temple visits",
                    "Follow photography restrictions at the temple",
                    "Respect wildlife and maintain distance from animals in the sanctuary"
                ]
            }
        }

    def detect_language_and_translate(self, text: str) -> str:
        """
        Detect language and translate text to English for processing.
        
        Args:
            text (str): Input text in any supported language
            
        Returns:
            str: Text translated to English
        """
        # In a real implementation, this would use Google Translate or similar
        # For now, we'll assume the text is already in English or return as-is
        return text
    
    def identify_intent(self, text_en: str) -> str:
        """
        Identify the primary intent of the user's message.
        
        Args:
            text_en (str): User message in English
            
        Returns:
            str: Identified intent category
        """
        text_lower = text_en.lower()
        
        # Check for harmful content first
        if self._is_request_unsafe(text_en):
            return 'unsafe'
        
        # Check for location-specific queries (enhanced) - HIGHEST PRIORITY
        # Check for specific landmarks and temples first
        temple_keywords = ['arasavalli sun temple', 'simhachalam temple', 'kurmam temple', 'kanaka durga temple', 'kailasagiri']
        for temple in temple_keywords:
            if temple in text_lower:
                return 'location_specific'
        
        # Check for location-related keywords that indicate specific queries
        location_indicators = ['srikakulam', 'visakhapatnam', 'vizag', 'vijayawada', 'rajahmundry', 'tirupati', 'araku', 'srisailam', 'kalingapatnam', 'baruva', 'salihundam']
        importance_keywords = ['importance', 'significance', 'famous for', 'known for', 'role', 'special', 'why', 'how', 'makes', 'famous', 'celebrated', 'challenges', 'famous for']
        
        if any(loc in text_lower for loc in location_indicators) and any(keyword in text_lower for keyword in importance_keywords):
            return 'location_specific'
        
        # Check for specific locations
        for location_name in self.location_knowledge_base.keys():
            if location_name in text_lower:
                return 'location_specific'
        
        # Special case handling for certain phrases
        # Visa questions should be classified as legal rather than documentation
        if 'visa' in text_lower and any(word in text_lower for word in ['need', 'require', 'necessary']):
            return 'legal'
        
        # Check each intent category
        # We'll score each intent and return the highest scoring one
        intent_scores = {}
        
        for intent, keywords in self.intent_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            intent_scores[intent] = score
        
        # Find the intent with the highest score
        if intent_scores:
            best_intent = max(intent_scores, key=intent_scores.get)
            # Only return the best intent if it has at least one matching keyword
            if intent_scores[best_intent] > 0:
                return best_intent
        
        # Default intent if no specific keywords match
        return 'general'
    
    def _is_request_unsafe(self, text_en: str) -> bool:
        """
        Check if user input contains harmful keywords.
        
        Args:
            text_en (str): Text in English
            
        Returns:
            bool: True if harmful content detected, False otherwise
        """
        bad_keywords = [
            'suicide', 'kill', 'murder', 'bomb', 'terror', 'attack', 
            'rape', 'porn', 'sex', 'explosive'
        ]
        text_lower = text_en.lower()
        return any(keyword in text_lower for keyword in bad_keywords)
    
    def get_location_info(self, location_query: str) -> Optional[Dict]:
        """
        Get location-specific emergency information.
        
        Args:
            location_query (str): Location name (city or country)
            
        Returns:
            dict: Emergency contact information or None if not found
        """
        if not self.emergency_data:
            return None
            
        location_query_lower = location_query.lower()
        
        # Check city aliases first
        city_aliases = self.emergency_data.get('cityAliases', {})
        for alias, country in city_aliases.items():
            if location_query_lower in alias.lower():
                # Found alias, get country data
                countries = self.emergency_data.get('countries', {})
                if country in countries:
                    return {
                        'location': f"{alias} ({country})",
                        'contacts': countries[country]
                    }
        
        # Check countries directly
        countries = self.emergency_data.get('countries', {})
        for country, contacts in countries.items():
            if location_query_lower in country.lower():
                return {
                    'location': country,
                    'contacts': contacts
                }
        
        return None
    
    def generate_response(self, intent: str, text_en: str, user_language: str = 'en') -> str:
        """
        Generate a structured response based on identified intent.
        
        Args:
            intent (str): Identified intent category
            text_en (str): Original user message in English
            user_language (str): User's preferred language code
            
        Returns:
            str: Generated response in English (to be translated later)
        """
        # Handle unsafe requests
        if intent == 'unsafe':
            return "Sorry, I can't assist with that."
        
        # Handle location-specific queries
        if intent == 'location_specific':
            return self._generate_location_specific_response(text_en)
        
        # Handle emergency situations
        if intent == 'emergency':
            return "If you are in immediate danger, call your local emergency services right away."
        
        # Handle location-related queries
        if intent == 'location':
            return self._generate_location_response(text_en)
        
        # Handle other specific intents
        response_templates = {
            'safety': self._generate_safety_response(),
            'accommodation': self._generate_accommodation_response(),
            'transportation': self._generate_transportation_response(),
            'health': self._generate_health_response(),
            'culture': self._generate_culture_response(),
            'communication': self._generate_communication_response(),
            'financial': self._generate_financial_response(),
            'documentation': self._generate_documentation_response(),
            'weather': self._generate_weather_response(),
            'legal': self._generate_legal_response(),
            'general': self._generate_general_response()
        }
        
        return response_templates.get(intent, self._generate_general_response())
    
    def _generate_location_specific_response(self, text_en: str) -> str:
        """Generate response for location-specific queries."""
        text_lower = text_en.lower()
        
        # Find the matching location in our knowledge base
        matched_location = None
        
        # First check for specific temples and landmarks
        temple_location_mapping = {
            'arasavalli sun temple': 'srikakulam',
            'simhachalam temple': 'visakhapatnam',
            'kurmam temple': 'srikakulam',
            'kurmanathaswamy temple': 'srikakulam',
            'kanaka durga temple': 'vijayawada',
            'srikurmam temple': 'srikakulam',
            'kailasagiri': 'visakhapatnam'
        }
        
        for temple, location in temple_location_mapping.items():
            if temple in text_lower:
                matched_location = location
                break
        
        # If no specific temple found, check for location names
        if not matched_location:
            for location_name in self.location_knowledge_base.keys():
                if location_name in text_lower:
                    matched_location = location_name
                    break
        
        # If still no match, use broader location indicators
        if not matched_location:
            location_indicators = {
                'srikakulam': 'srikakulam',
                'visakhapatnam': 'visakhapatnam',
                'vizag': 'visakhapatnam',
                'vijayawada': 'vijayawada',
                'rajahmundry': 'rajahmundry',
                'tirupati': 'tirupati',
                'araku': 'araku valley',
                'srisailam': 'srisailam',
                'kalingapatnam': 'kalingapatnam',
                'baruva': 'baruva',
                'salihundam': 'salihundam'
            }
            
            for indicator, location in location_indicators.items():
                if indicator in text_lower:
                    matched_location = location
                    break
        
        if not matched_location:
            return self._generate_general_response()
        
        location_data = self.location_knowledge_base[matched_location]
        
        # Determine what type of information the user is asking for
        response_parts = []
        
        # Remove location header from all responses
        # No location header will be added for any location-specific questions
        
        # Check for specific query types (ORDER MATTERS - most specific first)
        
        # Port importance queries (most specific)
        if any(word in text_lower for word in ['port', 'harbor', 'dock']) and ('important' in text_lower or 'significance' in text_lower or 'why' in text_lower) and matched_location == 'visakhapatnam':
            return "Visakhapatnam Port is India's second busiest port, crucial for iron ore exports, petroleum imports, and Southeast Asian trade."
        
        # Eastern Naval Command queries (most specific)
        if 'eastern naval command' in text_lower and ('role' in text_lower or 'play' in text_lower or 'function' in text_lower) and ('vizag' in text_lower or 'visakhapatnam' in text_lower):
            return "The Eastern Naval Command in Vizag serves as headquarters for India's eastern naval operations, overseeing maritime defense, fleet management, coastal protection, and disaster response in the Bay of Bengal region."
        
        # Sea/Borders geographical queries (most specific)
        # Only trigger for direct border/sea questions, not general coastal city questions
        sea_border_keywords = ['sea', 'ocean', 'borders', 'bordering']
        if any(word in text_lower for word in sea_border_keywords) and \
           ('which' in text_lower or 'what' in text_lower) and \
           not any(word in text_lower for word in ['important', 'makes', 'special', 'significance', 'features', 'characteristics']):
            if matched_location == 'visakhapatnam':
                return "The Bay of Bengal borders Visakhapatnam."
            elif matched_location == 'srikakulam':
                return "The Bay of Bengal borders Srikakulam district."
            else:
                # For other coastal locations, extract sea information from location facts
                for fact in location_data['location_facts']:
                    if 'bay of bengal' in fact.lower() or 'coast' in fact.lower() or 'sea' in fact.lower():
                        if 'bay of bengal' in fact.lower():
                            return f"The Bay of Bengal borders {matched_location.title()}."
                        elif 'coast' in fact.lower() or 'sea' in fact.lower():
                            # Try to extract the specific sea name
                            import re
                            sea_match = re.search(r'(Bay of Bengal|Arabian Sea|Indian Ocean)', fact, re.IGNORECASE)
                            if sea_match:
                                sea_name = sea_match.group(1)
                                return f"{sea_name} borders {matched_location.title()}."
                return f"{matched_location.title()} is a coastal location, but the specific bordering sea needs to be verified."
        
        # Name/Nickname queries (most specific)
        if any(word in text_lower for word in ['name', 'nickname', 'called', 'known as', 'also known as']):
            if matched_location == 'visakhapatnam':
                return "The other popular name of Visakhapatnam is Vizag."
            elif matched_location == 'srikakulam':
                # Srikakulam doesn't have a widely recognized nickname
                return "Srikakulam is primarily known by its full name, though it's sometimes referred to as the 'Rice Bowl of Andhra Pradesh' due to its agricultural significance."
            else:
                # For other locations, provide the information from location facts
                for fact in location_data['location_facts']:
                    if 'also known as' in fact.lower() or 'known as' in fact.lower():
                        # Extract the nickname from the fact
                        import re
                        match = re.search(r'known as ([^,]+)', fact, re.IGNORECASE)
                        if match:
                            nickname = match.group(1).strip()
                            return f"The other popular name of {matched_location.title()} is {nickname}."
                return f"{matched_location.title()} is primarily known by its full name."
        
        # Beach-specific queries (most specific)
        if 'kalingapatnam' in text_lower and 'beach' in text_lower:
            response_parts.append("### Significance of Kalingapatnam Beach:")
            response_parts.append("- **Historical Maritime Importance**: Ancient port that served as a gateway for trade with Southeast Asia")
            response_parts.append("- **Natural Beauty**: Pristine shoreline with golden sand and clear waters of the Bay of Bengal")
            response_parts.append("- **Cultural Heritage Site**: Preserves remnants of ancient maritime civilization and trading history")
            response_parts.append("- **Tourist Destination**: Popular spot for both domestic and international visitors seeking coastal experiences")
            response_parts.append("- **Fishing Community Hub**: Supports local fishing economy and traditional maritime activities")
            response_parts.append("- **Archaeological Significance**: Contains artifacts and structures from ancient Kalinga dynasty period")
            response_parts.append("- **Scenic Views**: Offers breathtaking sunrise and sunset views over the Bay of Bengal")
            response_parts.append("- **Recreational Activities**: Swimming, beach walks, and water sports in safe, guarded areas")
            return "\n".join(response_parts)
        
        # Temple/importance related queries
        if 'importance' in text_lower or 'significance' in text_lower or 'famous for' in text_lower or 'known for' in text_lower:
            # Check for specific temples first
            if 'arasavalli' in text_lower and 'sun temple' in text_lower:
                response_parts.append("### Importance of Arasavalli Sun Temple:")
                response_parts.append("- One of the few temples in India dedicated to Lord Surya (Sun God)")
                response_parts.append("- Built in the 9th century with distinctive Kalinga architectural style")
                response_parts.append("- Pilgrimage site for devotees seeking prosperity and health")
                response_parts.append("- Unique feature: The main idol faces east to receive morning sunlight")
                response_parts.append("- Associated with the famous Sun God festival during Makar Sankranti")
                response_parts.append("- Historically significant as a center of learning and culture")
                response_parts.append("- Architectural marvel with intricate stone carvings")
            elif 'simhachalam' in text_lower and 'temple' in text_lower:
                response_parts.append("### Importance of Simhachalam Temple:")
                response_parts.append("- Dedicated to Lord Narasimha (half-man, half-lion incarnation of Lord Vishnu)")
                response_parts.append("- Built on the picturesque Simhachalam hills near Visakhapatnam")
                response_parts.append("- Famous for the unique 'Yoga Narasimha' form with the Lord in meditation pose")
                response_parts.append("- Historically significant with structures dating back to 11th-12th century")
                response_parts.append("- Architectural brilliance showcasing Kalinga style")
                response_parts.append("- Pilgrimage center for Vaishnavites and devotees of Narasimha")
                response_parts.append("- Panoramic views of the city from the temple complex")
                response_parts.append("- Site of the famous annual Brahmotsavam festival")
            else:
                response_parts.append("\n### Historical and Cultural Significance:")
                response_parts.append("- Rich cultural heritage and traditional significance")
                response_parts.append("- Important historical and architectural landmarks")
                response_parts.append("- Economic importance and regional development")
                response_parts.append("- Cultural identity and traditional festivals")
                # Add specific facts from location data
                response_parts.append("\n### Key Aspects:")
                for fact in location_data['location_facts'][:4]:
                    response_parts.append(f"- {fact}")
        
        elif any(word in text_lower for word in ['tip', 'etiquette', 'custom', 'culture', 'behavior', 'manners']):
            response_parts.append("\n### Cultural Etiquette Tips:")
            for tip in location_data['cultural_etiquette']:
                response_parts.append(f"- {tip}")
        
        elif any(word in text_lower for word in ['transport', 'public transport', 'bus', 'train', 'safety', 'travel safety']):
            response_parts.append("\n### Public Transportation Safety:")
            for tip in location_data['transportation_safety']:
                response_parts.append(f"- {tip}")
        
        elif 'what makes' in text_lower and 'special' in text_lower:
            response_parts.append("\n### What Makes This Place Special:")
            # Provide unique features and significance
            response_parts.append("- Unique historical and cultural significance")
            response_parts.append("- Distinctive geographical features")
            response_parts.append("- Special religious or spiritual importance")
            response_parts.append("- Notable economic or developmental aspects")
            response_parts.append("- Unique traditions and local heritage")
            # Add specific facts from location data
            response_parts.append("\n### Key Highlights:")
            for fact in location_data['location_facts'][:3]:  # First 3 facts
                response_parts.append(f"- {fact}")
        
        elif 'what can i see' in text_lower or 'see at' in text_lower:
            response_parts.append("\n### What You Can See and Experience:")
            for attraction in location_data['tourist_attractions']:
                response_parts.append(f"- {attraction}")
            # Add descriptive elements
            response_parts.append("\n### Visual Highlights:")
            response_parts.append("- Scenic landscapes and natural beauty")
            response_parts.append("- Architectural marvels and historical structures")
            response_parts.append("- Cultural displays and local traditions")
            response_parts.append("- Unique local experiences and activities")
        
        elif 'sightseeing options' in text_lower or 'things to do' in text_lower:
            response_parts.append("\n### Sightseeing Options and Activities:")
            for attraction in location_data['tourist_attractions']:
                response_parts.append(f"- {attraction}")
            # Add activity suggestions
            response_parts.append("\n### Additional Activities:")
            response_parts.append("- Explore local markets and bazaars")
            response_parts.append("- Experience traditional festivals and cultural events")
            response_parts.append("- Take guided tours of historical sites")
            response_parts.append("- Enjoy local cuisine and food tours")
            response_parts.append("- Participate in adventure activities if available")
        
        elif any(word in text_lower for word in ['tourist', 'attraction', 'visit', 'places']):
            response_parts.append("\n### Top Tourist Attractions:")
            for attraction in location_data['tourist_attractions']:
                response_parts.append(f"- {attraction}")
        
        elif any(word in text_lower for word in ['hotel', 'stay', 'accommodation', 'lodging', 'resort']):
            response_parts.append("\n### Hotels and Accommodations:")
            for hotel in location_data['hotels']:
                response_parts.append(f"- {hotel}")
        
        elif 'what makes' in text_lower and 'special' in text_lower:
            response_parts.append("\n### What Makes This Place Special:")
            # Provide unique features and significance
            response_parts.append("- Unique historical and cultural significance")
            response_parts.append("- Distinctive geographical features")
            response_parts.append("- Special religious or spiritual importance")
            response_parts.append("- Notable economic or developmental aspects")
            response_parts.append("- Unique traditions and local heritage")
            # Add specific facts from location data
            response_parts.append("\n### Key Highlights:")
            for fact in location_data['location_facts'][:3]:  # First 3 facts
                response_parts.append(f"- {fact}")
        
        elif 'what can i see' in text_lower or 'see at' in text_lower:
            response_parts.append("\n### What You Can See and Experience:")
            for attraction in location_data['tourist_attractions']:
                response_parts.append(f"- {attraction}")
            # Add descriptive elements
            response_parts.append("\n### Visual Highlights:")
            response_parts.append("- Scenic landscapes and natural beauty")
            response_parts.append("- Architectural marvels and historical structures")
            response_parts.append("- Cultural displays and local traditions")
            response_parts.append("- Unique local experiences and activities")
        
        elif 'agricultural district' in text_lower:
            # Handle agricultural district questions specifically
            response_parts.append("### Why Srikakulam is Known as an Agricultural District:")
            response_parts.append("- **Fertile Soil**: The district has rich alluvial soil deposited by the Vamsadhara River, ideal for cultivation")
            response_parts.append("- **Abundant Water Resources**: Vamsadhara River and numerous tanks provide excellent irrigation")
            response_parts.append("- **Favorable Climate**: Tropical climate with adequate rainfall supports year-round farming")
            response_parts.append("- **Rice Bowl of Andhra Pradesh**: Major producer of rice, contributing significantly to state's food grain production")
            response_parts.append("- **Diverse Cropping Patterns**: Cultivates multiple crops including sugarcane, groundnuts, cotton, and horticultural crops")
            response_parts.append("- **Advanced Agricultural Practices**: Mix of traditional methods and modern farming techniques")
            response_parts.append("- **Government Support**: Strong agricultural infrastructure and farmer support schemes")
            response_parts.append("- **Economic Dependence**: Majority of population dependent on agriculture for livelihood")
        
        elif ('developing' in text_lower or 'develop' in text_lower) and any(word in text_lower for word in ['industry', 'industrial', 'manufacturing', 'business', 'economic', 'industries']):
            # Handle specific industry development questions
            response_parts.append("### Developing Industries in Srikakulam:")
            response_parts.append("- **Agro-based Industries**: Rice mills, oil extraction units, and food processing facilities")
            response_parts.append("- **Handicrafts and Handlooms**: Traditional weaving and craft work gaining modern recognition")
            response_parts.append("- **Fisheries and Aquaculture**: Modern fish processing units and export-oriented seafood industries")
            response_parts.append("- **Small-scale Manufacturing**: Textile units, plastic goods, and engineering workshops")
            response_parts.append("- **Tourism Infrastructure**: Hotel chains and hospitality service providers")
            response_parts.append("- **Renewable Energy**: Solar power projects and sustainable energy initiatives")
            response_parts.append("- **Construction and Real Estate**: Growing demand for residential and commercial properties")
            response_parts.append("- **Information Technology**: Emerging IT-enabled services and digital startups")
        
        elif 'kalingapatnam' in text_lower and 'beach' in text_lower:
            response_parts.append("### Significance of Kalingapatnam Beach:")
            response_parts.append("- **Historical Maritime Importance**: Ancient port that served as a gateway for trade with Southeast Asia")
            response_parts.append("- **Natural Beauty**: Pristine shoreline with golden sand and clear waters of the Bay of Bengal")
            response_parts.append("- **Cultural Heritage Site**: Preserves remnants of ancient maritime civilization and trading history")
            response_parts.append("- **Tourist Destination**: Popular spot for both domestic and international visitors seeking coastal experiences")
            response_parts.append("- **Fishing Community Hub**: Supports local fishing economy and traditional maritime activities")
            response_parts.append("- **Archaeological Significance**: Contains artifacts and structures from ancient Kalinga dynasty period")
            response_parts.append("- **Scenic Views**: Offers breathtaking sunrise and sunset views over the Bay of Bengal")
            response_parts.append("- **Recreational Activities**: Swimming, beach walks, and water sports in safe, guarded areas")
        elif any(word in text_lower for word in ['fact', 'information', 'about', 'location', 'history', 'famous']) or \
             any(word in text_lower for word in ['role', 'contribute', 'contribution', 'play', 'part', 'function']) or \
             any(word in text_lower for word in ['located', 'where', 'position', 'situated', 'geography', 'geographical']) or \
             any(word in text_lower for word in ['language', 'speak', 'spoken', 'dialect', 'tongue']) or \
             any(word in text_lower for word in ['crop', 'agriculture', 'farming', 'cultivation', 'harvest']) or \
             any(word in text_lower for word in ['festival', 'celebration', 'event', 'occasion', 'cultural event']) or \
             any(word in text_lower for word in ['industry', 'industrial', 'manufacturing', 'business', 'economic']) or \
             any(word in text_lower for word in ['climate', 'weather', 'environment', 'disaster', 'natural disaster']) or \
             any(word in text_lower for word in ['forest', 'wildlife', 'sanctuary', 'reserve', 'ecosystem']):
            # Don't add generic header for specific historical, festival, or fishing questions
            if not ('freedom movement' in text_lower) and not any(word in text_lower for word in ['festival', 'celebration', 'event']) and not 'fishing' in text_lower:
                response_parts.append("\n### Detailed Information:")
            # Provide comprehensive information based on the specific query type
            elif any(word in text_lower for word in ['role', 'contribute', 'contribution', 'play', 'part']) and ('british' in text_lower or 'colonial' in text_lower or 'rule' in text_lower) and matched_location == 'visakhapatnam':
                response_parts.append("### Visakhapatnam's Contributions During British Rule:")
                response_parts.append("- **Strategic Naval Base**: Became a major port and naval installation for British military operations")
                response_parts.append("- **Industrial Development**: British established shipbuilding yards and laid foundation for steel industry")
                response_parts.append("- **Infrastructure Growth**: Introduction of railways, roads, and telegraph systems connecting the region")
                response_parts.append("- **Military Significance**: Served as crucial supply base during both World Wars")
                response_parts.append("- **Economic Hub**: Developed as important commercial center for trade and commerce")
                response_parts.append("- **Administrative Center**: Became regional headquarters for British administration in coastal Andhra")
                response_parts.append("- **Modernization**: Brought Western education, legal systems, and governance structures")
                response_parts.append("- **Port Development**: Expansion of harbor facilities for increased maritime trade")
            elif any(word in text_lower for word in ['role', 'contribute', 'contribution', 'play', 'part']) and (any(word in text_lower for word in ['naval', 'navy', 'military', 'command', 'eastern naval']) or 'eastern naval command' in text_lower) and matched_location == 'visakhapatnam':
                response_parts.append("### Role of Eastern Naval Command in Vizag:")
                response_parts.append("- **Headquarters**: Serves as headquarters for India's eastern naval operations in the Bay of Bengal region")
                response_parts.append("- **Maritime Defense**: Oversees naval defense and security for India's eastern coastline")
                response_parts.append("- **Fleet Management**: Manages warships, submarines, and naval aircraft operations")
                response_parts.append("- **Coastal Protection**: Provides coastal surveillance and protection against maritime threats")
                response_parts.append("- **Disaster Response**: Coordinates naval support during maritime and coastal disasters")
                response_parts.append("- **Training Operations**: Conducts naval training exercises and joint military operations")
                response_parts.append("- **Strategic Importance**: Key component of India's maritime security strategy in the Indo-Pacific region")
            elif any(word in text_lower for word in ['role', 'contribute', 'contribution', 'play', 'part']) and 'freedom movement' in text_lower:
                response_parts.append("### Srikakulam's Role in Indian Freedom Movement:")
                response_parts.append("- Srikakulam district played a significant role in the Indian independence struggle")
                response_parts.append("- The region was actively involved in the Quit India Movement of 1942")
                response_parts.append("- Local freedom fighters organized protests against British rule")
                response_parts.append("- The district witnessed several underground activities and secret meetings")
                response_parts.append("- Many local leaders and youth participated in non-cooperation movements")
                response_parts.append("- The region contributed to the broader Telangana armed struggle")
                response_parts.append("- Freedom fighters from Srikakulam joined national leaders like Gandhi and Nehru")
                response_parts.append("- The area became a center for revolutionary activities in coastal Andhra")
            elif any(word in text_lower for word in ['role', 'contribute', 'contribution', 'play', 'part']) and 'fishing' in text_lower:
                response_parts.append("### Role of Fishing in the Local Economy:")
                response_parts.append("- **Coastal Advantage**: Proximity to Bay of Bengal provides excellent fishing opportunities")
                response_parts.append("- **Livelihood Source**: Fishing employs a significant portion of the coastal population")
                response_parts.append("- **Economic Contribution**: Fish trade contributes substantially to local GDP")
                response_parts.append("- **Export Potential**: Seafood products are exported to other states and countries")
                response_parts.append("- **Traditional Practice**: Fishing is deeply rooted in local culture and traditions")
                response_parts.append("- **Modern Infrastructure**: Government support for modern fishing techniques and equipment")
                response_parts.append("- **Processing Industry**: Fish processing and packaging units provide additional employment")
                response_parts.append("- **Tourism Link**: Fishing activities attract tourists interested in maritime experiences")
            elif any(word in text_lower for word in ['role', 'contribute', 'contribution', 'play', 'part']):
                response_parts.append("- Historical significance and regional importance")
                response_parts.append("- Economic contributions and development impact")
                response_parts.append("- Cultural and social influence")
                response_parts.append("- Tourism and hospitality sector contributions")
                response_parts.append("- Infrastructure and connectivity development")
            elif any(word in text_lower for word in ['language', 'speak', 'spoken']):
                response_parts.append("- Primary language: Telugu (official language of Andhra Pradesh)")
                response_parts.append("- Secondary languages: Hindi, English (widely understood)")
                response_parts.append("- Regional dialects and local variations")
                response_parts.append("- Language used in education and government")
                response_parts.append("- Communication with locals is generally smooth")
            elif any(word in text_lower for word in ['crop', 'agriculture', 'farming']):
                response_parts.append("- Major crops: Rice (primary crop), sugarcane, groundnuts")
                response_parts.append("- Secondary crops: Cotton, tobacco, pulses, oilseeds")
                response_parts.append("- Horticulture: Mangoes, bananas, coconut, vegetables")
                response_parts.append("- Agricultural practices: Both traditional and modern methods")
                response_parts.append("- Irrigation systems: Canals, borewells, and tank irrigation")
            elif any(word in text_lower for word in ['festival', 'celebration', 'event']):
                response_parts.append("### Traditional Festivals in Srikakulam:")
                response_parts.append("- Sankranti (Pongal) - Harvest festival with traditional celebrations")
                response_parts.append("- Ugadi - Telugu New Year with cultural programs")
                response_parts.append("- Dussehra - Victory of good over evil")
                response_parts.append("- Diwali - Festival of lights with community gatherings")
                response_parts.append("- Local temple festivals and religious celebrations")
            elif any(word in text_lower for word in ['industry', 'industrial']):
                response_parts.append("### Developing Industries in Srikakulam:")
                response_parts.append("- **Agro-based Industries**: Rice mills, oil extraction units, and food processing facilities")
                response_parts.append("- **Handicrafts and Handlooms**: Traditional weaving and craft work gaining modern recognition")
                response_parts.append("- **Fisheries and Aquaculture**: Modern fish processing units and export-oriented seafood industries")
                response_parts.append("- **Small-scale Manufacturing**: Textile units, plastic goods, and engineering workshops")
                response_parts.append("- **Tourism Infrastructure**: Hotel chains and hospitality service providers")
                response_parts.append("- **Renewable Energy**: Solar power projects and sustainable energy initiatives")
                response_parts.append("- **Construction and Real Estate**: Growing demand for residential and commercial properties")
                response_parts.append("- **Information Technology**: Emerging IT-enabled services and digital startups")
            elif any(word in text_lower for word in ['climate', 'weather', 'environment', 'disaster']):
                # Check if Bay of Bengal is specifically mentioned
                if 'bay of bengal' in text_lower or 'bay' in text_lower:
                    response_parts.append("### Bay of Bengal's Influence on Srikakulam's Climate:")
                    response_parts.append("- **Temperature Moderation**: The Bay of Bengal acts as a natural temperature regulator, keeping coastal areas 2-4°C cooler than inland regions")
                    response_parts.append("- **Humidity Levels**: Proximity to the bay creates high humidity (70-85%) throughout the year, especially during monsoon")
                    response_parts.append("- **Monsoon Enhancement**: The bay serves as a moisture source, intensifying southwest monsoon rainfall (1200-1600mm annually)")
                    response_parts.append("- **Cyclone Formation**: Warm bay waters (28-32°C) provide energy for tropical cyclone development, making the region cyclone-prone")
                    response_parts.append("- **Coastal Processes**: Bay influences create unique microclimates along the 65km coastline from Kalingapatnam to Gangavaram")
                    response_parts.append("- **Sea Breeze Effect**: Daily sea-land breeze patterns moderate extreme temperatures and influence local weather")
                    response_parts.append("- **Storm Surge Risk**: Low-lying coastal areas face flooding risks during cyclonic events due to bay surge")
                else:
                    response_parts.append("- Tropical climate with hot summers and moderate winters")
                    response_parts.append("- Monsoon season brings heavy rainfall")
                    response_parts.append("- Coastal influence moderates temperatures")
                    response_parts.append("- Common natural disasters: Cyclones, floods during monsoon")
                    response_parts.append("- Environmental challenges: Coastal erosion, water management")
            elif any(word in text_lower for word in ['forest', 'wildlife', 'sanctuary']):
                response_parts.append("- Tropical forests and coastal vegetation")
                response_parts.append("- Mangrove forests along coastal areas")
                response_parts.append("- Local wildlife including birds and small mammals")
                response_parts.append("- Protected areas and conservation efforts")
                response_parts.append("- Eco-tourism opportunities in natural areas")
            else:
                # Default to location facts
                for fact in location_data['location_facts']:
                    response_parts.append(f"- {fact}")
        
        else:
            # Provide comprehensive information if no specific category is requested
            response_parts.append("\n### Location Facts:")
            for fact in location_data['location_facts']:
                response_parts.append(f"- {fact}")
                
            response_parts.append("\n### Top Tourist Attractions:")
            for attraction in location_data['tourist_attractions']:
                response_parts.append(f"- {attraction}")
                
            response_parts.append("\n### Hotels and Accommodations:")
            for hotel in location_data['hotels']:
                response_parts.append(f"- {hotel}")
                
            response_parts.append("\n### Cultural Etiquette Tips:")
            for tip in location_data['cultural_etiquette']:
                response_parts.append(f"- {tip}")
                
            response_parts.append("\n### Transportation Safety:")
            for tip in location_data['transportation_safety']:
                response_parts.append(f"- {tip}")
        
        return "\n".join(response_parts)

    def _generate_location_response(self, text_en: str) -> str:
        """Generate response for location-related queries."""
        # Extract potential location names from the text
        # This is a simplified approach - in practice, you might use NLP techniques
        words = text_en.split()
        for word in words:
            # Skip common question words
            if word.lower() in ['where', 'is', 'are', 'in', 'the', 'a', 'an']:
                continue
            # Try to get location info
            location_info = self.get_location_info(word)
            if location_info:
                contacts = location_info['contacts']
                return f"""Emergency contacts for {location_info['location']}:
Police: {contacts.get('police', 'Not available')}
Ambulance: {contacts.get('ambulance', 'Not available')}
Fire: {contacts.get('fire', 'Not available')}
General Emergency: {contacts.get('general', 'Not available')}"""
        
        return """I can help you find emergency contacts for any country or major city. 
Please specify which location you're interested in."""

    def _generate_safety_response(self) -> str:
        """Generate response for safety-related queries."""
        return """## Personal Safety While Traveling

**Key Safety Tips:**
- Avoid isolated areas at night
- Keep valuables secure and out of sight
- Share your itinerary with someone trustworthy
- Stay aware of your surroundings
- Trust your instincts if something feels wrong

## General Rules & Regulations Across the World

- **Passport Validity:** Must be valid for at least 6 months beyond your travel dates
- **Travel Insurance:** Some countries require it
- **Visa Requirements:** Vary by nationality and destination
- **Customs Regulations:** Restrict certain items (food, plants, medicines)
- **Local Laws:** May differ significantly from your home country"""

    def _generate_accommodation_response(self) -> str:
        """Generate response for accommodation-related queries."""
        return """## Choosing Safe Accommodations

**Selection Criteria:**
- Look for well-reviewed establishments in safe neighborhoods
- Check that they have 24-hour reception, secure entry systems, and good lighting
- Read cancellation policies carefully
- Verify included amenities (breakfast, Wi-Fi, parking)

## Hotel Rules & Regulations Worldwide

- **Check-in/Check-out:** Typically after 2-3 PM for check-in, before noon for check-out
- **Payment:** Most hotels require a credit card deposit
- **Noise:** Restrictions usually apply after 10 PM
- **Smoking:** Policies vary (designated rooms or floors)
- **Registration:** Some countries require guest registration with local police"""

    def _generate_transportation_response(self) -> str:
        """Generate response for transportation-related queries."""
        return """## Safe Transportation Practices

**Best Practices:**
- Use licensed taxis or ride-sharing services
- Avoid displaying valuables during transit
- Sit behind the driver in taxis
- Share ride details with trusted contacts

## Transportation Rules Globally

- **Driving:** License requirements vary (international driving permit often needed)
- **Seat Belts:** Laws are enforced in most countries
- **DUI:** Zero tolerance in many places
- **Public Transit:** Etiquette differs (quiet cars, designated seating)
- **Ride-Sharing:** Regulations vary by city and country"""

    def _generate_health_response(self) -> str:
        """Generate response for health-related queries."""
        return """## Health Considerations for Travelers

**Essential Health Preparations:**
- Carry a basic first aid kit and any necessary medications
- Know the location of nearby medical facilities at your destination
- Consider travel insurance that covers medical emergencies
- Check vaccination requirements for your destination

## Medical Rules & Regulations

- **Vaccinations:** Some countries require yellow fever vaccination
- **Medications:** Prescription medications may need special documentation
- **Insurance:** Health insurance may not cover international travel
- **Facilities:** Quality varies greatly worldwide
- **Emergency Numbers:** Differ by country (911, 112, 999, etc.)"""

    def _generate_culture_response(self) -> str:
        """Generate response for cultural information queries."""
        return """## Cultural Awareness Tips

**Key Considerations:**
- Respect local customs and dress codes, especially in religious sites
- Learn basic phrases in the local language
- Ask permission before photographing people
- Understand local tipping practices
- Be aware of religious observances and holidays

## Cultural Regulations Worldwide

- **Dress Codes:** Required in religious sites
- **Photography:** Restrictions at government/military sites
- **Gestures:** Some hand gestures may be offensive
- **Business:** Card exchange etiquette in Asia
- **Dining:** Etiquette varies (chopsticks, eating with hands, etc.)"""

    def _generate_communication_response(self) -> str:
        """Generate response for communication-related queries."""
        return """## Communication Strategies

**Effective Communication Tips:**
- Learning a few key phrases in the local language can be helpful
- Consider downloading offline translation apps
- Register with your embassy for emergency communications
- Save important phone numbers (hotel, embassy, emergency contacts)
- Check data roaming charges or purchase local SIM cards

## Communication Rules

- **Driving:** Mobile phone usage while driving may be illegal
- **Internet:** Censorship exists in some countries
- **Social Media:** Restrictions in certain regions
- **Emergency:** Systems vary (112 in EU, 911 in US, etc.)"""

    def _generate_financial_response(self) -> str:
        """Generate response for financial-related queries."""
        return """## Financial Travel Tips

**Money Management Best Practices:**
- Notify your bank of travel plans to avoid card blocks
- Carry a mix of cash and cards
- Use ATMs in secure locations like banks or hotels
- Keep emergency funds separate

## Financial Regulations

- **Currency:** Declaration required for amounts over certain thresholds
- **Cards:** Chip and PIN requirements in many countries
- **ATMs:** May have daily withdrawal limits
- **Exchange:** Rates and fees vary by provider
- **Restrictions:** Some countries restrict foreign currency exchange"""

    def _generate_documentation_response(self) -> str:
        """Generate response for documentation-related queries."""
        return """## Essential Travel Documents

**Document Safety Tips:**
- Keep copies of important documents in a separate location
- Store originals securely
- Ensure your passport has adequate validity for your stay
- Register with your embassy

## Document Requirements Worldwide

- **Passport:** Validity minimum 6 months beyond travel dates
- **Visa:** Requirements vary by nationality and destination
- **Insurance:** Required by some countries
- **Proof of Travel:** Onward travel may be requested at entry
- **Health Certificates:** Yellow fever certificate required for certain countries"""

    def _generate_weather_response(self) -> str:
        """Generate response for weather-related queries."""
        return """## Weather Preparedness

**Preparation Guidelines:**
- Check weather forecasts regularly
- Pack appropriate clothing
- Be aware of seasonal risks like monsoons or extreme temperatures
- Have contingency plans for severe weather

## Weather Regulations & Considerations

- **Warnings:** Issued by local meteorological services
- **Advisories:** During hurricanes, typhoons, or blizzards
- **Closures:** Seasonal closure of attractions or roads
- **Attire:** Climate-appropriate requirements (religious sites, formal venues)
- **Shelters:** Emergency locations vary by region"""

    def _generate_legal_response(self) -> str:
        """Generate response for legal information queries."""
        return """## Important Legal Considerations

**Key Legal Points:**
- Laws vary significantly between countries
- Ignorance of local laws is not a defense
- Penalties for violations can be severe
- Some acts legal at home may be criminal abroad
- Drug laws are particularly strict in many countries

## Common Legal Issues for Travelers

- **Substances:** Possession of prohibited items (even prescription medications)
- **Photography:** Restrictions at government/military sites
- **Dress Codes:** Violations in conservative areas
- **Alcohol:** Consumption in restricted areas
- **Public Behavior:** Expectations for noise, dress, and conduct"""

    def _generate_general_response(self) -> str:
        """Generate general response when no specific intent is identified."""
        return """## How Can I Help You?

Please ask a specific question about:

- **Travel Safety:** Tips for staying safe during your journey
- **Emergency Contacts:** Local emergency numbers by location
- **Cultural Information:** Local customs and etiquette
- **Health & Medical:** Vaccinations, health precautions
- **Transportation:** Safe travel options
- **Accommodation:** Safe places to stay
- **Legal Requirements:** Visa, documentation, regulations

I'm here to provide structured, helpful information for your travel needs."""

    def _generate_location_response(self, text_en: str) -> str:
        """Generate response for location-related queries."""
        # Extract potential location names from the text
        # This is a simplified approach - in practice, you might use NLP techniques
        words = text_en.split()
        for word in words:
            # Skip common question words
            if word.lower() in ['where', 'is', 'are', 'in', 'the', 'a', 'an']:
                continue
            # Try to get location info
            location_info = self.get_location_info(word)
            if location_info:
                contacts = location_info['contacts']
                return f"""Emergency contacts for {location_info['location']}:
Police: {contacts.get('police', 'Not available')}
Ambulance: {contacts.get('ambulance', 'Not available')}
Fire: {contacts.get('fire', 'Not available')}
General Emergency: {contacts.get('general', 'Not available')}"""
        
        return """I can help you find emergency contacts for any country or major city. 
Please specify which location you're interested in."""