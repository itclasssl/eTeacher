#!/usr/bin/env python3
"""MindGlass site generator. Edit CONFIG / content below, then run:  python3 build.py"""
import json, os, html
from urllib.parse import quote

# ======================= CONFIG: EDIT THESE =======================
SITE_URL = "https://YOUR-USERNAME.github.io/YOUR-REPO"   # no trailing slash
BRAND    = "Amithafz Psychology"
WA       = "94729622034"
PHONE    = "072 962 2034"
EMAIL    = "hello@amithafz.com"
SOCIAL   = {"Facebook": "https://web.facebook.com/AmithafzPsychologicalandCounsellingServices/",
            "Instagram": "https://www.instagram.com/itclasssl2/",
            "YouTube": "https://www.youtube.com/playlist?list=PLDI618nb9deY",
            "TikTok": "https://www.tiktok.com/@onlinelearningitclassso1",
            "LinkedIn": "https://www.linkedin.com/in/amithafz-educator-tutor-psychology-ict-digital-marketer-74494a123/"}
TEAM = [  # name, role, introduction, [(section title, paragraphs (text) or bullet list)]
 ("Sajeeha Fayaz", "Proprietor | Special Needs Teacher | Psychological Counsellor | Lecturer | Life Skills Trainer | Motivational Speaker",
  "Psychology Master's graduate, qualified in Psychological Counselling, with experience in special-needs support, counselling training, psychology teaching and creative education. Passionate about child development, inclusive learning, emotional wellbeing and personal development.",
  [("Relevant skills", ["Peer / Online Listener and Well-being Coach",
                        "Special-needs support, child-centred learning and behavioural observation",
                        "Emotional regulation and communication support",
                        "Art, craft, painting and creative activities",
                        "Classroom support and lesson preparation",
                        "Parent communication and teamwork"]),
   ("Professional experience", ["Special Needs Therapist – Ceylon Steps Rehabilitation Center",
                                "Online Lecturer in Psychology – Orinsto Institute",
                                "Trainee Counsellor – Mindsight Psychological Services",
                                "Psychology Intern – Psychology Life Center",
                                "Proprietor / Creative Activities Facilitator – Amithafz Education"]),
   ("Education", ["MSc in Psychological Counselling / Counselling Psychology – Girne American University",
                  "BSc in General Psychology – Girne American University",
                  "HND in General Psychology – Colombo Institute of Research and Psychology"]),
   ("Languages", "Tamil, English and Sinhala")]),
 ("Shazna Naushard", "Psychological Counsellor | Lecturer | Life Skills Trainer | Motivational Speaker",
  "",
  [("Academic background and qualifications", ["Bachelor's Degree in Social Science (Psychology)",
      "MSc Candidate in Psychological Counselling",
      "Advanced Certificate in Psychopharmacology (Ongoing)",
      "NLP Practitioner",
      "Additional professional certifications and specialised counselling training",
      "Practical experience in counselling, psychological assessment and mental health support"]),
   ("Professional experience", ["Lecturer at several higher education institutions",
      "Instructor at Ilmbook",
      "Founder of Sakeen Wellbeing Center",
      "Professional Psychological Counsellor",
      "Life Skills Trainer and Motivational Speaker",
      "Conducts onsite and online mental health awareness programmes, training sessions and personal development workshops"]),
   ("Areas of expertise and interests", ["Psychological Counselling and Mental Health",
      "Emotional Intelligence and Self-awareness",
      "Stress Management and Coping Skills",
      "Personal Development and Life Skills",
      "Human Behaviour and Relationships",
      "Mental Health Education and Awareness"]),
   ("Professional approach", ["Promotes empathy and meaningful communication",
      "Encourages emotional wellbeing and resilience",
      "Makes psychological knowledge practical and accessible",
      "Empowers individuals to overcome challenges and build healthier relationships",
      "Committed to continuous learning and holistic personal development"])]),
]
SLOTS = [  # Amithafz's available times: "English|Sinhala|Tamil" day, time
 ("Monday – Friday|සඳුදා – සිකුරාදා|திங்கள் – வெள்ளி", "8.00 AM – 5.00 PM"),
 ("Saturday|සෙනසුරාදා|சனி", "8.00 AM – 3.00 PM"),
 ("Sunday|ඉරිදා|ஞாயிறு", "By appointment|හමුවීම් මගින්|முன்பதிவின் மூலம்"),
]
PLAYLIST = "PLDI618nb9deY"  # YouTube playlist ID shown on the Articles page
ARTICLES = [  # (link, title, date). Newest first. link = YouTube video ID, or a full LinkedIn / Facebook / website URL:
 # ('https://www.linkedin.com/pulse/your-article', 'My LinkedIn article', 'Dec 17, 2026'),
 # ('https://www.facebook.com/yourpage/posts/123', 'My Facebook post', 'Dec 17, 2026'),
 ('WSKTk9xmkv8', 'HUMANISTIC PSYCHOLOGY EXPLAINED MASLOW, CARL ROGERS, ROLLO MAY VIKTOR FRANKL #tutorial #psychology', 'New video'),
 ('https://www.linkedin.com/pulse/what-humanistic-psychology-how-do-people-develop-full-amithafz-p5tcc/', 'What is Humanistic Psychology? How do people develop their full potential, find meaning in life and achieve personal growth?', 'New article'),
 ('XFKUbjhsJKU', 'Positive Thinking மற்றும் Positive Psychology Interventions இடையிலான வேறுபாடு சிறந்தஎதிர்காலம் #tami', 'New video'),
 ('https://www.linkedin.com/pulse/%E0%AE%A8%E0%AE%B0%E0%AE%AE%E0%AE%B1-%E0%AE%89%E0%AE%B3%E0%AE%B5%E0%AE%AF%E0%AE%B2-%E0%AE%A4%E0%AE%B2%E0%AE%AF%E0%AE%9F%E0%AE%95%E0%AE%B3-positive-psychology-interventions-amithafz-2068c/', 'நேர்மறை உளவியல் தலையீடுகள் (Positive Psychology Interventions): மகிழ்ச்சியான மற்றும் அர்த்தமுள்ள வாழ்க்கையை உருவாக்கும் அறிவியல்', 'New article'),
 ('0uPbB8-DRTI', 'மாதவிடாய் சுழற்சி மற்றும் மனநலம் பெண்களின் உணர்ச்சிப் பயணத்தை | Menstrual Cycle', 'Nov 24, 2026'),
 ('QyF8-quBH7I', 'மன அழுத்தத்தை சமாளிப்பது எப்படி 5 Stress Management Tips in Tamil How to Control Emotion', 'Nov 20, 2026'),
 ('yss26dP2ZnQ', 'மனச்சோர்வுக்கும் குடல் ஆரோக்கியத்திற்கும் என்ன தொடர்பு? | Psychology Tamil Popular Online Resources', 'Nov 14, 2026'),
 ('4YLB0ZEKSmI', 'பள்ளி குழந்தைகள் எதிர்கொள்ளும் கவனக்குறைவு மற்றும் மருத்துவ முறைகள் பற்றி', 'Nov 3, 2026'),
 ('aQsW6WDez0U', 'Sleep தூக்கமின்மை & உடல் பருமன் & அதன் தீர்வுகள் | இரவில் சரியான தூக்கம் இல்லையா', 'Sep 6, 2026'),
 ('rVp7yYnQ8Ws', "குழந்தைகளின் மனநலத்தை வளர்க்கும் 5 வழிகள் | Children's Mental development?", 'Sep 3, 2026'),
 ('8BaCP5SopQg', 'அபூர்வ ரகசியங்களை பற்றி உலகம் அறிய AI குரல் வழியாக அறியாத நாளமில்லா சுரப்பி மண்டலம்', 'Aug 24, 2026'),
 ('oLG6hz5A4zY', 'மனித மூளை எப்படி செயல்படுகிறது? 🧠 | முன்மூளை நடுமூளை பின்மூளை | Memory Emotions Behaviour Explained', 'Aug 17, 2026'),
 ('QnzYWleXUoU', 'Overthinking-ஐ நிறுத்த முடியவில்லையா? காரணம் உங்கள் மனம் அல்ல, மூளை எப்படி செயல்படுகிறது என்பதுதான்!', 'Aug 5, 2026'),
 ('L8YJkmLveDY', 'What is the meaning of humanistic Psychology in Tamil மனிதநேய_உளவியல்', 'Jul 26, 2026'),
 ('L5UJ_CQIdI4', 'What is an informative illustration? கெஸ்டால்ட் உளவியலி Gestalt Psychology in Tamil Day3', 'Jul 20, 2026'),
 ('JGh0GlEnGJs', 'What is Psychoanalysis? Theory Explained for Beginners in Tamil பிராய்டும்_நனவிலி_மனமும்', 'Jul 19, 2026'),
 ('BamV_zkljVQ', 'What Is Behaviorism in Tamil நடத்தைவியல்_அறிமுகம் Day 01', 'Jul 16, 2026'),
 ('https://www.linkedin.com/pulse/we-have-eyes-do-seek-knowledge-living-blindness-sajeeha-fayaz-ito6c/', 'If We Have Eyes but Do Not Seek Knowledge, Are We Not Living in Blindness?', '6 min read', 'The Gap Between Education and Knowledge – What Are We Really Seeking? Academic qualifications are growing, but is the pursuit of knowledge growing too?…'),
 ('https://www.linkedin.com/pulse/search-happiness-journey-towards-inner-peace-sajeeha-fayaz-ktsoc/', 'The Search for Happiness or the Journey Towards Inner Peace?', '5 min read', 'A psychological perspective on what truly makes life meaningful. In life, many of us spend years searching for happiness. We believe that happiness will arrive when we earn more money, achieve a higher…'),
 ('https://www.linkedin.com/pulse/beyond-menstruation-overlooked-psychological-impact-phase-fayaz-hvx2c/', 'Beyond Menstruation: The Overlooked Psychological Impact of the Premenstrual Phase', '6 min read', "Understanding PMS, PMDD and women's emotional wellbeing. When we talk about menstruation, what usually comes to mind? Physical discomfort, abdominal cramps, bleeding, headaches and fatigue. But there is…"),
 ('https://www.linkedin.com/pulse/three-education-philosophies-one-future-we-raising-academic-fayaz-fpqkc/', 'Three Education Philosophies, One Future: Are We Raising Academic Competitors, Happy Learners or Psychologically Resilient Thinkers?', '8 min read', "A global perspective on children's cognitive development and psychological well-being. Imagine three children growing up in three different…"),
 ('https://www.linkedin.com/pulse/women-were-already-empowered-ancient-times-so-why-we-still-fayaz-xd7qc/', 'Women Were Already Empowered in Ancient Times… So Why Are We Still Talking About Women Empowerment?', '6 min read', "Ancient women were leaders, scholars, entrepreneurs and protectors. What changed in our society? Today, we frequently hear discussions about women's empowerment. Women should be educated. Women should…"),
]
# ==================================================================

L = ["en", "si", "ta"]
LN = {"en": "English", "si": "සිංහල", "ta": "தமிழ்"}
def T(s):  # "en|si|ta" -> dict
    return dict(zip(L, s.split("|")))

U = {k: T(v) for k, v in {
"home":"Home|මුල් පිටුව|முகப்பு",
"services":"Our Services|අපගේ සේවා|எமது சேவைகள்",
"appointments":"Appointments|හමුවීම්|சந்திப்புகள்",
"topics":"Topics|මාතෘකා|தலைப்புகள்",
"courses":"Courses|පාඨමාලා|பாடநெறிகள்",
"articles":"Articles|ලිපි|கட்டுரைகள்",
"contact":"Contact|සම්බන්ධ වන්න|தொடர்பு",
"search":"Search…|සොයන්න…|தேடுக…",
"book":"Book a session|වේලාවක් වෙන්කරන්න|சந்திப்பை பதிவு செய்க",
"more":"Learn more|තව දැනගන්න|மேலும் அறிய",
"name":"Your name|ඔබේ නම|உங்கள் பெயர்",
"phone":"Phone / WhatsApp|දුරකථන / WhatsApp|தொலைபேசி / WhatsApp",
"email":"Email (optional)|ඊමේල් (අත්‍යවශ්‍ය නොවේ)|மின்னஞ்சல் (விருப்பம்)",
"type":"Service needed|අවශ්‍ය සේවාව|தேவையான சேவை",
"date":"Preferred date|කැමති දිනය|விரும்பும் திகதி",
"time":"Preferred time|කැමති වේලාව|விரும்பும் நேரம்",
"lang":"Preferred language|කැමති භාෂාව|விரும்பும் மொழி",
"msg":"Message (optional)|පණිවිඩය (අත්‍යවශ්‍ය නොවේ)|செய்தி (விருப்பம்)",
"consent":"I agree to send these details to the counselling team.|මෙම විස්තර උපදේශන කණ්ඩායමට යැවීමට මම එකඟ වෙමි.|இந்த விவரங்களை ஆலோசனைக் குழுவுக்கு அனுப்ப சம்மதிக்கிறேன்.",
"sendwa":"Submit via WhatsApp|WhatsApp මගින් යවන්න|WhatsApp மூலம் அனுப்புக",
"sendmail":"Submit via Email|ඊමේල් මගින් යවන්න|மின்னஞ்சல் மூலம் அனுப்புக",
"privacy":"Nothing is stored on this website. Your app opens with the message ready for you to review and send.|මෙම වෙබ් අඩවියේ කිසිවක් ගබඩා නොවේ. ඔබට පරීක්ෂා කර යැවීමට පණිවිඩය සූදානම්ව විවෘත වේ.|இந்த இணையதளத்தில் எதுவும் சேமிக்கப்படாது. நீங்கள் சரிபார்த்து அனுப்ப செய்தி தயாராகத் திறக்கும்.",
"crisis":"In crisis or feeling unsafe? You don't have to be alone. This site is not an emergency service.|අර්බුදයකද, අනාරක්ෂිත බවක් දැනේද? ඔබ තනිවිය යුතු නැහැ. මෙය හදිසි සේවාවක් නොවේ.|நெருக்கடியில் உள்ளீர்களா? நீங்கள் தனியாக இருக்க வேண்டியதில்லை. இது அவசர சேவை அல்ல.",
"amb":"Ambulance|ගිලන් රථ|ஆம்புலன்ஸ்",
"mh":"Mental health helpline|මානසික සෞඛ්‍ය උපකාරක සේවය|மனநல உதவி எண்",
"cs":"24/7 crisis support|පැය 24 අර්බුද සහාය|24 மணி நெருக்கடி உதவி",
"syllabus":"View syllabus|විෂය නිර්දේශය බලන්න|பாடத்திட்டத்தைப் பார்க்க",
"team":"Our counsellors|අපගේ උපදේශකවරු|எமது ஆலோசகர்கள்",
"faq":"Common questions|නිතර අසන ප්‍රශ්න|பொதுவான கேள்விகள்",
"disc":"Information here is educational and is not a diagnosis. Medication is prescribed only by a qualified doctor.|මෙහි තොරතුරු අධ්‍යාපනික වන අතර රෝග විනිශ්චයක් නොවේ. ඖෂධ නියම කරනු ලබන්නේ සුදුසුකම්ලත් වෛද්‍යවරයකු පමණි.|இத்தகவல்கள் கல்வி நோக்கிலானவை, நோயறிதல் அல்ல. மருந்துகள் தகுதியான மருத்துவரால் மட்டுமே வழங்கப்படும்.",
"topicsub":"Choose what feels closest to you. We'll start the conversation from there.|ඔබට ළඟම දැනෙන දේ තෝරන්න. අපි එතැනින් කතාව පටන් ගනිමු.|உங்களுக்கு நெருக்கமானதைத் தேர்ந்தெடுங்கள். அங்கிருந்து பேசத் தொடங்குவோம்.",
"chat":"Chat on WhatsApp|WhatsApp හි කතා කරන්න|WhatsApp இல் பேசுங்கள்",
"pause":"Pause|නවත්වන්න|இடைநிறுத்து",
"play":"Play|ධාවනය|இயக்கு",
"tag":"Psychology & Counselling|මනෝවිද්‍යාව සහ උපදේශනය|உளவியல் & ஆலோசனை",
"apsub":"Choose what you need and send the form. We reply on WhatsApp or email.|ඔබට අවශ්‍ය දේ තෝරා පෝරමය යවන්න. අපි WhatsApp හෝ ඊමේල් මගින් පිළිතුරු දෙන්නෙමු.|உங்களுக்குத் தேவையானதைத் தேர்ந்து படிவத்தை அனுப்புங்கள். WhatsApp அல்லது மின்னஞ்சலில் பதிலளிப்போம்.",
"morning":"Morning|උදේ|காலை",
"afternoon":"Afternoon|දහවල්|பிற்பகல்",
"evening":"Evening|සවස|மாலை",
"filter":"Filter topics…|මාතෘකා සොයන්න…|தலைப்புகளைத் தேடுக…",
"slots":"Available time slots|හමුවිය හැකි වේලාවන්|சந்திக்கக்கூடிய நேரங்கள்",
"videos":"Psychology and counselling videos|මනෝවිද්‍යාව සහ උපදේශන වීඩියෝ|உளவியல் மற்றும் ஆலோசனை காணொளிகள்",
"vhint":"Tap the playlist icon at the top of the player to see all videos.|සියලු වීඩියෝ බැලීමට ප්ලේයරයේ ඉහළ ඇති playlist අයිකනය ඔබන්න.|அனைத்து காணொளிகளையும் பார்க்க, player-இன் மேலே உள்ள playlist ஐகானைத் தட்டவும்.",
"yt":"View all videos on YouTube|සියලු වීඩියෝ YouTube හි බලන්න|அனைத்து காணொளிகளையும் YouTube இல் பார்க்க",
"med":"Don't stop or change prescribed medication without talking to your doctor.|ඔබේ වෛද්‍යවරයා සමඟ කතා නොකර නියම කළ ඖෂධ නවත්වන්න හෝ වෙනස් කරන්න එපා.|உங்கள் மருத்துவரிடம் பேசாமல், பரிந்துரைக்கப்பட்ட மருந்துகளை நிறுத்தவோ மாற்றவோ வேண்டாம்.",
"watch":"Watch on|නරඹන්න:|பார்க்க:",
"read":"Read on|කියවන්න:|படிக்க:",
"all":"All|සියල්ල|அனைத்தும்",
"other":"Other|වෙනත්|பிற",
"noart":"No articles in this category yet.|මෙම කාණ්ඩයේ තවම ලිපි නැත.|இந்த வகையில் இன்னும் கட்டுரைகள் இல்லை.",
"readart":"Read article|ලිපිය කියවන්න|கட்டுரையைப் படிக்க",
"noresult":"No results|ප්‍රතිඵල නැත|முடிவுகள் இல்லை",
}.items()}

SERVICES = [("💍",T("Premarital Counselling|විවාහයට පෙර උපදේශනය|திருமணத்திற்கு முந்தைய ஆலோசனை"),T("Building a strong foundation for marriage|විවාහයට ශක්තිමත් පදනමක් ගොඩනැගීම|திருமணத்திற்கு வலுவான அடித்தளம்")),
("🤝",T("Marital Counselling|විවාහ උපදේශනය|திருமண ஆலோசனை"),T("Strengthening your relationship|ඔබේ සබඳතාව ශක්තිමත් කිරීම|உங்கள் உறவை வலுப்படுத்துதல்")),
("🧠",T("Psychological Counselling|මනෝවිද්‍යාත්මක උපදේශනය|உளவியல் ஆலோசனை"),T("Counselling for psychological concerns|මානසික ගැටලු සඳහා උපදේශනය|உளவியல் பிரச்சினைகளுக்கான ஆலோசனை")),
("🎓",T("Educational Counselling|අධ්‍යාපනික උපදේශනය|கல்வி ஆலோசனை"),T("Supporting your education journey|ඔබේ අධ්‍යාපන ගමනට සහාය|உங்கள் கல்விப் பயணத்திற்கு ஆதரவு")),
("💼",T("Work-Related Stress|රැකියා ආතතිය|வேலை மன அழுத்தம்"),T("Support to help individuals manage work-related stress|රැකියා ආතතිය කළමනාකරණයට සහාය|வேலை அழுத்தத்தைக் கையாள ஆதரவு")),
("🌿",T("Adjustment Issues|අනුවර්තන ගැටලු|மாற்றத்திற்கு ஏற்ப வாழ்தல்"),T("Support for individuals experiencing adjustment issues|ජීවිතයේ වෙනස්කම්වලට හැඩගැසීමට සහාය|வாழ்க்கை மாற்றங்களைச் சமாளிக்க ஆதரவு")),
("🌱",T("Personal Development|පෞරුෂ සංවර්ධනය|தனிநபர் மேம்பாடு"),T("Helping individuals unlock their full potential|ඔබේ පූර්ණ හැකියාව අවදි කිරීම|உங்கள் முழுத் திறனை வெளிக்கொணர்தல்")),
("📋",T("Internship Training for Counselling Students|උපදේශන සිසුන්ට සීමාවාසික පුහුණුව|ஆலோசனை மாணவர்களுக்கான உள்ளகப் பயிற்சி"),T("Hands-on experience applying classroom learning in real-world settings|පන්තියේ දැනුම සැබෑ පරිසරයක යෙදීමට ප්‍රායෝගික අත්දැකීම්|வகுப்பறைக் கற்றலை நடைமுறையில் பயன்படுத்தும் அனுபவம்"))]

SERVICES += [
("👂",T("Active Listening Sessions|ක්‍රියාකාරී සවන්දීමේ සැසි|செயலூக்கமான செவிமடுப்பு அமர்வுகள்"),T("One-on-one support and a dedicated space to talk and feel heard|කතා කිරීමට සහ ඔබට සවන්දෙන බව දැනීමට තනි පුද්ගල සහාය|பேசவும் கேட்கப்படுவதை உணரவும் தனிநபர் ஆதரவு")),
("📚",T("Psychology Courses|මනෝවිද්‍යා පාඨමාලා|உளவியல் பாடநெறிகள்"),T("Courses in counselling and psychology, with a syllabus for each|උපදේශනය සහ මනෝවිද්‍යාව පිළිබඳ පාඨමාලා සහ විෂය නිර්දේශ|ஆலோசனை, உளவியல் பாடநெறிகளும் பாடத்திட்டங்களும்")),
("🏫",T("School for Special Needs|විශේෂ අවශ්‍යතා සහිත දරුවන් සඳහා පාසල|விசேட தேவையுடைய பிள்ளைகளுக்கான பாடசாலை"),T("Morning and afternoon development programmes for children aged 5 to 12|වයස 5 සිට 12 දක්වා දරුවන්ට උදෑසන සහ දහවල් සංවර්ධන වැඩසටහන්|5 முதல் 12 வயதுப் பிள்ளைகளுக்கு காலை, பிற்பகல் மேம்பாட்டுத் திட்டங்கள்")),
("🌿",T("Therapies|ප්‍රතිකාර ක්‍රම|சிகிச்சை முறைகள்"),T("CBT, mindfulness, counselling and other approaches to support you|CBT, සිහිය, උපදේශනය සහ වෙනත් සහාය ක්‍රම|CBT, மனநிறைவுக் கவனம், ஆலோசனை மற்றும் பிற அணுகுமுறைகள்")),
]
SVC_LINK = {8:"topics.html#listening", 9:"courses.html", 10:"topics.html#special", 11:"topics.html#therapies"}
BOOK = [T(x) for x in ["Listener|සවන්දෙන්නෙක්|செவிமடுப்பவர்","In-person meeting|මුහුණට මුහුණ හමුව|நேரடி சந்திப்பு","Online counselling|මාර්ගගත උපදේශනය|இணையவழி ஆலோசனை","Psychological testing|මනෝවිද්‍යාත්මක පරීක්ෂණ|உளவியல் பரிசோதனை","Trainings and courses|පුහුණු සහ පාඨමාලා|பயிற்சிகள் மற்றும் பாடநெறிகள்"]]

TOPICS = [(T("Conditions|තත්ත්වයන්|நிலைமைகள்"),["ADHD|ADHD|ADHD","Addiction|ඇබ්බැහිය|அடிமையாதல்","Anxiety|කාංසාව|பதகளிப்பு","Bipolar|ද්විධ්‍රැව තත්ත්වය|இருமுனைக் கோளாறு","Depression|විෂාදය|மனச்சோர்வு","Eating disorder|ආහාර ගැනීමේ ආබාධ|உணவுக் கோளாறு","OCD|OCD|OCD","Panic|භීතිකාව|திடீர் பீதி","PTSD|PTSD|PTSD","Trauma|මානසික කම්පනය|மன அதிர்ச்சி","Suicide|සියදිවි හානිකර ගැනීමේ සිතුවිලි|தற்கொலை எண்ணங்கள்","Self-harm|ස්වයං හානි|சுய தீங்கு"]),
(T("Therapies|ප්‍රතිකාර ක්‍රම|சிகிச்சை முறைகள்"),["CBT|CBT|CBT","Counselling|උපදේශනය|ஆலோசனை","Medication|ඖෂධ|மருந்து","Mindfulness|සිහිය|மனநிறைவுக் கவனம்","Psychoanalysis|මනෝවිශ්ලේෂණය|உளப்பகுப்பாய்வு","Psychiatry|මනෝ වෛද්‍ය විද්‍යාව|உளமருத்துவம்","Psychology|මනෝවිද්‍යාව|உளவியல்","Therapy|චිකිත්සාව|சிகிச்சை"]),
(T("Identity and relationships|අනන්‍යතාව සහ සබඳතා|அடையாளமும் உறவுகளும்"),["Race|ජාතිය|இனம்","Relationships|සබඳතා|உறவுகள்","Parenting|දෙමාපියකම|பிள்ளை வளர்ப்பு","Divorce|දික්කසාදය|விவாகரத்து","Social justice|සමාජ සාධාරණත්වය|சமூக நீதி"]),
(T("Personal themes|පෞද්ගලික තේමා|தனிப்பட்ட கருப்பொருள்கள்"),["Abuse|අපයෝජනය|துஷ்பிரயோகம்","Dreams|සිහින|கனவுகள்","Personality|පෞරුෂය|ஆளுமை","Wellbeing|යහපැවැත්ම|நல்வாழ்வு","Sleep|නින්ද|தூக்கம்","Stress|ආතතිය|மன அழுத்தம்"])]

COURSES = [  # category, syllabus modules
(T("Certificate in Counselling|උපදේශන සහතික පාඨමාලාව|ஆலோசனைச் சான்றிதழ்"),["Foundations of counselling|උපදේශනයේ මූලික කරුණු|ஆலோசனையின் அடிப்படைகள்","Listening and communication|සවන්දීම සහ සන්නිවේදනය|செவிமடுத்தலும் தொடர்பாடலும்","Ethics and confidentiality|ආචාර ධර්ම සහ රහස්‍යභාවය|நெறிமுறைகளும் இரகசியத்தன்மையும்","Supervised practice|අධීක්ෂිත පුහුණුව|மேற்பார்வைப் பயிற்சி"]),
(T("Applied Psychology|ව්‍යවහාරික මනෝවිද්‍යාව|பிரயோக உளவியல்"),["Introduction to psychology|මනෝවිද්‍යාවට හැඳින්වීම|உளவியல் அறிமுகம்","Human development|මානව සංවර්ධනය|மனித வளர்ச்சி","Mental health basics|මානසික සෞඛ්‍යයේ මූලිකාංග|மனநல அடிப்படைகள்","Case studies|සිද්ධි අධ්‍යයන|நிகழ்வு ஆய்வுகள்"]),
(T("Marriage and Family|විවාහය සහ පවුල|திருமணமும் குடும்பமும்"),["Family systems|පවුල් පද්ධති|குடும்ப அமைப்புகள்","Conflict resolution|ගැටුම් නිරාකරණය|முரண்பாட்டுத் தீர்வு","Parenting skills|දෙමාපිය කුසලතා|பெற்றோர் திறன்கள்"]),
(T("Child and Educational Psychology|ළමා සහ අධ්‍යාපන මනෝවිද්‍යාව|சிறுவர், கல்வி உளவியல்"),["Child behaviour|ළමා චර්යාව|சிறுவர் நடத்தை","Learning difficulties|ඉගෙනුම් දුෂ්කරතා|கற்றல் இடர்பாடுகள்","Career guidance|වෘත්තීය මාර්ගෝපදේශනය|தொழில் வழிகாட்டல்"]),
(T("Workplace Wellbeing|සේවා ස්ථාන යහපැවැත්ම|பணியிட நல்வாழ்வு"),["Stress management|ආතති කළමනාකරණය|மன அழுத்த முகாமை","Burnout prevention|දැඩි වෙහෙස වැළැක්වීම|அதிசோர்வு தடுப்பு","Emotional intelligence|චිත්තවේගීය බුද්ධිය|உணர்வுசார் நுண்ணறிவு"]),
]

SLIDES = [
(T("Active Listening Sessions|ක්‍රියාකාරී සවන්දීමේ සැසි|செயலூக்கமான செவிமடுப்பு அமர்வுகள்"),
 T("One-on-one emotional support where you are heard first, before any problem-solving.|ගැටලු විසඳීමට පෙර ඔබට පළමුව සවන්දෙන තනි පුද්ගල චිත්තවේගීය සහාය.|தீர்வுக்குச் செல்லும் முன் முதலில் உங்களைக் கேட்கும் தனிநபர் உணர்வுசார் ஆதரவு."),"topics.html#listening"),
(T("School for Special Needs|විශේෂ අවශ්‍යතා සහිත දරුවන් සඳහා පාසල|விசேட தேவையுடைய பிள்ளைகளுக்கான பாடசாலை"),
 T("Morning and afternoon development programmes for children aged 5 to 12.|වයස 5 සිට 12 දක්වා දරුවන් සඳහා උදෑසන සහ දහවල් සංවර්ධන වැඩසටහන්.|5 முதல் 12 வயதுப் பிள்ளைகளுக்கான காலை, பிற்பகல் மேம்பாட்டுத் திட்டங்கள்."),"topics.html#special"),
(T("Online Psychology Classes and Courses|මාර්ගගත මනෝවිද්‍යා පන්ති සහ පාඨමාලා|இணையவழி உளவியல் வகுப்புகளும் பாடநெறிகளும்"),
 T("Learn psychology and counselling online, with a clear syllabus for every course.|සෑම පාඨමාලාවකටම පැහැදිලි විෂය නිර්දේශයක් සහිතව මනෝවිද්‍යාව සහ උපදේශනය මාර්ගගතව ඉගෙනගන්න.|ஒவ்வொரு பாடநெறிக்கும் தெளிவான பாடத்திட்டத்துடன் உளவியல், ஆலோசனையை இணையவழியில் கற்றுக்கொள்ளுங்கள்."),"courses.html"),
]
HOMEDESC = T("Active Listening Sessions, School for Special Needs (age 5 to 12), online psychology classes and courses, and counselling in English, Sinhala and Tamil.|ක්‍රියාකාරී සවන්දීමේ සැසි, විශේෂ අවශ්‍යතා පාසල (වයස 5-12), මාර්ගගත මනෝවිද්‍යා පන්ති සහ පාඨමාලා, ඉංග්‍රීසි, සිංහල, දෙමළ උපදේශනය.|செயலூக்கமான செவிமடுப்பு அமர்வுகள், விசேட தேவைகள் பாடசாலை (வயது 5-12), இணையவழி உளவியல் வகுப்புகள், பாடநெறிகள், ஆங்கிலம், சிங்களம், தமிழில் ஆலோசனை.")
SUB = T("Confidential counselling in English, Sinhala and Tamil. In person in Sri Lanka or online.|ඉංග්‍රීසි, සිංහල සහ දෙමළ භාෂාවලින් රහසිගත උපදේශනය. ශ්‍රී ලංකාවේදී මුහුණට මුහුණ හෝ මාර්ගගතව.|ஆங்கிலம், சிங்களம், தமிழில் இரகசியமான ஆலோசனை. இலங்கையில் நேரடியாக அல்லது இணையவழியில்.")
FAQ = [(T("Is counselling confidential?|උපදේශනය රහසිගතද?|ஆலோசனை இரகசியமானதா?"),T("Yes, within professional and legal limits, such as a serious risk to someone's safety. Your counsellor explains these in the first session.|ඔව්, යමෙකුගේ ආරක්ෂාවට බරපතල අවදානමක් වැනි වෘත්තීය සහ නීතිමය සීමාවන්ට යටත්ව. පළමු හමුවේදී මේවා පැහැදිලි කෙරේ.|ஆம், ஒருவரின் பாதுகாப்புக்கு கடுமையான ஆபத்து போன்ற தொழில்முறை, சட்ட வரம்புகளுக்கு உட்பட்டு. முதல் அமர்வில் இவை விளக்கப்படும்.")),
(T("Can I get counselling online?|මාර්ගගතව උපදේශනය ලබාගත හැකිද?|இணையவழியில் ஆலோசனை பெற முடியுமா?"),T("Yes. Choose Online counselling on the appointment form.|ඔව්. හමුවීම් පෝරමයේ මාර්ගගත උපදේශනය තෝරන්න.|ஆம். சந்திப்புப் படிவத்தில் இணையவழி ஆலோசனையைத் தேர்ந்தெடுங்கள்.")),
(T("How do I book?|වේලාවක් වෙන්කරන්නේ කෙසේද?|எப்படிப் பதிவு செய்வது?"),T(f"Fill in the appointment form or WhatsApp {PHONE}.|හමුවීම් පෝරමය පුරවන්න හෝ {PHONE} අංකයට WhatsApp කරන්න.|சந்திப்புப் படிவத்தை நிரப்புங்கள் அல்லது {PHONE} க்கு WhatsApp செய்யுங்கள்."))]

def svg(d): return f'<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I_WA=svg('<path d="M3 21l1.6-4.6A9 9 0 1 1 8 19.6z"/><path d="M9 8.5c-.5 3 3 6.8 6.3 6.7l.7-1.6-2.1-1-.9 1c-1.2-.5-2.2-1.5-2.7-2.6l.9-.9-.9-2.1z"/>')
I_MAIL=svg('<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/>')
I_SEARCH=svg('<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>')
I_SOC={"Facebook":svg('<path d="M15 4h-2a3 3 0 0 0-3 3v14M7 11h7"/>'),"Instagram":svg('<rect x="3" y="3" width="18" height="18" rx="5.5"/><circle cx="12" cy="12" r="4"/><path d="M17.3 6.7h.01"/>'),"YouTube":svg('<rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10 9l5 3-5 3z"/>'),"TikTok":svg('<path d="M14 3v12a4 4 0 1 1-4-4M14 3c.5 3 2.5 4.5 5 5"/>'),"LinkedIn":svg('<path d="M6 10v9M6 5.5v.01M11 19v-9M11 14c0-5 7-5.5 7 0v5"/>')}
BD = [("👂",T("Someone to listen, with no advice unless you ask|ඔබ ඉල්ලුවහොත් මිස උපදෙස් නොදී සවන්දෙන කෙනෙක්|நீங்கள் கேட்டாலன்றி அறிவுரை இன்றி கேட்பவர்")),
("🛋️",T("A private face-to-face session|පෞද්ගලික මුහුණට මුහුණ හමුවක්|தனிப்பட்ட நேரடி அமர்வு")),
("💻",T("Video or voice counselling from home|නිවසේ සිට වීඩියෝ හෝ හඬ උපදේශනය|வீட்டிலிருந்தே காணொளி அல்லது குரல் ஆலோசனை")),
("📊",T("Structured psychological assessments|ක්‍රමවත් මනෝවිද්‍යාත්මක ඇගයීම්|முறைசார் உளவியல் மதிப்பீடுகள்")),
("🎓",T("Workshops and courses for individuals and groups|පුද්ගලයන්ට සහ කණ්ඩායම්වලට වැඩමුළු සහ පාඨමාලා|தனிநபர், குழுக்களுக்கான பட்டறைகள், பாடநெறிகள்"))]
LISTEN = [T(x) for x in [
"Active Listening Sessions|ක්‍රියාකාරී සවන්දීමේ සැසි|செயலூக்கமான செவிமடுப்பு அமர்வுகள்",
"Our active listening service offers structured, one-on-one emotional support for individuals who need a dedicated space to talk through daily stressors, personal challenges, or overwhelming thoughts.|දෛනික ආතතීන්, පෞද්ගලික අභියෝග හෝ දරාගැනීමට අපහසු සිතුවිලි ගැන කතා කිරීමට වෙන්වූ තැනක් අවශ්‍ය අයට, අපගේ ක්‍රියාකාරී සවන්දීමේ සේවාව ක්‍රමවත්, තනි පුද්ගල චිත්තවේගීය සහාය ලබාදෙයි.|அன்றாட அழுத்தங்கள், தனிப்பட்ட சவால்கள் அல்லது சமாளிக்கக் கடினமான எண்ணங்கள் பற்றிப் பேச ஓர் இடம் தேவைப்படுவோருக்கு, எமது செவிமடுப்புச் சேவை முறையான, தனிநபர் உணர்வுசார் ஆதரவை வழங்குகிறது.",
"Rather than jumping straight into problem-solving, these sessions focus on deep, attentive listening, clarifying your core concerns, and helping you feel grounded and understood.|කෙළින්ම ගැටලු විසඳීමට යනවා වෙනුවට, මෙම සැසි ගැඹුරින් හා අවධානයෙන් සවන්දීම, ඔබේ ප්‍රධාන කනස්සල්ල පැහැදිලි කරගැනීම සහ ඔබට සන්සුන් බවක් හා තේරුම්ගත් බවක් දැනීමට උපකාර කිරීම කෙරෙහි අවධානය යොමු කරයි.|உடனடியாகத் தீர்வுக்குச் செல்வதை விட, இந்த அமர்வுகள் ஆழ்ந்த கவனத்துடன் கேட்பது, உங்கள் முக்கிய கவலைகளைத் தெளிவுபடுத்துவது, நீங்கள் அமைதியாகவும் புரிந்துகொள்ளப்பட்டதாகவும் உணர உதவுவது ஆகியவற்றில் கவனம் செலுத்துகின்றன.",
"Ideal for|වඩාත් සුදුසු වන්නේ|இவற்றுக்கு ஏற்றது",
"Processing work, family, or relationship stress|රැකියාව, පවුල හෝ සබඳතා ආශ්‍රිත ආතතිය තේරුම්ගැනීම|வேலை, குடும்பம் அல்லது உறவு சார்ந்த அழுத்தத்தைக் கையாளுதல்",
"Talking through major decisions or life changes|ප්‍රධාන තීරණ හෝ ජීවිතයේ වෙනස්කම් ගැන කතාකිරීම|முக்கிய முடிவுகள் அல்லது வாழ்க்கை மாற்றங்கள் பற்றிப் பேசுதல்",
"Finding emotional relief when you feel isolated or unheard|තනිවී හෝ කිසිවකු සවන් නොදෙන බව දැනෙන විට මානසික සහනයක් ලබාගැනීම|தனிமையாகவோ யாரும் கேட்பதில்லை என்றோ உணரும்போது மன ஆறுதல் பெறுதல்"]]
SPECIAL = T("School for Special Needs|විශේෂ අවශ්‍යතා සහිත දරුවන් සඳහා පාසල|விசேட தேவையுடைய பிள்ளைகளுக்கான பாடசாலை")
AGES = T("Age 5 to 12|වයස අවුරුදු 5 සිට 12 දක්වා|வயது 5 முதல் 12 வரை")
PROGRAMMES = [
("☀️", T("Morning Development Programme|උදෑසන සංවර්ධන වැඩසටහන|காலை மேம்பாட்டுத் திட்டம்"), T("Learning, Therapy & Holistic Development|ඉගෙනීම, චිකිත්සාව සහ සමස්ත සංවර්ධනය|கற்றல், சிகிச்சை மற்றும் முழுமையான வளர்ச்சி"), [
"Academic Learning and Educational Readiness|අධ්‍යයන ඉගෙනීම සහ අධ්‍යාපනික සූදානම|கல்விக் கற்றலும் கல்விக்கான ஆயத்தமும்",
"Cognitive Skills and Executive Function Development|සංජානන කුසලතා සහ විධායක ක්‍රියාකාරිත්ව සංවර්ධනය|அறிவாற்றல் திறன்களும் நிர்வாகச் செயற்பாட்டு வளர்ச்சியும்",
"Emotional Awareness and Self-Regulation|චිත්තවේග දැනුවත්භාවය සහ ස්වයං පාලනය|உணர்வு விழிப்புணர்வும் சுய ஒழுங்குபடுத்தலும்",
"Language, Communication and Social Interaction|භාෂාව, සන්නිවේදනය සහ සමාජ අන්තර්ක්‍රියා|மொழி, தொடர்பாடல் மற்றும் சமூக ஊடாட்டம்",
"Fine and Gross Motor Development|සියුම් සහ දළ චාලක සංවර්ධනය|நுண் மற்றும் பெரும் இயக்கத்திறன் வளர்ச்சி",
"Sensory Awareness and Integration|සංවේදන දැනුවත්භාවය සහ ඒකාබද්ධතාව|புலன் விழிப்புணர்வும் ஒருங்கிணைப்பும்",
"Anxiety Management and Fear Reduction|කාංසාව කළමනාකරණය සහ බිය අඩුකිරීම|பதகளிப்பு முகாமையும் பயத்தைக் குறைத்தலும்",
"Play-Based Learning and Imitation Skills|ක්‍රීඩා පාදක ඉගෙනීම සහ අනුකරණ කුසලතා|விளையாட்டு வழிக் கற்றலும் பின்பற்றும் திறன்களும்",
"Independent Living and Everyday Life Skills|ස්වාධීන ජීවනය සහ එදිනෙදා ජීවන කුසලතා|சுயாதீன வாழ்வும் அன்றாட வாழ்க்கைத் திறன்களும்",
"Creativity, Imagination and Pretend Play|නිර්මාණශීලීත්වය, පරිකල්පනය සහ මවාපාන ක්‍රීඩා|படைப்பாற்றல், கற்பனை மற்றும் பாவனை விளையாட்டு",
"Positive Behaviour Development and Support|ධනාත්මක චර්යා සංවර්ධනය සහ සහාය|நேர்மறை நடத்தை வளர்ச்சியும் ஆதரவும்",
"Healthy Eating and Feeding Skills|සෞඛ්‍ය සම්පන්න ආහාර පුරුදු සහ ආහාර ගැනීමේ කුසලතා|ஆரோக்கியமான உணவும் உண்ணும் திறன்களும்",
"Personal Hygiene and Toileting Independence|පෞද්ගලික සනීපාරක්ෂාව සහ ස්වාධීනව වැසිකිළි භාවිතය|தனிநபர் சுகாதாரமும் சுயாதீன கழிப்பறைப் பயன்பாடும்",
"Identifying and Overcoming Learning Difficulties|ඉගෙනුම් දුෂ්කරතා හඳුනාගැනීම සහ ජයගැනීම|கற்றல் இடர்பாடுகளைக் கண்டறிந்து வெல்லுதல்",
"Personalised Learning Plans Based on Family Priorities|පවුලේ ප්‍රමුඛතා අනුව පුද්ගලීකරණය කළ ඉගෙනුම් සැලසුම්|குடும்ப முன்னுரிமைகளுக்கேற்ற தனிப்பட்ட கற்றல் திட்டங்கள்",
"Physical Fitness and Recreational Development – Swimming, Cycling and Badminton|ශාරීරික යෝග්‍යතාව සහ විනෝදාත්මක සංවර්ධනය – පිහිනීම, බයිසිකල් පැදීම සහ බැඩ්මින්ටන්|உடற்தகுதியும் பொழுதுபோக்கு வளர்ச்சியும் – நீச்சல், துவிச்சக்கர வண்டி ஓட்டம், பூப்பந்து"]),
("🌤️", T("Afternoon Development Programme|දහවල් සංවර්ධන වැඩසටහන|பிற்பகல் மேம்பாட்டுத் திட்டம்"), T("Therapeutic Support, Social Growth & Life Skills|චිකිත්සක සහාය, සමාජ වර්ධනය සහ ජීවන කුසලතා|சிகிச்சை ஆதரவு, சமூக வளர்ச்சி மற்றும் வாழ்க்கைத் திறன்கள்"), [
"Educational Support and Academic Progress|අධ්‍යාපනික සහාය සහ අධ්‍යයන ප්‍රගතිය|கல்வி ஆதரவும் கல்வி முன்னேற்றமும்",
"Emotional Development and Self-Control|චිත්තවේග සංවර්ධනය සහ ආත්ම පාලනය|உணர்வு வளர்ச்சியும் சுயகட்டுப்பாடும்",
"Speech, Language and Communication Enhancement|කථනය, භාෂාව සහ සන්නිවේදනය දියුණු කිරීම|பேச்சு, மொழி மற்றும் தொடர்பாடல் மேம்பாடு",
"Social Interaction and Relationship Building|සමාජ අන්තර්ක්‍රියා සහ සබඳතා ගොඩනැගීම|சமூக ஊடாட்டமும் உறவுகளைக் கட்டியெழுப்புதலும்",
"Integrated Therapy Services – Physiotherapy, Occupational Therapy and Sensory Integration|ඒකාබද්ධ චිකිත්සක සේවා – භෞත චිකිත්සාව, වෘත්තීය චිකිත්සාව සහ සංවේදන ඒකාබද්ධතාව|ஒருங்கிணைந்த சிகிச்சைச் சேவைகள் – உடற்பயிற்சி சிகிச்சை, தொழில்வழிச் சிகிச்சை, புலன் ஒருங்கிணைப்பு",
"Personal Independence and Self-Care Development|පෞද්ගලික ස්වාධීනත්වය සහ ස්වයං රැකවරණ සංවර්ධනය|தனிநபர் சுயாதீனமும் சுய பராமரிப்பு வளர்ச்சியும்",
"Physical Coordination and Movement Skills|ශාරීරික සම්බන්ධීකරණය සහ චලන කුසලතා|உடல் ஒருங்கிணைப்பும் அசைவுத் திறன்களும்",
"Building Confidence and Managing Fears|ආත්ම විශ්වාසය ගොඩනැගීම සහ බිය කළමනාකරණය|தன்னம்பிக்கையை வளர்த்தலும் பயங்களைக் கையாளுதலும்",
"Positive Behaviour and Behavioural Support Strategies|ධනාත්මක චර්යාව සහ චර්යා සහාය ක්‍රමෝපායන්|நேர்மறை நடத்தையும் நடத்தை ஆதரவு உத்திகளும்",
"Attention, Concentration and Task Engagement|අවධානය, සාන්ද්‍රණය සහ කාර්යයන්හි නිරතවීම|கவனம், ஒருமுகப்படுத்தல் மற்றும் பணியில் ஈடுபாடு",
"Recreational Learning and Enrichment – Badminton, Cycling, Interactive Games and Structured Play|විනෝදාත්මක ඉගෙනීම – බැඩ්මින්ටන්, බයිසිකල් පැදීම, අන්තර්ක්‍රියාකාරී ක්‍රීඩා සහ ව්‍යුහගත ක්‍රීඩා|பொழுதுபோக்குக் கற்றல் – பூப்பந்து, துவிச்சக்கர வண்டி ஓட்டம், ஊடாடும் விளையாட்டுகள், கட்டமைக்கப்பட்ட விளையாட்டு",
"Individualised Development Goals and Personalised Support|පුද්ගලීකරණය කළ සංවර්ධන ඉලක්ක සහ සහාය|தனிப்பட்ட வளர்ச்சி இலக்குகளும் தனிப்பயன் ஆதரவும்"]),
]
WAMSG = T("Hello, I'd like to know more about your counselling services.|ආයුබෝවන්, ඔබගේ උපදේශන සේවා ගැන වැඩි විස්තර දැනගැනීමට කැමතියි.|வணக்கம், உங்கள் ஆலோசனைச் சேவைகள் பற்றி மேலும் அறிய விரும்புகிறேன்.")
def WAU(l): return f"https://wa.me/{WA}?text={quote(WAMSG[l])}"
FAQ = [
(T("What is an Active Listening Session?|ක්‍රියාකාරී සවන්දීමේ සැසියක් යනු කුමක්ද?|செயலூக்கமான செவிமடுப்பு அமர்வு என்றால் என்ன?"),
 T("A structured one-on-one session where the counsellor listens closely and clarifies your main concerns before any problem-solving, so you feel grounded and understood. It helps with work, family or relationship stress, big decisions and feeling unheard.|ගැටලු විසඳීමට පෙර උපදේශකවරයා ඔබට අවධානයෙන් සවන්දී ඔබේ ප්‍රධාන කනස්සල්ල පැහැදිලි කරගන්නා, ක්‍රමවත් තනි පුද්ගල සැසියකි. රැකියා, පවුල් හෝ සබඳතා ආතතිය, ප්‍රධාන තීරණ සහ කිසිවකු සවන් නොදෙන බව දැනෙන විට එය උපකාරී වේ.|தீர்வுக்குச் செல்லும் முன், ஆலோசகர் உங்களை ஆழ்ந்து கேட்டு உங்கள் முக்கிய கவலைகளைத் தெளிவுபடுத்தும் முறையான தனிநபர் அமர்வு. வேலை, குடும்பம், உறவு அழுத்தம், முக்கிய முடிவுகள், யாரும் கேட்பதில்லை என்ற உணர்வு ஆகியவற்றில் இது உதவும்.")),
(T("Who can book an Active Listening Session?|ක්‍රියාකාරී සවන්දීමේ සැසියක් වෙන්කරගත හැක්කේ කාටද?|செயலூக்கமான செவிமடுப்பு அமர்வை யார் பதிவு செய்யலாம்?"),
 T("Anyone who wants a dedicated space to talk. No diagnosis is needed. Choose Listener on the appointment form. This is not an emergency service; if you feel unsafe, use the numbers on the Contact page.|කතා කිරීමට වෙන්වූ තැනක් අවශ්‍ය ඕනෑම කෙනෙකුට; රෝග විනිශ්චයක් අවශ්‍ය නැත. හමුවීම් පෝරමයේ සවන්දෙන්නෙක් තෝරන්න. මෙය හදිසි සේවාවක් නොවේ; ඔබ අනාරක්ෂිත යැයි හැඟේ නම් සම්බන්ධ වන්න පිටුවේ අංක භාවිතා කරන්න.|பேச ஓர் இடம் தேவைப்படும் எவரும்; நோயறிதல் தேவையில்லை. சந்திப்புப் படிவத்தில் செவிமடுப்பவர் என்பதைத் தேர்ந்தெடுங்கள். இது அவசர சேவை அல்ல; பாதுகாப்பற்றதாக உணர்ந்தால் தொடர்பு பக்கத்தில் உள்ள எண்களை அழையுங்கள்.")),
(T("What is the School for Special Needs?|විශේෂ අවශ්‍යතා සහිත දරුවන් සඳහා පාසල යනු කුමක්ද?|விசேட தேவையுடைய பிள்ளைகளுக்கான பாடசாலை என்றால் என்ன?"),
 T("A development programme for children with special needs aged 5 to 12. The morning programme covers learning, therapy and holistic development; the afternoon programme covers therapeutic support, social growth and life skills, with personalised goals based on family priorities.|වයස 5 සිට 12 දක්වා විශේෂ අවශ්‍යතා සහිත දරුවන් සඳහා සංවර්ධන වැඩසටහනකි. උදෑසන වැඩසටහන ඉගෙනීම, චිකිත්සාව සහ සමස්ත සංවර්ධනය ආවරණය කරයි; දහවල් වැඩසටහන චිකිත්සක සහාය, සමාජ වර්ධනය සහ ජීවන කුසලතා ආවරණය කරයි. පවුලේ ප්‍රමුඛතා අනුව පුද්ගලීකරණය කළ ඉලක්ක සහිතයි.|5 முதல் 12 வயது வரையிலான விசேட தேவையுடைய பிள்ளைகளுக்கான மேம்பாட்டுத் திட்டம். காலைத் திட்டம் கற்றல், சிகிச்சை, முழுமையான வளர்ச்சியையும்; பிற்பகல் திட்டம் சிகிச்சை ஆதரவு, சமூக வளர்ச்சி, வாழ்க்கைத் திறன்களையும் உள்ளடக்கும்; குடும்ப முன்னுரிமைகளுக்கேற்ற தனிப்பட்ட இலக்குகளுடன்.")),
(T("What does the School for Special Needs teach and support?|විශේෂ අවශ්‍යතා පාසලේ ඉගැන්වෙන සහ සහාය දෙන දේ මොනවාද?|விசேட தேவைகள் பாடசாலையில் எவை கற்பிக்கப்பட்டு ஆதரிக்கப்படுகின்றன?"),
 T("Learning readiness, language and communication, emotional regulation, motor and sensory skills, daily living and self-care, positive behaviour support, physiotherapy, occupational therapy and sensory integration, plus swimming, cycling and badminton. See the Topics page for the full list.|ඉගෙනුම් සූදානම, භාෂාව සහ සන්නිවේදනය, චිත්තවේග පාලනය, චාලක සහ සංවේදන කුසලතා, එදිනෙදා ජීවනය සහ ස්වයං රැකවරණය, ධනාත්මක චර්යා සහාය, භෞත චිකිත්සාව, වෘත්තීය චිකිත්සාව, සංවේදන ඒකාබද්ධතාව සහ පිහිනීම, බයිසිකල් පැදීම, බැඩ්මින්ටන්. සම්පූර්ණ ලැයිස්තුව මාතෘකා පිටුවේ බලන්න.|கற்றல் ஆயத்தம், மொழி, தொடர்பாடல், உணர்வு ஒழுங்குபடுத்தல், இயக்கத்திறன், புலன் திறன்கள், அன்றாட வாழ்க்கை, சுய பராமரிப்பு, நேர்மறை நடத்தை ஆதரவு, உடற்பயிற்சி சிகிச்சை, தொழில்வழிச் சிகிச்சை, புலன் ஒருங்கிணைப்பு, மேலும் நீச்சல், துவிச்சக்கர வண்டி, பூப்பந்து. முழுப் பட்டியலைத் தலைப்புகள் பக்கத்தில் பாருங்கள்.")),
(T("How do I enrol my child in the School for Special Needs?|විශේෂ අවශ්‍යතා පාසලට මගේ දරුවා ඇතුළත් කරන්නේ කෙසේද?|விசேட தேவைகள் பாடசாலையில் என் பிள்ளையை எப்படிச் சேர்ப்பது?"),
 T(f"Send a request through the appointment form or WhatsApp {PHONE} to discuss your child's needs and the programme that suits them.|හමුවීම් පෝරමය හරහා හෝ {PHONE} අංකයට WhatsApp කර, ඔබේ දරුවාගේ අවශ්‍යතා සහ ගැලපෙන වැඩසටහන ගැන කතා කරන්න.|சந்திப்புப் படிவம் மூலமோ {PHONE} க்கு WhatsApp செய்தோ, உங்கள் பிள்ளையின் தேவைகளையும் பொருத்தமான திட்டத்தையும் பற்றிப் பேசுங்கள்.")),
(T("Do you offer online psychology classes and courses?|ඔබ මාර්ගගත මනෝවිද්‍යා පන්ති සහ පාඨමාලා පවත්වනවාද?|இணையவழி உளவியல் வகுப்புகளும் பாடநெறிகளும் உள்ளனவா?"),
 T(f"Yes. Psychology and counselling classes and courses are offered online. The Courses page lists each category with its syllabus; book through Trainings and courses or WhatsApp {PHONE}.|ඔව්. මනෝවිද්‍යා සහ උපදේශන පන්ති සහ පාඨමාලා මාර්ගගතව පවත්වයි. පාඨමාලා පිටුවේ සෑම වර්ගයක්ම විෂය නිර්දේශය සමඟ ඇත; පුහුණු සහ පාඨමාලා තෝරා හෝ {PHONE} අංකයට WhatsApp කර වෙන්කරගන්න.|ஆம். உளவியல், ஆலோசனை வகுப்புகளும் பாடநெறிகளும் இணையவழியில் வழங்கப்படுகின்றன. பாடநெறிகள் பக்கத்தில் ஒவ்வொரு பிரிவும் பாடத்திட்டத்துடன் உள்ளது; பயிற்சிகள் மற்றும் பாடநெறிகள் தேர்ந்தெடுத்து அல்லது {PHONE} க்கு WhatsApp செய்து பதிவு செய்யுங்கள்.")),
(T("Can I get counselling in Sinhala or Tamil?|සිංහල හෝ දෙමළ භාෂාවෙන් උපදේශනය ලබාගත හැකිද?|சிங்களம் அல்லது தமிழில் ஆலோசனை பெற முடியுமா?"),
 T("Yes. Sessions, classes and programmes are offered in English, Sinhala and Tamil.|ඔව්. සැසි, පන්ති සහ වැඩසටහන් ඉංග්‍රීසි, සිංහල සහ දෙමළ භාෂාවලින් පවතී.|ஆம். அமர்வுகள், வகுப்புகள், திட்டங்கள் ஆங்கிலம், சிங்களம், தமிழில் வழங்கப்படுகின்றன.")),
] + FAQ
PAGES = ["home","services","appointments","topics","courses","articles","contact"]
E = html.escape
def fn(p): return "index.html" if p=="home" else p+".html"
def path(l,p): return ("" if l=="en" else l+"/") + ("" if p=="home" else fn(p))
def u(k,l): return E(U[k][l])
def href(l,p): return fn(p)

CSS = r"""
:root{color-scheme:only light}
:root{--ink:#17263a;--mut:#4b5d73;--acc:#0f6b66;--glass:rgba(255,255,255,.58);--edge:rgba(255,255,255,.85);--bg:#e9f1f2;--sh:0 10px 40px rgba(18,72,86,.14)}
*{box-sizing:border-box}html{scroll-behavior:smooth;overflow-x:clip}
body{margin:0;font:17px/1.7 system-ui,-apple-system,"Segoe UI","Noto Sans","Noto Sans Sinhala","Noto Sans Tamil",sans-serif;color:var(--ink);background:var(--bg);overflow-x:hidden}
.orbs{position:fixed;inset:0;z-index:-1;background:radial-gradient(42rem 32rem at 5% 10%,#c1f2fe55,transparent 70%),radial-gradient(40rem 34rem at 100% 30%,#8fcddd55,transparent 70%),radial-gradient(45rem 30rem at 30% 105%,#d6f6fd66,transparent 70%)}
.g{background:var(--glass);border:1px solid var(--edge);border-radius:26px;box-shadow:var(--sh),inset 0 1px 0 var(--edge),inset 0 -12px 28px -20px #fff6;-webkit-backdrop-filter:blur(18px) saturate(170%);backdrop-filter:blur(18px) saturate(170%)}
a{color:inherit}.w{max-width:1140px;margin:auto;padding:0 16px}
.top{display:flex;gap:8px 18px;flex-wrap:wrap;align-items:center;justify-content:center;padding:10px 16px;font-size:14px}
.top a{text-decoration:none}.wa{background:#0b7a3e;color:#fff;padding:7px 16px;border-radius:99px;font-weight:600}
header{position:sticky;top:8px;z-index:9}
.nav{display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:10px 16px}
.logo{font-weight:700;text-decoration:none;margin-right:auto}
.nav ul{display:flex;gap:2px;list-style:none;margin:0;padding:0;flex-wrap:wrap}
.nav li a{display:block;padding:6px 10px;border-radius:99px;text-decoration:none;font-size:14.5px;transition:.25s}
.nav li a:hover,.nav li a[aria-current]{background:var(--edge)}
.langs{display:flex;gap:6px;font-size:13px}
.menu{display:none}
.s{position:relative;flex:1 1 160px;max-width:230px}
input,select,textarea{font:inherit;color:inherit;width:100%;padding:10px 14px;border-radius:16px;border:1px solid var(--edge);background:var(--glass)}
option{color:#17263a}
:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
#res{position:absolute;right:0;top:110%;width:min(300px,80vw);background:var(--bg);border-radius:16px;box-shadow:var(--sh);padding:6px}
#res[hidden]{display:none}#res a{display:block;padding:8px;border-radius:10px;text-decoration:none;font-size:14px}#res a:hover{background:var(--edge)}
h1,h2,h3{line-height:1.3}h1{font-size:clamp(1.8rem,4.5vw,3rem);margin:.2em 0}h2{margin:2.2em 0 .8em;text-align:center}h3{margin:.3em 0}
.lead{color:var(--mut);max-width:62ch}
.btn{display:inline-block;border:0;cursor:pointer;font:inherit;font-weight:600;text-decoration:none;color:var(--bg);background:var(--acc);padding:11px 24px;border-radius:99px;transition:transform .25s}
.btn:hover{transform:translateY(-2px)}
.car{position:relative;margin-top:28px;overflow:hidden}
.track{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}
.slide{min-width:100%;scroll-snap-align:start;display:grid;grid-template-columns:1.15fr 1fr;align-items:center;gap:20px;padding:42px 46px}
.slide svg{width:100%;max-height:320px}
.dots{display:flex;gap:8px;justify-content:center;padding-bottom:18px}
.dots button{width:28px;height:28px;border:0;background:none;cursor:pointer;display:grid;place-items:center}
.dots button:before{content:"";width:10px;height:10px;border-radius:9px;background:var(--mut);opacity:.35;transition:.3s}
.dots button[aria-current]:before{opacity:1;background:var(--acc);width:24px}
.grid{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(min(245px,100%),1fr))}
.card{padding:24px;text-decoration:none;transition:transform .35s}
a.card:hover{transform:translateY(-6px)}
.ic{font-size:30px}.card p{color:var(--mut);margin:.3em 0}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chips a{padding:9px 17px;border-radius:99px;text-decoration:none;background:var(--glass);border:1px solid var(--edge);transition:.25s}
.chips a:hover{background:var(--acc);color:var(--bg)}
.box{padding:24px;margin:18px 0}
details{padding:16px 22px;margin:14px 0}summary{cursor:pointer;font-weight:600}
form{display:grid;gap:14px;grid-template-columns:1fr 1fr;padding:28px;max-width:780px;margin:26px auto}
form .f{grid-column:1/-1}label{font-size:14px;font-weight:600;display:grid;gap:5px}
.chk{display:flex;gap:10px;align-items:start;font-weight:400}.chk input{width:20px;height:20px;margin-top:4px}
.crisis{margin:28px 0;padding:18px 22px;border-left:4px solid #d9485f}
.crisis a{display:inline-block;font-weight:700;margin:4px 16px 0 0}
.thumb{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:16px;display:grid;place-items:center;background:linear-gradient(135deg,#c1f2fe,#8fcddd);font-size:42px}
.av{width:92px;height:92px;border-radius:50%;display:grid;place-items:center;font-size:36px;font-weight:700;background:linear-gradient(135deg,#c1f2fe,#8fcddd);color:#17263a}
footer{margin-top:60px;padding:28px 16px 40px;text-align:center;font-size:14px;color:var(--mut)}
footer a{margin:0 7px}
@media(max-width:1080px){.menu{display:block;background:var(--edge);border:0;border-radius:99px;padding:8px 13px;color:inherit;font-size:18px}.nav ul{display:none;width:100%;flex-direction:column}.nav ul.open{display:flex}header{top:4px}}
@media(max-width:700px){.slide{grid-template-columns:1fr;padding:28px 22px}.slide svg{max-height:180px}form{grid-template-columns:1fr;padding:20px}.s{max-width:none}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important}}
@media(prefers-reduced-transparency:reduce){.g{background:var(--bg);backdrop-filter:none;-webkit-backdrop-filter:none}}

@font-face{font-family:Head;src:url(head.woff2) format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:Body;src:url(body.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Body;src:url(bold.woff2) format("woff2");font-weight:600 700;font-display:swap}
:root{--sh:0 2px 3px rgba(18,72,86,.05),0 18px 40px -8px rgba(18,72,86,.25);--bar:#124856}
body{font-family:Body,system-ui,"Noto Sans Sinhala","Noto Sans Tamil",sans-serif}
h1,h2,.logo span{font-family:Head,Georgia,"Noto Serif Sinhala","Noto Serif Tamil",serif}
.orbs{background:radial-gradient(48rem 36rem at 0 8%,#a5e6f5aa,transparent 70%),radial-gradient(44rem 36rem at 100% 12%,#c1f2febb,transparent 70%),radial-gradient(48rem 32rem at 65% 105%,#d6f6fdaa,transparent 70%),radial-gradient(34rem 30rem at 0 95%,#b5e4f0aa,transparent 70%)}
.g{border-width:1.5px;box-shadow:var(--sh),inset 0 2px 1px var(--edge),inset 0 -14px 26px -18px rgba(18,72,86,.22)}
.i{width:20px;height:20px;flex:none}
.top{display:block;padding:7px 0;background:var(--bar);color:#fff}
.tw{max-width:1500px;margin:auto;padding:0 16px;display:flex;gap:10px 22px;align-items:center;flex-wrap:wrap}
.tw a{display:flex;align-items:center;gap:9px}
.wa{display:inline-flex;align-items:center;gap:9px;text-decoration:none}
.tw .wa{background:#fff;color:#0b7a3e;font-weight:400;box-shadow:0 0 0 3px #ffffff40;padding:8px 18px}
.soc{display:flex;gap:7px;margin-left:auto}
.soc a{width:38px;height:38px;justify-content:center;border-radius:50%;background:#ffffff1c;transition:.25s}
.soc a:hover{background:#ffffff40;transform:translateY(-2px)}
.langs{gap:6px}
.tw .langs a{padding:6px 12px;border-radius:99px;border:1px solid #ffffff55;text-decoration:none;font-weight:600}
.tw .langs a[aria-current]{background:#fff;color:var(--bar)}
header.w{top:10px;margin-top:16px}.slide .i{width:22px;height:22px}.slide .hero{box-shadow:inset 0 2px 1px var(--edge),inset 0 -18px 34px -20px rgba(18,72,86,.28)}
.nav{position:relative;border-radius:99px;padding:9px 16px 9px 22px;flex-wrap:nowrap}
.logo{display:flex;align-items:center;gap:12px;line-height:1.15;font-size:23px}
.logo .i{width:46px;height:46px;stroke-width:1.5;color:var(--acc)}
.logo small{display:block;font:400 12.5px Body,system-ui;color:var(--mut)}
.nav li a{font-size:16px}
.rb{display:grid;place-items:center;min-width:46px;height:46px;flex:none;border-radius:99px;border:1px solid var(--edge);background:linear-gradient(var(--edge),var(--glass));color:inherit;font:inherit;cursor:pointer;box-shadow:var(--sh);transition:transform .25s}
.rb:hover{transform:translateY(-2px)}.rb.txt{padding:0 20px}
.rb.menu{display:none}
.s{position:absolute;right:8px;top:calc(100% + 8px);width:min(340px,100%);max-width:none}
.s[hidden]{display:none}.s input{background:var(--bg);box-shadow:var(--sh)}
.car{margin-top:64px;overflow:visible}
.track{position:relative;z-index:1;margin:-20px;padding:20px 0}
.slide{display:block;padding:0 20px}
.hero{max-width:825px;padding:48px 56px;border-radius:44px;min-height:100%}
.ht{text-align:left!important;margin:0 0 .35em!important;font-size:clamp(2rem,5.2vw,4rem);line-height:1.18}
.hero .lead{font-size:1.2rem}
.cta{display:flex;gap:14px;flex-wrap:wrap;margin-top:28px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;box-shadow:inset 0 2px 1px #ffffff55,inset 0 -5px 10px -5px #0003,0 10px 20px -8px #0006}
.btn.gold{background:linear-gradient(#ffc979,#ffb455);color:#3d2b08;padding:15px 30px}
.btn.green{background:linear-gradient(#138a4f,#0c7040);color:#fff;padding:15px 30px}
.ctl{position:relative;z-index:1;display:flex;gap:12px;align-items:center;margin-top:28px}
.dots{padding:0;gap:0}
.orb{position:absolute;border-radius:50%;pointer-events:none;border:1.5px solid #ffffffb0;box-shadow:inset -25px -35px 70px rgba(var(--c),.55),inset 18px 22px 50px #fff9,0 30px 50px -20px rgba(var(--c),.6);background:radial-gradient(circle at 70% 75%,rgba(var(--c),.55),rgba(var(--c),.14) 70%);animation:bob 9s ease-in-out infinite}
.orb:after{content:"";position:absolute;left:7%;top:3%;width:55%;height:54%;border-radius:50%;background:radial-gradient(circle at 40% 35%,#ffffffe6,#ffffff30 75%)}
.o1{--c:18,72,86;width:min(470px,36%);aspect-ratio:1;right:-5%;top:-35px}
.o2{--c:100,190,212;width:min(270px,22%);aspect-ratio:1;right:19%;top:450px;z-index:2;animation-delay:-3s}
.o3{--c:150,224,240;width:min(165px,14%);aspect-ratio:1;right:-9%;top:440px;animation-delay:-6s}
@keyframes bob{50%{transform:translateY(-16px)}}
.grid{perspective:1100px}
.card{position:relative;overflow:hidden;border-radius:32px;transform-style:preserve-3d;transition:transform .45s,box-shadow .45s}
.card:after{content:"";position:absolute;width:150px;height:150px;border-radius:50%;right:-55px;top:-55px;pointer-events:none;background:radial-gradient(circle at 30% 70%,#ffffffd0,#a5e6f555 45%,#c1f2fe88);box-shadow:inset -10px -14px 30px #12485630}
a.card:hover{transform:translateY(-10px) rotateX(6deg) rotateY(-5deg);box-shadow:0 35px 55px -18px rgba(18,72,86,.38),inset 0 2px 1px var(--edge)}
.ic{display:grid;place-items:center;width:64px;height:64px;border-radius:22px;background:linear-gradient(145deg,#fff,#c1f2fe);box-shadow:inset 0 -6px 12px -6px #12485645,0 12px 20px -10px #12485670;margin-bottom:14px}
.av{box-shadow:inset -10px -14px 25px #0002,inset 8px 10px 20px #fff9,0 16px 25px -12px #12485680}
details.g{transition:transform .3s,box-shadow .3s}details.g:hover{transform:translateY(-3px)}
details.g summary{list-style:none;display:flex;justify-content:space-between;align-items:center;gap:12px;padding:6px 0}
summary::-webkit-details-marker{display:none}
summary:after{content:"+";font-size:28px;line-height:1;color:var(--acc);transition:transform .3s}
details[open] summary:after{transform:rotate(45deg)}
.box{border-radius:32px}form.g{border-radius:36px}
@media(max-width:1200px){.nav ul{display:none;position:absolute;left:0;right:0;top:calc(100% + 8px);width:auto;padding:10px;border-radius:26px;background:var(--bg);box-shadow:var(--sh)}.nav ul.open{display:flex}.rb.menu{display:grid}.o2{display:none}}
@media(max-width:700px){.tw{justify-content:center;gap:8px}.soc{margin:0}.tw .ml{width:100%;justify-content:center}.nav{padding:8px;gap:6px}.logo{font-size:19px;gap:8px}.logo .i{width:36px;height:36px}.logo small{display:none}.car{margin-top:34px}.hero{padding:28px 22px;border-radius:32px}.cta .btn{width:100%}.ctl{justify-content:center;gap:8px}.o1{width:190px;right:-10px;top:-55px}.o3{display:none}.rb.txt{padding:0 12px}}
@media(prefers-reduced-motion:reduce){.orb{animation:none}a.card:hover,details.g:hover{transform:none}}

.car{margin-top:16px}
.slide{display:grid;grid-template-columns:1fr;align-items:stretch;padding:0 20px}.track{margin:0 -20px;padding:0}
.slide .hero{display:flex;flex-direction:column;justify-content:center;align-items:flex-start;max-width:none;min-height:0;padding:30px 44px;border-radius:34px}
.hero>*{max-width:72%}
.ht{font-size:clamp(1.6rem,2.9vw,2.3rem)}
.hero .lead{font-size:1.05rem;margin:.5em 0}
.cta{margin-top:18px}.btn.gold,.btn.green{padding:11px 24px}
.ctl{margin-top:14px;justify-content:center}
.orb{z-index:2}
.o1{width:min(195px,19%);right:4%;top:16px}
.o2{width:min(95px,9%);right:21%;top:125px}
.o3{width:min(62px,6%);right:2%;top:160px}
main>h1{margin-top:.55em!important}
main>h1+*{margin-top:.6em}
@media(max-width:1200px){.o2,.o3{display:none}.o1{opacity:.55}}
@media(max-width:700px){.car{margin-top:12px}.slide .hero{padding:22px 18px;border-radius:26px}.hero>*{max-width:none}.o1{display:none}}

.slide .hero{min-height:290px}
.o1{width:min(230px,21%);top:28px}.o2{width:min(110px,10%);top:165px}.o3{width:min(72px,7%);top:208px}
.sub{margin:0 auto 18px;text-align:center}
form.ap{max-width:none;margin:0;gap:16px;padding:26px 30px}
fieldset{border:0;margin:0;padding:0;min-width:0}legend{font-weight:600;padding:0 0 10px}
.opts{display:grid;gap:12px;grid-template-columns:repeat(5,1fr)}
.opt{position:relative;display:grid;gap:4px;align-content:start;padding:14px;border-radius:22px;cursor:pointer;background:var(--glass);border:2px solid var(--edge);box-shadow:var(--sh);font-weight:400;line-height:1.4;transition:.25s}
.opt:hover{transform:translateY(-3px)}
.opt:has(:checked){border-color:var(--acc);background:linear-gradient(145deg,var(--edge),rgba(165,230,245,.3))}
.opt:has(:focus-visible){outline:2px solid var(--acc);outline-offset:2px}
.opt input{position:absolute;opacity:0;width:1px;height:1px}
.opt b{font-weight:600}.opt small{color:var(--mut);font-size:12.5px}.oi{font-size:28px}
.act{display:flex;gap:12px;flex-wrap:wrap}
.tf{max-width:440px;margin:0 auto 20px;text-align:center}.tf input{border-radius:99px;padding:12px 20px;box-shadow:var(--sh)}
.tg{display:grid;gap:18px;grid-template-columns:1fr 1fr}
.tg .box{margin:0;padding:22px}.tg [hidden]{display:none}
.tg h2{display:flex;align-items:center;gap:12px;text-align:left;margin:0 0 16px;font-size:1.3rem}
.tg .ic{width:48px;height:48px;border-radius:17px;margin:0;font-size:24px;flex:none}
.tg .chips a{font-size:15px;padding:7px 15px;background:var(--edge);box-shadow:0 8px 16px -10px rgba(18,72,86,.55)}
.tg .chips a:hover{background:var(--acc);transform:translateY(-2px)}
@media(max-width:1100px){.opts{grid-template-columns:repeat(3,1fr)}}
@media(max-width:700px){.slide .hero{min-height:270px}.opts{grid-template-columns:1fr 1fr;gap:9px}.opt{padding:11px}.opt small{display:none}form.ap{padding:18px}.act .btn{width:100%}.tg{grid-template-columns:1fr}}

:root{--ink:#123a45;--mut:#42636d;--acc:#124856;--bg:#ebfaff;--bar:#124856}
.logo img{width:54px;height:54px;flex:none;border-radius:50%;box-shadow:0 6px 14px -6px #12485680}
.btn.gold{background:linear-gradient(#d6f7fe,#aee9f8);color:#124856}
@media(max-width:700px){.logo img{width:40px;height:40px}}
form.ap input:not([type=radio]):not([type=checkbox]),form.ap select,form.ap textarea{border:1.5px solid var(--acc);background:rgba(255,255,255,.85);transition:box-shadow .2s}
form.ap input:focus,form.ap select:focus,form.ap textarea:focus{outline:none;box-shadow:0 0 0 3px rgba(18,72,86,.22)}
form.ap .chk input{accent-color:#124856}

main>h1.ct{text-align:left!important;margin-bottom:.45em}
.cl{display:grid;grid-template-columns:330px 1fr;gap:24px;align-items:start}
.me{margin:0;display:grid;gap:14px}.me h3,.me h4{margin:0}.me h3{font-family:Head,Georgia,serif;font-size:1.3rem}
.me h4{margin-top:8px}.me .btn{padding:13px 16px;overflow-wrap:anywhere;min-width:0}
.btn.mail{background:#fff;color:var(--acc);font-weight:400}
.slots{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.slots li{display:grid;line-height:1.45;padding:10px 14px;border-radius:16px;background:#ffffffb0;border:1px solid #12485622}
.slots span{font-size:13px;color:var(--mut)}.slots b{font-weight:600}
.cl h2{text-align:left;margin:0 0 12px;font-size:1.3rem}
.cl .grid{grid-template-columns:1fr 1fr}
.av{width:72px;height:72px;font-size:30px;color:#fff;font-family:Head,Georgia,serif;background:radial-gradient(circle at 30% 25%,#8fb9c4,#124856 60%)}
.card h3{margin-top:14px}.card .role{color:var(--acc);font-weight:600}
.profs{display:grid;gap:18px}.prof.g{padding:28px 30px}.prof.g:after{display:none}
.ph{display:flex;gap:16px;align-items:center;margin-bottom:8px}.ph .av{flex:none;margin:0;width:110px;height:110px;object-fit:cover}.ph h3{margin:0;font-size:1.3rem}.ph .role{margin:2px 0 0;line-height:1.45}
.prof h4{margin:20px 0 6px;color:var(--acc);font-size:1.02rem;line-height:1.4}.prof p{margin:0 0 10px}.prof ul{margin:0;padding-left:20px;color:var(--mut)}.prof li{margin:3px 0}
@media(max-width:600px){.prof.g{padding:20px 18px}.ph{flex-direction:column;text-align:center}}
.prof.acc .ph{cursor:pointer}.prof .pb{line-height:1.7}
.prof.acc:not(.open) .pb{max-height:10.2em;overflow:hidden;-webkit-mask-image:linear-gradient(#000 65%,transparent);mask-image:linear-gradient(#000 65%,transparent)}
.pm{font:inherit;font-weight:600;cursor:pointer;margin-top:12px;padding:7px 18px;border-radius:99px;border:1.5px solid var(--acc);background:#ffffffb0;color:var(--acc)}
.pm:hover{background:var(--acc);color:#fff}.pm[hidden]{display:none}
@media print{.prof .pb{max-height:none!important;-webkit-mask-image:none!important;mask-image:none!important}.pm{display:none}}
@media(max-width:900px){.cl{grid-template-columns:1fr}}
@media(max-width:600px){.cl .grid{grid-template-columns:1fr}}
.pl{margin:0 auto;max-width:900px;text-align:center}.pl h2{margin:0 0 14px;font-size:1.35rem}.pl p{color:var(--mut);font-size:14px}
.pl iframe{display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:20px;background:#124856}
.card .med{margin-top:10px;padding:8px 12px;border-radius:14px;background:#fff4d6;color:#5c4400;font-size:13px;line-height:1.5}
@media(max-width:1200px){header.w{position:static}
.nav{flex-wrap:wrap;border-radius:28px}
.rb.menu{display:none}
.nav ul,.nav ul.open{display:flex;flex-direction:row;flex-wrap:wrap;justify-content:center;gap:7px;position:static;order:5;width:100%;padding:4px 0 2px;background:none;box-shadow:none;border-radius:0}
.nav li a{display:flex;align-items:center;min-height:40px;padding:6px 13px;font-size:15px;line-height:1.3;background:#fff;border:1px solid #12485633}
.nav li a[aria-current]{background:var(--acc);color:#fff;border-color:var(--acc)}
.s{top:64px}}
.vids h3{font-size:.88rem;line-height:1.5;font-weight:600;margin-top:10px}.vids .card{padding:16px}.vids .card p:not(.med){font-size:13px}
.arts{max-width:900px;margin:auto}.art.g{margin:10px 0;padding:8px 18px;border-radius:20px}
.art summary{justify-content:flex-start!important}.art summary:after{margin-left:auto}
.art .t{font-size:.92rem;line-height:1.45;min-width:0;overflow-wrap:anywhere}
.src{flex:none;font-size:11.5px;color:#fff;padding:3px 9px;border-radius:99px;background:var(--acc)}
.src.youtube{background:#c4302b}.src.linkedin{background:#0a66c2}.src.facebook{background:#1463d6}
.ab{display:flex;gap:16px;align-items:center;padding:10px 0 8px}
.ab img{width:190px;height:107px;object-fit:cover;border-radius:14px;flex:none}
.ab .dt{margin:0 0 8px;font-size:13px;color:var(--mut)}.ab .btn{padding:8px 18px;font-size:14px}
.ab .med{margin:0 0 10px;padding:8px 12px;border-radius:14px;background:#fff4d6;color:#5c4400;font-size:13px;line-height:1.5}
@media(max-width:600px){.art.g{padding:8px 12px}.art summary{flex-wrap:wrap;gap:6px 10px!important}.art .t{order:3;flex-basis:100%}.ab{flex-direction:column;align-items:flex-start}.ab img{width:100%;height:140px}}
.sp{margin-top:34px;scroll-margin-top:100px}.sp h2{margin:0 0 6px;font-size:1.6rem}
.age{width:fit-content;margin:0 auto 16px;padding:5px 18px;border-radius:99px;background:var(--acc);color:#fff;font-size:14px;font-weight:600}
.prog.g{border-radius:26px;margin:12px 0}.prog summary{justify-content:flex-start!important}.prog summary:after{margin-left:auto}
.prog summary .ic{width:48px;height:48px;border-radius:17px;margin:0;font-size:24px;flex:none}
.prog summary b,.prog summary small{display:block;line-height:1.4}.prog summary small{font-weight:400;font-size:13.5px;color:var(--mut)}
.prog ol{list-style:none;counter-reset:p;margin:14px 0 6px;padding:0;display:grid;gap:9px;grid-template-columns:1fr 1fr}
.prog li{counter-increment:p;display:flex;gap:10px;align-items:center;padding:9px 12px;border-radius:16px;background:#ffffffb0;border:1px solid #12485622;font-size:14.5px;line-height:1.45}
.prog li:before{content:counter(p);flex:none;width:28px;height:28px;display:grid;place-items:center;border-radius:50%;background:#c1f2fe;color:#124856;font-weight:600;font-size:13px}
.spb{text-align:center;margin-top:16px}
@media(max-width:800px){.prog ol{grid-template-columns:1fr}.prog.g{padding:14px}}
.ls{margin:14px 0 0;padding:24px 28px}.ls p{margin:0 0 12px}.ls h3{margin:6px 0 12px;font-size:1.1rem}
.ls ul{list-style:none;margin:0;padding:0;display:grid;gap:10px;grid-template-columns:repeat(3,1fr)}
.ls li{padding:12px 14px;border-radius:16px;background:#ffffffb0;border:1px solid #12485622;font-size:14.5px;line-height:1.5}
.ls li:before{content:"✓";display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:#c1f2fe;color:#124856;font-weight:600;margin-bottom:8px}
@media(max-width:800px){.ls{padding:18px}.ls ul{grid-template-columns:1fr}}
.nav li a:hover{background:rgba(18,72,86,.12)}
.nav li a[aria-current]{background:var(--acc);color:#fff;font-weight:600;box-shadow:0 6px 14px -6px rgba(18,72,86,.75),inset 0 1px 0 #ffffff40}
.tabs{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:0 auto 16px;max-width:900px}
.tabs button{font:inherit;font-weight:600;cursor:pointer;padding:8px 16px;border-radius:99px;border:1.5px solid var(--acc);background:#ffffffb0;color:var(--acc);display:flex;gap:7px;align-items:center}
.tabs button i{font-style:normal;font-size:12px;background:#c1f2fe;border-radius:99px;padding:0 8px}
.tabs button[aria-pressed=true]{background:var(--acc);color:#fff}.tabs button[aria-pressed=true] i{background:#ffffff30}
.ex{margin:0 0 12px;font-size:14.5px;line-height:1.6}
"""

JS = r"""
const $=s=>document.querySelector(s),C=window.CFG||JSON.parse($('#cfg').textContent);
const sb=$('.sb');sb.onclick=()=>{const s=$('.s');s.hidden=!s.hidden;sb.setAttribute('aria-expanded',!s.hidden);if(!s.hidden)$('#q').focus()};
$('.menu').onclick=e=>{const o=$('.nav ul').classList.toggle('open');e.currentTarget.setAttribute('aria-expanded',o)};
const q=$('#q'),r=$('#res');
q.oninput=()=>{const v=q.value.trim().toLowerCase();r.replaceChildren();r.hidden=!v;if(!v)return;
 const hit=C.idx.filter(x=>x[0].toLowerCase().includes(v)).slice(0,8);
 for(const [t,h] of hit){const a=document.createElement('a');a.textContent=t;a.href=h;r.append(a)}
 if(!hit.length)r.textContent=C.none};
document.addEventListener('click',e=>{if(!e.target.closest('.s'))r.hidden=true});
const tr=$('.track');
if(tr){const d=[...document.querySelectorAll('.dots button')],pb=$('#pause'),lab=pb.textContent;let i=0,p=matchMedia('(prefers-reduced-motion:reduce)').matches;
 const go=n=>tr.scrollTo({left:((n+d.length)%d.length)*tr.clientWidth}),set=v=>{p=v;pb.textContent=p?pb.dataset.play:lab};
 set(p);pb.onclick=()=>set(!p);
 d.forEach((b,n)=>b.onclick=()=>{set(true);go(n)});
 document.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>{set(true);go(i+ +b.dataset.go)});
 tr.onscroll=()=>{i=Math.round(tr.scrollLeft/tr.clientWidth);d.forEach((b,n)=>b.toggleAttribute('aria-current',n==i))};
 setInterval(()=>p||document.hidden||go(i+1),6000)}
const pr=[...document.querySelectorAll('.prof')];
const openP=(c,o)=>{c.classList.toggle('open',o);const b=c.querySelector('.pm');b.setAttribute('aria-expanded',o);b.textContent=o?'Show less':'Show more…';b.setAttribute('aria-label',b.textContent.replace('…','')+' about '+c.querySelector('h3').textContent)};
pr.forEach(c=>{const b=c.querySelector('.pm'),flip=()=>{const o=!c.classList.contains('open');pr.forEach(x=>openP(x,x===c&&o));if(c.getBoundingClientRect().top<0)c.scrollIntoView()};
 c.classList.add('acc');b.hidden=false;b.onclick=flip;c.querySelector('.ph').onclick=flip});
const tb=document.querySelectorAll('.tabs button');
tb.forEach(b=>b.onclick=()=>{tb.forEach(x=>x.setAttribute('aria-pressed',x==b));const c=b.dataset.c;let n=0;
 document.querySelectorAll('.art').forEach(a=>{const ok=c=='all'||a.dataset.c==c;a.hidden=!ok;n+=ok});$('#ae').hidden=!!n});
const tf=$('#tf');
if(tf)tf.oninput=()=>{const v=tf.value.trim().toLowerCase();let t=0;
 document.querySelectorAll('.tg section').forEach(s=>{let n=0;s.querySelectorAll('.chips a').forEach(a=>{const ok=a.dataset.k.includes(v);a.hidden=!ok;n+=ok});s.hidden=!n;t+=n});$('#tn').hidden=!!t};
const f=$('#book');
if(f){const t=new URLSearchParams(location.search).get('topic');if(t)f.message.value=t.slice(0,100);
 f.date.min=new Date().toLocaleDateString('en-CA');
 f.onsubmit=e=>{e.preventDefault();
  const b=['Appointment request'];
  for(const k of ['name','phone','email','service','date','time','language','message'])if(f[k].value)b.push(k[0].toUpperCase()+k.slice(1)+': '+f[k].value);
  const m=encodeURIComponent(b.join('\n'));
  if(e.submitter.value=='mail')location.href='mailto:'+C.mail+'?subject=Appointment%20request&body='+m;
  else location.href='https://wa.me/'+C.wa+'?text='+m}}
"""

def art(i):
    c=[("#5eb8ad","#8fcddd"),("#a78bfa","#fcb9ae"),("#f29f91","#c1f2fe")][i]
    return f'''<svg viewBox="0 0 400 300" aria-hidden="true"><defs><radialGradient id="a{i}" cx=".3" cy=".25"><stop stop-color="#fff"/><stop offset=".35" stop-color="{c[0]}" stop-opacity=".75"/><stop offset="1" stop-color="{c[0]}" stop-opacity=".25"/></radialGradient><radialGradient id="b{i}" cx=".3" cy=".25"><stop stop-color="#fff"/><stop offset=".35" stop-color="{c[1]}" stop-opacity=".8"/><stop offset="1" stop-color="{c[1]}" stop-opacity=".25"/></radialGradient></defs><ellipse cx="200" cy="272" rx="140" ry="16" fill="#1c3b4a" opacity=".08"/><circle cx="160" cy="145" r="112" fill="url(#a{i})"/><circle cx="262" cy="165" r="88" fill="url(#b{i})"/><path d="M95 165q35-55 70 0t70 0 70 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".9"/></svg>'''

def crisis(l):
    return f'''<aside class="g crisis">{u("crisis",l)}<br><a href="tel:1333">1333 · {u("cs",l)}</a><a href="tel:1926">1926 · {u("mh",l)}</a><a href="tel:1990">1990 · {u("amb",l)}</a></aside>'''

def profile(n,root,name,role,intro,sections):
    def block(v):
        if isinstance(v,list): return "<ul>"+"".join(f"<li>{E(x)}</li>" for x in v)+"</ul>"
        return "".join(f"<p>{E(x)}</p>" for x in v.split("\n"))
    lead=f"<p>{E(intro)}</p>" if intro else ""
    return (f'<article class="g card prof" lang="en"><div class="ph"><img class="av" src="{root}assets/{name.lower().replace(" ","-")}.webp" width="110" height="110" alt="{E(name)}"><div><h3>{E(name)}</h3><p class="role">{E(role)}</p></div></div><div class="pb" id="p{n}">{lead}'
            +"".join(f"<h4>{E(h)}</h4>{block(v)}" for h,v in sections)
            +f'</div><button class="pm" type="button" aria-expanded="false" aria-controls="p{n}" aria-label="Show more about {E(name)}" hidden>Show more…</button></article>')

def body(l,p):
    book=fn("appointments")
    cards=lambda: '<div class="grid">'+"".join(f'<a class="g card" id="s{n}" href="{SVC_LINK.get(n) or book+"?topic="+quote(t["en"])}"><span class="ic">{i}</span><h3>{E(t[l])}</h3><p>{E(d[l])}</p></a>' for n,(i,t,d) in enumerate(SERVICES))+'</div>'
    faq=f'<h2>{u("faq",l)}</h2>'+"".join(f'<details class="g"><summary>{E(a[l])}</summary><p>{E(b[l])}</p></details>' for a,b in FAQ)
    if p=="home":
        s_="".join(f'<div class="slide"><div class="g hero"><{"h1" if n==0 else "h2"} class="ht">{E(t[l])}</{"h1" if n==0 else "h2"}><p class="lead">{E(sb[l])}</p><div class="cta"><a class="btn gold" href="{lk}">{u("more",l)}</a><a class="btn green" href="{WAU(l)}" target="_blank" rel="noopener">{I_WA}{u("chat",l)}</a></div></div></div>' for n,(t,sb,lk) in enumerate(SLIDES))
        d="".join(f'<button aria-label="{n+1}"{" aria-current" if n==0 else ""}></button>' for n in range(len(SLIDES)))
        return f'''<section class="car"><div class="orb o1"></div><div class="orb o2"></div><div class="orb o3"></div><div class="track">{s_}</div><div class="ctl"><button class="rb" data-go="-1" aria-label="Previous">←</button><div class="dots">{d}</div><button class="rb" data-go="1" aria-label="Next">→</button><button class="rb txt" id="pause" data-play="{u("play",l)}">{u("pause",l)}</button></div></section>{faq}'''
    h=f'<h1 style="text-align:center;margin-top:1em">{u(p,l)}</h1>'
    if p=="services": return h+cards()
    if p=="appointments":
        opt="".join(f'<label class="opt"><input type="radio" name="service" value="{E(x["en"])}"{" checked" if n==0 else ""}><span class="oi">{BD[n][0]}</span><b>{E(x[l])}</b><small>{E(BD[n][1][l])}</small></label>' for n,x in enumerate(BOOK))
        lo="".join(f'<option{" selected" if k==l else ""} value="{LN[k]}">{LN[k]}</option>' for k in L)
        tm="".join(f'<option value="{U[k]["en"]}">{u(k,l)}</option>' for k in ("morning","afternoon","evening"))
        return h+f'''<p class="lead sub">{u("apsub",l)}</p><form id="book" class="g ap">
<fieldset class="f"><legend>{u("type",l)}</legend><div class="opts">{opt}</div></fieldset>
<label>{u("name",l)} *<input name="name" required autocomplete="name" maxlength="100"></label>
<label>{u("phone",l)} *<input name="phone" required type="tel" autocomplete="tel" maxlength="25"></label>
<label>{u("email",l)}<input name="email" type="email" autocomplete="email" maxlength="150"></label>
<label>{u("lang",l)}<select name="language">{lo}</select></label>
<label>{u("date",l)}<input name="date" type="date"></label>
<label>{u("time",l)}<select name="time">{tm}</select></label>
<label class="f">{u("msg",l)}<textarea name="message" rows="3" maxlength="800"></textarea></label>
<label class="f chk"><input type="checkbox" required>{u("consent",l)}</label>
<div class="f act"><button class="btn green" value="wa">{I_WA}{u("sendwa",l)}</button><button class="btn gold" value="mail">{I_MAIL}{u("sendmail",l)}</button></div>
<small class="f">{u("privacy",l)}</small></form>'''
    if p=="topics":
        out=h+f'<p class="lead sub">{u("topicsub",l)}</p><div class="tf"><input id="tf" type="search" placeholder="{u("filter",l)}" aria-label="{u("filter",l)}"><p id="tn" hidden>{u("noresult",l)}</p></div><div class="tg">'
        for ico_,(g,items) in zip(["🧩","🌿","🤝","✨"],TOPICS):
            out+=f'<section class="g box"{' id="therapies"' if ico_=="🌿" else ""} style="scroll-margin-top:100px"><h2><span class="ic">{ico_}</span>{E(g[l])}</h2><div class="chips">'+"".join(f'<a href="{book}?topic={quote(T(x)["en"])}" data-k="{E(x.lower())}">{E(T(x)[l])}</a>' for x in items)+'</div></section>'
        sp="".join(f'<details class="g prog"><summary><span class="ic">{i_}</span><span><b>{E(t[l])}</b><small>{E(st[l])}</small></span></summary><ol>'+"".join(f'<li>{E(T(x)[l])}</li>' for x in xs)+'</ol></details>' for i_,t,st,xs in PROGRAMMES)
        L_=[E(x[l]) for x in LISTEN]
        out+=f'</div><section class="sp" id="listening"><h2>👂 {L_[0]}</h2><div class="g box ls"><p>{L_[1]}</p><p>{L_[2]}</p><h3>{L_[3]}</h3><ul>'+"".join(f"<li>{x}</li>" for x in L_[4:])+f'</ul><p class="spb"><a class="btn" href="{book}?topic={quote(LISTEN[0]["en"])}">{u("book",l)}</a></p></div>'
        out+=f'</section><section class="sp" id="special"><h2>🏫 {E(SPECIAL[l])}</h2><p class="age">{E(AGES[l])}</p>{sp}<p class="spb"><a class="btn" href="{book}?topic={quote(SPECIAL["en"])}">{u("book",l)}</a></p></section>'
        return out+f'<p class="lead sub" style="margin-top:22px">{u("disc",l)}</p>'
    if p=="courses":
        return h+"".join(f'<details class="g" id="c{n}"><summary>{E(t[l])}</summary><p><b>{u("syllabus",l)}</b></p><ol>'+"".join(f"<li>{E(T(m)[l])}</li>" for m in ms)+f'</ol><a class="btn" href="{book}?topic={quote(t["en"])}">{u("book",l)}</a></details>' for n,(t,ms) in enumerate(COURSES))
    if p=="articles":
        cats=["YouTube","LinkedIn","Facebook","Other"]
        c="";cnt={k:0 for k in cats}
        for a in ARTICLES:
            v,t,d=a[:3]; ex=a[3] if len(a)>3 else ""
            if not v: continue
            yt=not v.startswith("http")
            link=f"https://www.youtube.com/watch?v={v}" if yt else v
            cat="YouTube" if yt or "youtu" in v else "LinkedIn" if "linkedin." in v else "Facebook" if ("facebook." in v or "fb.com" in v or "fb.watch" in v) else "Other"
            cnt[cat]+=1
            img=f'<img loading="lazy" width="240" height="135" src="https://i.ytimg.com/vi/{E(v)}/mqdefault.jpg" alt="">' if yt else ""
            med=f'<p class="med">⚕️ {u("med",l)}</p>' if v in ("yss26dP2ZnQ","4YLB0ZEKSmI") else ""
            exh=f'<p class="ex">{E(ex)}</p>' if ex else ""
            btn=(u("watch",l)+" YouTube") if cat=="YouTube" else (u("read",l)+" "+cat) if cat!="Other" else u("readart",l)
            lab=cat if cat!="Other" else U["other"][l]
            c+=f'<details class="g art" data-c="{cat}"><summary><span class="src {cat.lower()}">{E(lab)}</span><span class="t">{E(t)}</span></summary><div class="ab">{img}<div><p class="dt">{E(d)}</p>{exh}{med}<a class="btn" href="{E(link)}" target="_blank" rel="noopener">{btn}</a></div></div></details>'
        tabs=f'<button aria-pressed="true" data-c="all">{u("all",l)} <i>{sum(cnt.values())}</i></button>'+"".join(f'<button aria-pressed="false" data-c="{k}">{E(k if k!="Other" else U["other"][l])} <i>{cnt[k]}</i></button>' for k in cats)
        return h+f'<div class="tabs" role="group">{tabs}</div><div class="arts">{c}<p id="ae" class="lead sub" hidden>{u("noart",l)}</p></div>'
    if p=="contact":
        t="".join(profile(n,"../" if l!="en" else "",*m) for n,m in enumerate(TEAM))
        sl="".join(f'<li><span>{E(T(d)[l])}</span><b>{E(T(v)[l] if "|" in v else v)}</b></li>' for d,v in SLOTS)
        return f'''<h1 class="ct">{u(p,l)}</h1><div class="cl"><aside class="g box me"><h3>Amithafz</h3><a class="btn green" href="{WAU(l)}" target="_blank" rel="noopener">{I_WA}WhatsApp {PHONE}</a><a class="btn mail" href="mailto:{EMAIL}">{I_MAIL}{EMAIL}</a><h4>{u("slots",l)}</h4><ul class="slots">{sl}</ul><a class="btn gold" href="{fn("appointments")}">{u("book",l)}</a></aside><section><h2>{u("team",l)}</h2><div class="profs">{t}</div></section></div>'''+crisis(l)

KEYWORDS = {  # search keywords per page (English); local-language service names are added automatically
 "home":"Amithafz Psychology, counselling in Sri Lanka, psychologist Sri Lanka, online counselling, mental health support, Tamil counselling, Sinhala counselling, school for special needs, psychology courses",
 "services":"counselling services Sri Lanka, premarital counselling, marital counselling, psychological counselling, educational counselling, work stress support, active listening",
 "appointments":"book counselling appointment, online counselling booking, counsellor WhatsApp Sri Lanka, psychological testing",
 "topics":"anxiety, depression, stress, ADHD, OCD, PTSD, trauma, CBT, mindfulness, special needs programme, active listening",
 "courses":"psychology courses Sri Lanka, certificate in counselling, online psychology classes, applied psychology, child psychology course",
 "articles":"psychology articles, mental health videos in Tamil, counselling blog, positive psychology",
 "contact":"contact counsellor Sri Lanka, Sajeeha Fayaz, Shazna Naushard, psychological counsellor, lecturer, life skills trainer, motivational speaker",
}
def keywords(l,p):
    local=[] if l=="en" else [U[p][l]]+[t[l] for _,t,_d in SERVICES]
    return ", ".join(dict.fromkeys(KEYWORDS[p].split(", ")+local))

def page(l,p):
    root="../" if l!="en" else ""
    url=f"{SITE_URL}/{path(l,p)}"
    title=f"{BRAND} | {SLIDES[0][0][l]}, {SLIDES[1][0][l]}" if p=="home" else f"{U[p][l]} | {BRAND}"
    alt="".join(f'<link rel="alternate" hreflang="{k}" href="{SITE_URL}/{path(k,p)}">' for k in L)+f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/{path("en",p)}">'
    graph=[{"@type":["ProfessionalService","LocalBusiness"],"@id":SITE_URL+"/#org","name":BRAND,"url":SITE_URL+"/","telephone":"+"+WA,"email":EMAIL,"areaServed":"LK","logo":SITE_URL+"/assets/icon-512.png","image":SITE_URL+"/assets/icon-512.png","sameAs":[h for h in SOCIAL.values() if h.rstrip("/").count("/")>2],"knowsLanguage":L,"description":SUB[l],
      "hasOfferCatalog":{"@type":"OfferCatalog","name":U["services"][l],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":t[l],"description":d[l]}} for _,t,d in SERVICES]}},
      {"@type":"WebPage","url":url,"name":title,"inLanguage":l,"keywords":keywords(l,p),"about":{"@id":SITE_URL+"/#org"}}]
    graph[0]["openingHoursSpecification"]=[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"08:00","closes":"15:00"}]
    if p!="home":
        graph.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":n+1,"name":U[x][l],"item":f"{SITE_URL}/{path(l,x)}"} for n,x in enumerate(["home",p])]})
    if p=="contact":
        graph+=[{"@type":"Person","name":m[0],"jobTitle":m[1].split(" | "),"worksFor":{"@id":SITE_URL+"/#org"},"image":f"{SITE_URL}/assets/{m[0].lower().replace(' ','-')}.webp"} for m in TEAM]
    if p=="home":
        graph.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a[l],"acceptedAnswer":{"@type":"Answer","text":b[l]}} for a,b in FAQ]})
    if p=="courses":
        graph+=[{"@type":"Course","name":t[l],"description":", ".join(T(m)[l] for m in ms),"provider":{"@id":SITE_URL+"/#org"}} for t,ms in COURSES]
    ld=json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False).replace("<","\\u003c")
    idx=[[U[x][l],fn(x)] for x in PAGES]+[[t[l],f"services.html#s{n}"] for n,(_,t,_d) in enumerate(SERVICES)]+[[T(x)[l],"topics.html"] for _,xs in TOPICS for x in xs]+[[t[l],f"courses.html#c{n}"] for n,(t,_) in enumerate(COURSES)]
    idx.append([LISTEN[0][l],"topics.html#listening"])
    idx.append([SPECIAL[l],"topics.html#special"])
    cfg=json.dumps({"idx":idx,"wa":WA,"mail":EMAIL,"none":U["noresult"][l]},ensure_ascii=False).replace("<","\\u003c")
    nav="".join(f'<li><a href="{fn(x)}"{" aria-current=page" if x==p else ""}>{u(x,l)}</a></li>' for x in PAGES)
    def rel(k):
        return root+("" if k=="en" else k+"/")+fn(p)
    short={"en":"EN","si":"සිං","ta":"தமிழ்"}
    langs="".join(f'<a href="{rel(k)}" hreflang="{k}" lang="{k}" title="{LN[k]}"{" aria-current=true" if k==l else ""}>{short[k]}</a>' for k in L)
    ico="".join(f'<a href="{E(h)}" target="_blank" rel="noopener" aria-label="{k}">{I_SOC[k]}</a>' for k,h in SOCIAL.items())
    soc="".join(f'<a href="{E(h)}" target="_blank" rel="noopener">{k}</a>' for k,h in SOCIAL.items())
    d=E(HOMEDESC[l] if p=="home" else f"{U[p][l]} — {SUB[l]}")
    return f'''<!doctype html><html lang="{l}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data: https://i.ytimg.com; object-src 'none'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{E(title)}</title><meta name="description" content="{d}"><meta name="keywords" content="{E(keywords(l,p))}"><meta name="author" content="{E(BRAND)}"><meta name="geo.region" content="LK">
<link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary">
<link rel="icon" href="{root}assets/icon-48.png" type="image/png" sizes="48x48"><link rel="apple-touch-icon" href="{root}assets/icon-180.png"><meta name="color-scheme" content="only light"><meta name="theme-color" content="#124856"><meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1"><meta property="og:site_name" content="{E(BRAND)}"><meta property="og:image" content="{SITE_URL}/assets/share.jpg"><link rel="preload" href="{root}assets/head.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{root}assets/body.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{root}assets/style.css">
<script type="application/ld+json">{ld}</script></head><body><div class="orbs"></div>
<div class="top"><div class="tw"><a class="wa" href="{WAU(l)}" target="_blank" rel="noopener">{I_WA}<span>WhatsApp <b>{PHONE}</b></span></a><a class="ml" href="mailto:{EMAIL}">{I_MAIL}{EMAIL}</a><div class="soc">{ico}</div><div class="langs">{langs}</div></div></div>
<header class="w"><nav class="g nav"><a class="logo" href="index.html"><img src="{root}assets/logo.webp" width="54" height="54" alt="{E(BRAND)} logo"><span>{E(BRAND.split()[0])}<small>{u("tag",l)}</small></span></a>
<ul>{nav}</ul><button class="rb sb" aria-label="{u("search",l)}" aria-expanded="false">{I_SEARCH}</button><button class="rb menu" aria-label="Menu" aria-expanded="false">☰</button>
<div class="s" hidden><input id="q" type="search" placeholder="{u("search",l)}" aria-label="{u("search",l)}"><div id="res" hidden></div></div></nav></header>
<main class="w">{body(l,p)}</main>
<footer><div>{soc}</div><p>{u("disc",l)}</p><p>© {BRAND}</p></footer>
<script type="application/json" id="cfg">{cfg}</script><script src="{root}assets/app.js" defer></script></body></html>'''

def write(f,s):
    os.makedirs(os.path.dirname(f) or ".",exist_ok=True)
    open(f,"w",encoding="utf-8").write(s)

os.chdir(os.path.dirname(os.path.abspath(__file__)))
for l in L:
    for p in PAGES:
        write(("" if l=="en" else l+"/")+fn(p), page(l,p))
write("assets/style.css",CSS); write("assets/app.js",JS)
write(".nojekyll","")
write("robots.txt","User-agent: *\nAllow: /\n\n"+"".join(f"User-agent: {b}\nAllow: /\n\n" for b in ["GPTBot","OAI-SearchBot","ChatGPT-User","ClaudeBot","Claude-SearchBot","PerplexityBot","Google-Extended","Bingbot"])+f"Sitemap: {SITE_URL}/sitemap.xml\n")
write("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{SITE_URL}/{path(l,p)}</loc></url>\n" for l in L for p in PAGES)+"</urlset>\n")
write("llms.txt",f"# {BRAND}\n\n> {SUB['en']}\n\nWhatsApp: +{WA}\nEmail: {EMAIL}\n"+"".join(f"{k}: {v}\n" for k,v in SOCIAL.items())+"\n## Hours\n"+"".join(f"- {T(d)['en']}: {T(v)['en'] if '|' in v else v}\n" for d,v in SLOTS)+"\n## Team\n"+"".join(f"- {m[0]}: {m[1]}\n" for m in TEAM)+"\n## Services\n"+"".join(f"- {t['en']}: {d['en']}\n" for _,t,d in SERVICES)+"\n## Pages\n"+"".join(f"- [{U[p]['en']}]({SITE_URL}/{path('en',p)})\n" for p in PAGES)+"\n## FAQ\n"+"".join(f"- {a['en']} {b['en']}\n" for a,b in FAQ)+"\n## Crisis support in Sri Lanka\n- 1333 (24/7 crisis line)\n- 1926 (National Mental Health Helpline)\n- 1990 (ambulance)\n")
print("Built", len(L)*len(PAGES), "pages")
