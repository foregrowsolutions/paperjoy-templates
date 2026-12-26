"""
The 24 resume templates: a layout (drawn by the app), its colour, and a made-up sample person.

The sample is only for the preview. When someone uses a template the app keeps the layout and the section names,
and leaves every detail blank for them (or the AI) to fill in.

To change one: edit it and raise its version. Section types: see RsType in the app.
"""

import dsl


def it(title="", org="", dates="", *points, note=""):
    d = {}
    if title: d["title"] = title
    if org: d["org"] = org
    if dates: d["dates"] = dates
    if note: d["note"] = note
    if points: d["points"] = list(points)
    return d


def sec(type_, title, *items, rows=None):
    s = {"type": type_, "title": title}
    if items: s["items"] = [i if isinstance(i, dict) else it(i) for i in items]
    if rows: s["rows"] = [list(r) for r in rows]
    return s


exp = lambda title, *i: sec("Experience", title, *i)
proj = lambda title, *i: sec("Projects", title, *i)
edu = lambda title, *i: sec("Education", title, *i)
skills = lambda title, *i: sec("Skills", title, *i)
tools = lambda title, *i: sec("Tools", title, *i)
certs = lambda title, *i: sec("Certificates", title, *i)
langs = lambda *i, title="Languages": sec("Languages", title, *i)
awards = lambda title, *i: sec("Achievements", title, *i)
text = lambda title, *i: sec("Text", title, *i)
personal = lambda title, *kv: sec("Personal", title, *[it(k, v) for k, v in kv])
numbers = lambda title, *kv: sec("Numbers", title, *[it(k, v) for k, v in kv])
DECL = "I declare that the details given above are true to the best of my knowledge."

RESUMES = []


def add(id_, style, accent, name, title, email, city, link, summary, sections, tags, description, person=None, link_label="", version=1):
    r = {"style": style, "accent": 0xFF000000 | int(accent[1:], 16), "name": name, "title": title, "phone": "+91 98765 43210", "email": email,
         "city": city, "link": link, "linkLabel": link_label, "summary": summary, "sections": sections}
    r = {k: v for k, v in r.items() if v != ""}
    if person:
        skin, hair, shirt, kind = person
        h = lambda c: 0xFF000000 | int(c[1:], 16)
        # pic: the HD portrait (tools/pictures/<id>.webp). Apps from before 0.4.0 don't know it and draw the simple person.
        r["person"] = {"skin": h(skin), "hair": h(hair), "shirt": h(shirt), "kind": kind, "pic": dsl.picture(f"{id_}.webp")}
        version = max(version, 2)
    RESUMES.append({"id": id_, "version": version, "description": description, "tags": ["resume", "cv", "job"] + tags, "resume": r})


# ------------------------------------------------------------------ simple layouts for job portals
add("rs-clear-line", "ClearLine", "#1a1a1a", "Aditya Kulkarni", "Backend Software Engineer", "aditya.kulkarni@example.com", "Pune", "linkedin.com/in/yourname",
    "Backend engineer with 5 years of experience building payment and order systems in Java and Spring Boot. Comfortable owning a service from design to on-call support, and mentoring newer engineers.",
    [skills("Skills", it("Languages", "", "", "Java", "Kotlin", "SQL", "Python"), it("Frameworks", "", "", "Spring Boot", "Hibernate", "Kafka", "gRPC"),
            it("Tools", "", "", "PostgreSQL", "Redis", "Docker", "Kubernetes", "AWS", "Git", "Jenkins")),
     exp("Work experience",
         it("Senior Software Engineer", "Nilgiri Softworks, Pune", "Apr 2024 – Present", "Lead a team of 4 building the refunds service used by all payment channels.",
            "Split one large order service into three, so each can be released on its own.", "Cut average response time from 900 ms to 250 ms by adding caching and fixing slow queries."),
         it("Software Engineer", "Tamarind Pay, Bengaluru", "Jul 2021 – Mar 2024", "Built the settlement report that the finance team uses every day.",
            "Wrote automated tests for the checkout flow and set up the release pipeline.", "Handled production issues in a weekly on-call rota.")),
     proj("Projects", it("Local bus timings app", "Personal project, Kotlin and PostgreSQL", "2023", "Shows live arrival times for city buses; the code is public on GitHub.")),
     edu("Education", it("B.E. Computer Engineering", "Savitribai Phule Pune University", "2017 – 2021", note="CGPA 8.4 / 10")),
     certs("Certifications", it("AWS Certified Developer – Associate", "", "2024"), it("Oracle Certified Professional, Java SE 17", "", "2023")),
     langs("English", "Hindi", "Marathi")],
    ["ats", "naukri", "portal", "software", "simple"], "One plain column with clear headings. The safest choice for job sites and hiring software.")

add("rs-first-step", "FirstStep", "#1d5fbf", "Sneha Reddy", "B.Tech Computer Science graduate, 2026", "sneha.reddy@example.com", "Hyderabad", "github.com/yourname",
    "Recent graduate looking for a first role in web development. Built and launched two working projects, and enjoys turning an unclear problem into something people can use.",
    [edu("Education", it("B.Tech, Computer Science", "Osmania University, Hyderabad", "2026", note="8.6 CGPA"), it("Class 12, MPC", "Telangana State Board", "2022", note="94%"),
         it("Class 10", "Telangana State Board", "2020", note="9.8 GPA")),
     proj("Projects",
          it("Hostel mess feedback app", "React, Node.js, MongoDB", "Jan – Apr 2026", "Students rate each meal; the mess committee sees the week's results on one page.", "Used by 300 students in two hostels during the final semester."),
          it("Handwritten digit reader", "Python, TensorFlow", "Aug – Nov 2025", "Reads marks from scanned answer sheets and fills in a spreadsheet.", "Won second prize at the department project day.")),
     exp("Internship", it("Web Development Intern", "Banyan Labs, Hyderabad", "May – Jul 2025", "Fixed 20 bugs in the customer portal and added a search box to the orders page.",
                          "Learned code review, Git branches and daily stand-ups in a team of 6.")),
     skills("Skills", "JavaScript", "React", "Node.js", "Python", "SQL", "HTML and CSS", "Git", "Problem solving"),
     awards("Achievements", it("Smart India Hackathon finalist", "", "2025"), "Coding club lead, 60 members"), langs("Telugu", "English", "Hindi")],
    ["fresher", "student", "campus", "naukri", "first job"], "Education and projects first, for freshers and campus placement.")

add("rs-margin-notes", "MarginNotes", "#0f6b63", "Farhan Khan", "Supply Chain Manager", "farhan.khan@example.com", "Ahmedabad", "",
    "Supply chain manager with 12 years in packaged foods. Runs planning, warehousing and transport for 9 states, and is known for calm, clear work when stock or trucks run short.",
    [exp("Experience",
         it("Supply Chain Manager", "Saffron Foods, Ahmedabad", "2021 – Present", "Manages 6 warehouses and a team of 38.", "Brought late deliveries down from 14% to 5% in two years.", "Moved stock planning from spreadsheets to SAP without stopping dispatch."),
         it("Assistant Manager, Logistics", "Coastline Packaged Goods, Surat", "2017 – 2021", "Renegotiated transport contracts with 22 carriers.", "Set up a daily dispatch board that sales and stores both use."),
         it("Logistics Executive", "Marigold Traders, Vadodara", "2014 – 2017", "Planned routes for 40 trucks a day across Gujarat.")),
     skills("Skills", "Demand and stock planning", "SAP MM and WM", "Transport contracts", "Warehouse layout and safety", "Team leadership", "Excel and Power BI"),
     edu("Education", it("MBA, Operations", "Gujarat University", "2014"), it("B.Com", "Gujarat University", "2012")),
     certs("Certificates", it("APICS CSCP", "", "2020"), it("Lean Six Sigma Green Belt", "", "2018")), langs("English", "Hindi", "Gujarati", "Urdu")],
    ["experienced", "manager", "naukri", "portal"], "Headings in the margin and room for a long career.")

add("rs-skills-first", "SkillsFirst", "#8f4310", "Meera Nambiar", "Moving from hotel operations to customer success", "meera.nambiar@example.com", "Kochi, open to remote", "",
    "Eight years of looking after guests and leading front-office teams, a two-year family break, and a recent certificate in customer success. Ready to bring the same care to software customers.",
    [skills("What I bring",
            it("Keeping customers happy", "", "", "Handled 40 to 60 guest requests a day.", "Turned complaints into repeat bookings by calling back the same day."),
            it("Leading people", "", "", "Trained 25 front-office staff.", "Planned shifts for a team of 14, including festivals."),
            it("Tools and data", "", "", "HubSpot, Zendesk, Excel, Google Sheets.", "Built the weekly guest-feedback report."),
            it("Clear communication", "", "", "Wrote reply templates still used by the hotel.", "Fluent in English, Malayalam, Hindi and Tamil.")),
     certs("Recent learning", it("Certificate in Customer Success", "online course with a final project", "2026"), it("Volunteer coordinator", "neighbourhood library, Kochi", "2025 – 2026")),
     exp("Work history",
         it("Career break", "full-time parent", "2024 – 2026", "Kept skills current with the course and volunteering listed above."),
         it("Front Office Manager", "Backwater Residency, Kochi", "2020 – 2024", "Ran a 14-person team for a 90-room hotel and handled group bookings."),
         it("Guest Relations Executive", "Palm Court Hotel, Bengaluru", "2016 – 2020", "First contact for guests; promoted twice in four years.")),
     edu("Education", it("Bachelor of Hotel Management", "Mahatma Gandhi University, Kottayam", "2016")),
     sec("References", "References", "Available from both hotels on request.")],
    ["career change", "career break", "return to work"], "Puts what you can do above where you worked. For a career change or a break.")

# ------------------------------------------------------------------ more colour and character
add("rs-right-hand", "RightHand", "#4a3a8c", "Ishaan Verma", "Human Resources Manager", "ishaan.verma@example.com", "Gurugram, Haryana", "",
    "HR manager with 10 years in hiring, payroll and employee relations for manufacturing and services companies. Believes good policy is the kind people can read in two minutes.",
    [exp("Experience",
         it("HR Manager", "Kaveri Auto Parts, Gurugram", "2021 – Present", "Hired 180 people in three years across four plants.", "Rewrote the leave policy in plain Hindi and English.", "Runs monthly open-house meetings with shop-floor teams."),
         it("Senior HR Executive", "Mehfil Hospitality, New Delhi", "2018 – 2021", "Took payroll for 600 staff in-house.", "Set up the first induction programme for new joiners."),
         it("HR Executive", "Lotus Staffing, Noida", "2016 – 2018", "Screened and scheduled 30 candidates a week.")),
     edu("Education", it("MBA, Human Resources", "Guru Gobind Singh Indraprastha University", "2016"), it("BBA", "University of Delhi", "2014")),
     awards("Achievement", it("Best People Practice award", "Kaveri Auto Parts", "2023")),
     skills("Skills", "Hiring and interviews", "Payroll and PF, ESI", "Labour law basics", "Employee relations", "Training", "Zoho People, Excel"),
     langs("Hindi", "English", "Punjabi"), certs("Certificates", it("SHRM-CP", "", "2022"), it("POSH trainer", "", "2020")), sec("Interests", "Interests", "Hockey", "Hindi poetry")],
    ["photo", "office", "corporate", "hr"], "An arched photo in a soft side panel, for office and corporate roles.", ("#c98f66", "#2a1d18", "#4a3a8c", "short"))

add("rs-masthead", "Masthead", "#b3265a", "Tanvi Deshmukh", "Regional Sales Manager", "tanvi.deshmukh@example.com", "Mumbai", "",
    "Sales manager who likes the first meeting and the fifth renewal equally. Eight years in consumer goods, now looking after dealers across Maharashtra and Goa.",
    [numbers("In numbers", ("₹12 Cr", "yearly sales handled"), ("140", "active dealers"), ("3 years", "running above target")),
     exp("Experience",
         it("Regional Sales Manager", "Peacock Home Care, Mumbai", "2022 – Present", "Leads 9 sales officers in Maharashtra and Goa.", "Opened 45 new dealers in smaller towns, now a fifth of the region's sales.",
            "Started a monthly dealer visit plan that cut late payments by half."),
         it("Area Sales Executive", "Sunbird Beverages, Pune", "2018 – 2022", "Grew the Pune area from 30 to 85 outlets.", "Trained new joiners on pitching and order booking.")),
     skills("Skills", "Dealer networks", "Negotiation", "Team targets", "CRM", "Product launches", "Excel"),
     edu("Education", it("MBA, Marketing", "University of Mumbai", "2018"), it("B.M.S.", "University of Mumbai", "2016")),
     langs("Marathi", "Hindi", "English", "Konkani"), awards("Awards", it("Best Region", "Peacock Home Care", "2024"))],
    ["photo", "sales", "marketing", "colour"], "A bold colour band with your photo and three results.", ("#d9a27c", "#23150f", "#2b2b3a", "long"))

add("rs-big-type", "BigType", "#ffd23f", "Zoya Sheikh", "Graphic designer who makes packaging people keep.", "zoya.sheikh@example.com", "Jaipur", "behance.net/yourname", "",
    [exp("Work",
         it("Senior Designer", "Bulbul Studio", "2023 – now", "Leads packaging for tea, spice and skincare brands, from first sketch to print checks."),
         it("Graphic Designer", "Indigo Press", "2020 – 2023", "Designed 60 book covers and the house style for a children's series."),
         it("Junior Designer", "Freelance", "2019 – 2020", "Logos, menus and festival posters for shops in Jaipur.")),
     proj("Selected projects",
          it("Chai tin range", "Bulbul Studio", "2025", "Six reusable tins, each drawn around a different hill station."),
          it("Monsoon type poster", "personal work", "2024", "Hand-lettered Hindi and English poster shown at a city design fair."),
          it("Folk tales series", "Indigo Press", "2022", "Twelve covers using block-print patterns.")),
     skills("Good at", "Packaging", "Illustration", "Hindi and English lettering", "Print production", "Brand systems"),
     tools("Tools", "Illustrator", "Photoshop", "InDesign", "Figma", "Procreate"), edu("Studied", it("B.Des, Visual Communication", "Design college, Jaipur", "2019")),
     langs("Hindi", "Urdu", "English", title="Speaks"), awards("Awards", it("Young Designer shortlist", "", "2024"))],
    ["designer", "creative", "writer", "bold"], "Your name, very large, on colour. For designers, writers and creators.")

add("rs-corner-office", "CornerOffice", "#14284b", "Raghav Subramanian", "Chief Operating Officer, manufacturing and retail", "raghav.s@example.com", "Chennai", "linkedin.com/in/yourname",
    "Operations leader with 22 years in manufacturing and retail, the last six as COO. Has opened plants, merged two companies and handed over teams that kept improving.",
    [awards("Career highlights", "Took revenue from ₹310 Cr to ₹720 Cr in six years, with one new plant.", "Joined two companies' supply chains in nine months with no lost customers.",
            "Raised on-time delivery from 81% to 96% across 14 sites.", "Built the first women-led assembly line in the group, 220 people."),
     exp("Experience",
         it("Chief Operating Officer", "Coromandel Home Products, Chennai", "2020 – Present", "Responsible for 5 plants, 14 warehouses and 2,400 people.", "Reports to the board; leads the annual plan and capital spending.",
            "Set up a safety council that every plant head attends."),
         it("Vice President, Operations", "Banyan Retail Group, Bengaluru", "2013 – 2020", "Expanded from 60 to 210 stores in South India.", "Brought store staffing and stock onto one system."),
         it("Plant Manager", "Vaigai Engineering, Coimbatore", "2004 – 2013", "Rose from graduate trainee to plant head in seven years.")),
     edu("Education", it("Executive MBA", "Anna University", "2012"), it("B.E. Mechanical", "Anna University", "2004")),
     text("Board and advisory", "Independent director, Neem Packaging, 2023 – Present", "Mentor, Tamil Nadu small-industry programme"), langs("Tamil", "English", "Hindi", "Kannada")],
    ["executive", "director", "senior", "leadership"], "A dark header with gold lines, for senior managers and directors.")

# ------------------------------------------------------------------ made for a kind of job
add("rs-ledger", "Ledger", "#6b1f2a", "Priyanka Agarwal", "Chartered Accountant", "priyanka.agarwal@example.com", "Kolkata", "",
    "Chartered Accountant with 7 years in statutory audit, GST and company accounts. Trusted to close the books on time and explain the numbers to people who aren't accountants.",
    [exp("Professional experience",
         it("Finance Manager", "Hooghly Textiles Ltd, Kolkata", "2022 – Present", "Closes monthly accounts for three companies within five working days.", "Handles GST returns, TDS and yearly tax audit.", "Prepares the quarterly report for the bank and the board."),
         it("Audit Manager", "Sen & Bagchi, Chartered Accountants", "2019 – 2022", "Led statutory audits for 18 clients in trading and manufacturing.", "Reviewed the work of 6 article assistants."),
         it("Article Assistant", "Sen & Bagchi, Chartered Accountants", "2016 – 2019", "Completed articleship in audit, income tax and company law.")),
     edu("Qualifications", it("Chartered Accountant", "Institute of Chartered Accountants of India", "2019"), it("B.Com (Honours)", "University of Calcutta", "2016", note="First class"),
         it("Class 12, Commerce", "West Bengal Council", "2013", note="91%")),
     skills("Areas of practice", "Statutory audit", "GST and TDS", "Ind AS", "Company law filings", "Budgeting", "Tally Prime", "SAP FICO", "Advanced Excel"),
     text("Memberships and languages", "Associate member, ICAI, since 2019", "Bengali, Hindi, English")],
    ["accountant", "ca", "lawyer", "bank", "finance"], "Centred and formal, like a well-kept account book.")

add("rs-chalkboard", "Chalkboard", "#24513f", "Lakshmi Iyer", "Mathematics teacher, Classes 6 to 10", "lakshmi.iyer@example.com", "Mysuru", "",
    "I teach maths with things children can touch: matchsticks, maps, cricket scores. Twelve years in CBSE schools, and still the teacher who stays back for the last doubt.",
    [sec("Table", "What I teach", rows=[("Subject", "Classes", "Board", "Years"), ("Mathematics", "9 and 10", "CBSE", "8"), ("Mathematics", "6 to 8", "CBSE", "12"), ("Science", "6 to 8", "CBSE", "4")]),
     exp("Schools",
         it("Senior Mathematics Teacher", "Chamundi Public School, Mysuru", "2018 – Present", "Class teacher for 10-B; every student passed the board maths paper three years running.",
            "Runs the Saturday maths club, 35 children.", "Guides two newer teachers on lesson plans."),
         it("Mathematics and Science Teacher", "Vidya Mandir, Mandya", "2014 – 2018", "Taught Classes 6 to 8 and organised the yearly science fair.")),
     edu("Qualifications", it("B.Ed.", "University of Mysore", "2014"), it("M.Sc. Mathematics", "University of Mysore", "2012"), it("CTET", "Paper II", "qualified 2015")),
     skills("In the classroom", "Smart board", "GeoGebra", "Google Classroom", "activity-based lessons", "parent meetings"),
     langs("Kannada", "English", "Tamil", "Hindi"), awards("Recognition", it("Best Teacher", "Chamundi Public School", "2023"))],
    ["teacher", "tutor", "school", "photo"], "A framed board for a header and a table of what you teach.", ("#b97f58", "#1c1412", "#e0a63a", "bun"))

add("rs-biodata", "Biodata", "#1a1a1a", "Suresh Kumar Yadav", "", "suresh.yadav@example.com", "", "", "",
    [personal("Personal details", ("Father's name", "Shri Ram Prasad Yadav"), ("Date of birth", "14 August 2001"), ("Gender", "Male"), ("Category", "[As in your certificate]"), ("Nationality", "Indian")),
     personal("Address", ("Permanent address", "Village Rampur, Post Chunar, District Mirzapur, Uttar Pradesh 231304"), ("Present address", "Same as above")),
     personal("Post applied for", ("Post", "Junior Assistant"), ("Advertisement no.", "[Number and date]")),
     edu("Educational qualifications", it("B.A., Hindi and Political Science", "Banaras Hindu University", "2022", note="64%"), it("Intermediate, Arts", "U.P. Board", "2019", note="71%"), it("High School", "U.P. Board", "2017", note="76%")),
     personal("Other qualifications", ("Computer", "CCC certificate, 2022"), ("Typing", "Hindi 28 wpm, English 35 wpm"), ("Languages", "Hindi, English, Bhojpuri")),
     exp("Experience", it("Data Entry Operator", "Block Office, Chunar (contract)", "June 2023 – May 2025")),
     sec("Declaration", "Declaration", "I hereby declare that all the information given above is true and correct to the best of my knowledge and belief.")],
    ["government", "sarkari", "bio-data", "form", "application"], "Ruled tables, a passport photo box and a signed declaration.")

add("rs-site-ready", "SiteReady", "#b8420c", "Manoj Das", "Electrician, 8 years", "", "Bhubaneswar", "", "",
    [skills("Work I can do", "House and shop wiring", "Panel board fitting", "Motor and pump repair", "Inverter and solar fitting", "Fault finding", "Reading site drawings"),
     exp("Where I have worked",
         it("Utkal Builders, Bhubaneswar", "", "2022 to now", "Wiring for three apartment buildings, 120 flats."), it("Konark Cement Works, Cuttack", "", "2019 to 2022", "Motor and panel repair on night and day shifts."),
         it("Helper with a local contractor", "", "2018 to 2019", "Learned house wiring and safety rules.")),
     certs("Training and licence", it("ITI Electrician", "Cuttack", "2018"), it("Wireman licence", "Odisha", "valid to 2029"), it("Two-wheeler licence")),
     text("About me", "Lives in Bhubaneswar", "Speaks Odia, Hindi, Bengali", "Ready to travel or relocate"),
     text("Can start", "Within 7 days. Day or night shift."), sec("References", "Ask about my work", "[Name and phone of a past employer]")],
    ["electrician", "driver", "technician", "plumber", "mechanic", "photo"], "Large words, a big phone number and ticks for the work you do.", ("#a86f4a", "#17110f", "#b8420c", "short"))

# ------------------------------------------------------------------ latest
add("rs-bento", "Bento", "#2f4bd8", "Kavya Menon", "Product designer", "kavya.menon@example.com", "Bengaluru", "yourname.design",
    "I design apps for people who are new to apps: first-time banking users, shop owners, parents.",
    [numbers("In numbers", ("7", "years of designing apps for phones")),
     exp("Experience",
         it("Senior Product Designer", "Dabba Pay, Bengaluru", "2022 – Present", "Redesigned sign-up so a new user finishes in 3 screens instead of 9.", "Runs weekly tests with real shop owners."),
         it("Product Designer", "Mitti Commerce, Bengaluru", "2019 – 2022", "Designed the seller app from first sketch to launch.", "Added voice search in Kannada and Hindi."),
         it("Design Intern", "Mitti Commerce, Bengaluru", "2018", "Drew icons and tested early screens with 30 sellers.")),
     text("A project I am proud of", "A money-sending screen that works by voice, made for people who do not read easily.", "Tested with 60 people in 3 towns; sending money takes 2 screens."),
     skills("Good at", "User research", "Interface design", "Prototyping", "Design systems", "Writing for screens"), tools("Tools", "Figma", "Framer", "Maze", "Adobe Illustrator"),
     langs("Malayalam", "English", "Kannada", "Hindi", title="Speaks"), edu("Education", it("B.Des, Interaction Design", "Design college, Bengaluru", "2019"))],
    ["designer", "product", "startup", "photo", "tiles"], "Rounded tiles, each with one part of your story.", ("#c68a60", "#20130e", "#ffb84d", "long"), "See my work")

add("rs-metro", "Metro", "#c8102e", "Rohit Bansal", "Senior data analyst", "rohit.bansal@example.com", "New Delhi", "",
    "Analyst with 8 years of turning messy sales and trip data into decisions people act on. Happiest when a report replaces a two-hour meeting.",
    [exp("What I did at each stop",
         it("Senior Data Analyst", "Kirana Connect, New Delhi", "2023 – Present", "Forecasts weekly demand for 4,000 shops; stock-outs are down by a third.", "Leads two analysts and reviews all numbers sent to the leadership team."),
         it("Data Analyst", "Pahiya Mobility, Gurugram", "2020 – 2023", "Found the 12 pickup points causing most late trips; fixing them cut delays by 18%.", "Built 9 live dashboards in Power BI."),
         it("Junior Analyst", "Tarang Telecom, Noida", "2018 – 2020", "Automated a daily report that used to take three hours by hand.")),
     tools("Tools", "SQL", "Python, pandas", "Power BI", "Tableau", "Advanced Excel", "Google BigQuery"),
     certs("Certificates", it("Microsoft Power BI Data Analyst", "", "2022"), it("Google Data Analytics", "", "2021")),
     edu("Education", it("B.Tech, Information Technology", "Delhi Technological University", "2018")), langs("Hindi", "English", "Punjabi")],
    ["analyst", "engineer", "it", "timeline"], "Your career drawn as a metro line, with every job a stop.")

add("rs-half-moon", "HalfMoon", "#0b6e8f", "Anjali Thomas", "Staff nurse, intensive care", "anjali.thomas@example.com", "Kozhikode, Kerala", "",
    "Registered nurse with 9 years in intensive and emergency care. Calm with families, exact with medicines, and used to teaching new nurses during a busy shift.",
    [personal("At a glance", ("Registration", "Kerala Nursing Council"), ("Life support", "BLS and ACLS, valid"), ("Shifts", "Day, night, on call")),
     exp("Hospital experience",
         it("Staff Nurse, ICU", "Malabar Lakeside Hospital, Kozhikode", "2020 – Present", "Cares for two critical patients each shift, including ventilator support.", "Trained 15 new nurses on infusion pumps and handover notes.",
            "Part of the team that brought down ICU infections over two years."),
         it("Staff Nurse, Emergency", "Sahyadri Medical Centre, Palakkad", "2017 – 2020", "Sorted incoming patients by urgency in a 20-bed emergency unit.", "Assisted doctors in trauma and cardiac cases.")),
     skills("Clinical skills", "Ventilator and airway care", "IV lines and infusion pumps", "ECG reading", "Wound care", "Patient and family counselling"),
     edu("Education", it("B.Sc. Nursing", "Kerala University of Health Sciences", "2017")), langs("Malayalam", "English", "Hindi", "Tamil")],
    ["nurse", "doctor", "hospital", "care", "photo"], "A round photo and your registration up front, for health and care work.", ("#8f5a3c", "#150d0a", "#ffffff", "bun"))

add("rs-night-mode", "NightMode", "#7ee0b5", "Karan Bhatt", "Video editor and motion artist", "karan.bhatt@example.com", "Mumbai", "vimeo.com/yourname",
    "I cut stories for screens of every size, from cinema trailers to 20-second reels. Fast, tidy with files, and good at working with feedback from many people.",
    [exp("Experience",
         it("Senior Video Editor", "Chowpatty Films, Mumbai", "2022 – Present", "Edits brand films and two web series.", "Set up a shared footage library for a team of 8.", "Delivers 4K masters and phone versions together."),
         it("Video Editor", "Rangoli Digital, Mumbai", "2019 – 2022", "Cut 300 short videos for food and travel channels.", "Made the title animation style for three shows."),
         it("Assistant Editor", "Rangoli Digital, Mumbai", "2018 – 2019", "Sorted and synced footage for five editors.")),
     proj("Projects", it("Local Train Diaries", "Short documentary, editor", "2024", "Shown at two student film festivals."), it("Monsoon Kitchen", "Web series, 8 episodes", "2023", "Edited and colour-graded every episode.")),
     tools("Software", "Premiere Pro", "After Effects", "DaVinci Resolve", "Blender", "Audition"), skills("Skills", "Story editing", "Colour grading", "Motion graphics", "Sound clean-up", "Subtitles", "Client reviews"),
     edu("Education", it("Diploma in Film Editing", "film school, Pune", "2018")), langs("Gujarati", "Hindi", "English", "Marathi")],
    ["video", "gaming", "tech", "dark", "photo"], "A dark page with a link to your work. Made for sharing on screen, not for printing.", ("#d09a70", "#2b1a12", "#2a2d3a", "short"), "Watch my showreel")

# ------------------------------------------------------------------ modern
add("rs-spine", "Spine", "#c23f25", "Nandini Rao", "Architect", "nandini.rao@example.com", "Hyderabad", "", "Homes and schools that stay cool without much air conditioning.",
    [text("Registration", "Council of Architecture, since 2017", "[Your registration number]"),
     exp("Practice",
         it("Project Architect", "Deccan Studio, Hyderabad", "2020 – Present", "Leads two schools and a 40-home community from drawings to handover.", "Checks contractor bills and visits every site weekly.", "Moved the studio from 2D drawings to BIM."),
         it("Junior Architect", "Laterite Workshop, Bengaluru", "2017 – 2020", "Prepared working drawings for 14 homes.", "Built the models used in client meetings."),
         it("Trainee Architect", "Laterite Workshop, Bengaluru", "2016 – 2017", "Measured old buildings and drew site plans.")),
     proj("Selected buildings", it("Courtyard School, Warangal: 600 students, no air conditioning in classrooms", "", "2025"), it("Three Neem Trees House, Hyderabad", "", "2023"), it("Weavers' community hall, Pochampally", "", "2021")),
     tools("Software", "Revit", "AutoCAD", "SketchUp", "Rhino", "Enscape", "Photoshop"), skills("Skills", "Climate-aware design", "site supervision", "approvals", "cost estimates"),
     edu("Education", it("B.Arch", "JNAFAU, Hyderabad", "2016")), langs("Telugu", "English", "Hindi", "Kannada")],
    ["architect", "engineer", "planner", "bold"], "Your name runs up the side like the spine of a book.")

add("rs-side-by-side", "SideBySide", "#1b3f8b", "Vikram Joshi", "Business analyst", "vikram.joshi@example.com", "Pune", "",
    "Six years of standing between business teams and engineers, and making sure both leave the room with the same plan.",
    [exp("Where I have worked",
         it("Senior Business Analyst", "Agni Insurance Tech, Pune", "2023 – Present", "Writes requirements for the claims product.", "Cut change requests after launch by 40% with early walkthroughs.", "Leads workshops with 6 partner companies.", "Trains two junior analysts."),
         it("Business Analyst", "Setu Consulting, Pune", "2021 – 2023", "Mapped the loan process of a co-operative bank and removed 11 paper steps.", "Tested each release with branch staff.", "Wrote the help guide used in 40 branches."),
         it("Associate Analyst", "Setu Consulting, Pune", "2020 – 2021", "Prepared process notes and training guides.")),
     text("A result I am proud of", "A new claim form that customers finish in 6 minutes instead of 25, with half as many calls for help."),
     skills("What I do well", "Requirement writing", "Process mapping", "Stakeholder workshops", "User testing", "Data checks in SQL and Excel"), tools("Tools", "Jira", "Confluence", "Visio", "Power BI", "SQL", "Excel"),
     edu("Education", it("MBA, Finance", "Symbiosis International University", "2020"), it("B.E. Electronics", "Savitribai Phule Pune University", "2018")),
     certs("Certificates", it("ECBA", "", "2021"), it("Certified Scrum Product Owner", "", "2023")), langs("Marathi", "Hindi", "English"), sec("Interests", "Outside work", "Fort trekking", "weekend chess coach")],
    ["business", "consulting", "finance", "analyst"], "Two even halves: where you worked, and what you do well.")

add("rs-file-tabs", "FileTabs", "#3d5a3a", "Shreya Ghosh", "Project manager", "shreya.ghosh@example.com", "Kolkata", "",
    "Project manager with 10 years in construction and IT roll-outs. Plans in detail, reports in plain words, and raises problems early.",
    [sec("Table", "Projects delivered", rows=[("Project", "My role", "Team", "Finished"), ("Hospital records system, 9 branches", "Project manager", "22", "2025"), ("Metro station interiors, 3 stations", "Assistant manager", "60", "2020"),
                                              ("Warehouse move, Howrah to Dankuni", "Coordinator", "15", "2017")]),
     exp("Experience",
         it("Project Manager", "Padma Systems, Kolkata", "2021 – Present", "Runs three projects at a time, with one weekly status page each.", "Finished the hospital roll-out two weeks early and within budget."),
         it("Assistant Project Manager", "Rajhans Infrastructure, Kolkata", "2018 – 2021", "Managed 14 contractors and the daily site schedule."),
         it("Project Coordinator", "Rajhans Infrastructure, Kolkata", "2016 – 2018", "Tracked material, permits and payments.")),
     skills("Skills", "Planning and budgets", "risk tracking", "vendor contracts", "MS Project", "Jira", "Primavera P6"),
     edu("Education", it("PMP certified", "", "2020"), it("B.Tech, Civil", "Jadavpur University", "2016"))],
    ["project manager", "coordinator", "construction"], "Folder tabs that keep each part of your work in its place.")

add("rs-bracket", "Bracket", "#a8326e", "Harpreet Kaur", "Digital marketing lead", "harpreet.kaur@example.com", "Chandigarh", "",
    "Marketer who tests small, reads the numbers, then spends. Seven years of building online sales for clothing and education brands.",
    [numbers("In numbers", ("2.4x", "online sales in two years"), ("₹3 Cr", "yearly ad budget managed"), ("6", "people in my team")),
     exp("Experience",
         it("Digital Marketing Lead", "Phulkari Lane, Chandigarh", "2022 – Present", "Runs search, social and email for an online clothing brand.", "Cut the cost of each new customer by 35%.", "Plans festival campaigns with design and stock teams."),
         it("Marketing Executive", "Gurukul Online, Mohali", "2019 – 2022", "Grew the student newsletter from 2,000 to 50,000 readers.", "Wrote and tested landing pages every week.")),
     skills("Skills", "Google and Meta ads", "SEO", "email", "analytics", "copywriting", "Canva"), edu("Education", it("BBA, Marketing", "Panjab University", "2019")),
     certs("Certificates", it("Google Ads Search", "", "2024"), it("HubSpot Content Marketing", "", "2022")), langs("Punjabi", "Hindi", "English")],
    ["marketing", "media", "social media"], "Strong corner frames and three big numbers.")

# ------------------------------------------------------------------ classic
add("rs-monogram", "Monogram", "#7a5a1e", "Daniel Fernandes", "Hotel General Manager", "daniel.fernandes@example.com", "Panaji, Goa", "",
    "Hotelier with 18 years in heritage and beach hotels. Leads by walking the floor, knows returning guests by name, and keeps costs as neat as the lobby.",
    [exp("Appointments",
         it("General Manager", "Casa Mandovi, Panaji", "2019 to present", "Leads 110 staff in a 74-room heritage hotel.", "Raised yearly occupancy from 58% to 76% and restored the old ballroom for weddings."),
         it("Operations Manager", "Palmeira Beach Resort, Candolim", "2013 to 2019", "Ran rooms, restaurants and events.", "Opened a second kitchen for large weddings."),
         it("Front Office Executive, later Manager", "Lakeview Palace Hotel, Udaipur", "2008 to 2013", "Handled reservations and guest relations for a 60-room hotel.")),
     edu("Education", it("Diploma in Hotel Management", "IHM Goa", "2008")), skills("Expertise", "Guest experience", "budgets", "weddings", "staff training", "food safety"), langs("English", "Konkani", "Hindi", "Portuguese"),
     awards("Honour", it("Heritage Hotel of the Year", "state tourism awards", "2023"))],
    ["hotel", "hospitality", "luxury", "formal"], "A fine double border with your initials at the top.")

add("rs-gazette", "Gazette", "#7c1d1d", "Asma Siddiqui", "Journalist and features editor, reporting in English, Hindi and Urdu", "asma.siddiqui@example.com", "Lucknow", "yourname.in",
    "Twelve years of reporting on schools, farms and small towns, for readers who live there.",
    [exp("Experience",
         it("Features Editor", "The Gomti Post", "2020 to present", "Edits a weekly eight-page section with four reporters.", "Started a rural page now read across 22 districts."),
         it("Senior Reporter", "Awadh Times", "2016 to 2020", "Covered education and farming.", "Broke a story on missing school meals that led to an official inquiry."),
         it("Reporter", "Awadh Times", "2014 to 2016", "City news, courts and civic services, with two stories a day.")),
     proj("Selected stories",
          it("The last ferry school", "Long read", "2024", "A year with children who row to class on the Ghaghara."), it("What the mandi pays", "Investigation", "2022", "Tracked onion prices from farm to shop over 90 days."),
          it("Ink and Urdu", "Photo essay", "2021", "The calligraphers still working in old Lucknow."), it("Books", "", "", "Contributor, an anthology of small-town reporting, 2023.")),
     skills("Skills", "Interviewing", "fact-checking", "editing", "right-to-information requests", "photography", "page planning"),
     edu("Education", it("M.A. Mass Communication", "University of Lucknow", "2014"), it("B.A. English", "", "2012")),
     awards("Awards", it("Regional reporting prize", "", "2020"), it("Fellowship for rural journalism", "", "2018")), langs("Urdu", "Hindi", "English", "Awadhi"),
     text("Teaching", "Guest lecturer in news writing, two colleges, since 2021."),
     sec("References", "What an editor says", it("“[One line from an editor about your work]”", "[Editor’s name and paper]"))],
    ["journalist", "writer", "editor", "newspaper"], "Laid out like a newspaper front page, in three columns.", link_label="Read my stories at")

add("rs-scholar", "Scholar", "#1f3d5c", "Dr. Arvind Mishra", "Assistant Professor of Botany", "arvind.mishra@example.com", "Department of Botany, [Your college], Varanasi", "ORCID [your number]", "",
    [text("Research interests", "River-bank plants of the Ganga plain, seed storage, and the use of local plants in village medicine."),
     exp("Academic positions",
         it("Assistant Professor", "[Your college], Varanasi", "2020 – present", "Teaches plant physiology and field botany; guides four Ph.D. students."), it("Postdoctoral Fellow", "national botanical institute, Lucknow", "2018 – 2020", "Worked on seed banks.")),
     edu("Education", it("Ph.D. Botany", "Banaras Hindu University", "2018"), it("M.Sc. Botany", "Banaras Hindu University", "2013", note="first class"), it("UGC NET", "Life Sciences", "2012", note="qualified with JRF"), it("B.Sc.", "University of Allahabad", "2011")),
     sec("Publications", "Selected publications", "Mishra, A. (2025). “Seed survival on flooded river banks.” [Journal name], 14(2), 88–101.", "Mishra, A. and [co-author] (2023). “Plants of the Varanasi ghats: a ten-year count.” [Journal name], 9(1), 12–30.",
         "Mishra, A. (2021). “Keeping village seed banks alive.” [Journal name], 6(4), 201–214."),
     awards("Grants and awards", it("Research grant for river-bank restoration, three years", "", "2024"), it("Young Botanist medal", "national botanical meeting", "2019")),
     skills("Teaching", "Plant physiology", "ecology", "field methods", "biostatistics"), sec("Interests", "Service", "Reviewer for two journals", "organiser, yearly plant survey"),
     sec("References", "References", "Two referees available on request.")],
    ["professor", "researcher", "academic", "phd"], "An academic CV with numbered publications.")

add("rs-office-classic", "OfficeClassic", "#27406b", "Rekha Patil", "Office Administrator", "rekha.patil@example.com", "Nashik, Maharashtra 422001", "",
    "To work as an office administrator in a well-run company where my experience in records, billing and staff support will be useful.",
    [exp("Work experience",
         it("Office Administrator", "Godavari Engineering Works, Nashik", "2020 – Present", "Handles billing, purchase orders and attendance for 80 staff.", "Keeps the vendor file and follows up on payments.", "Arranges travel and meetings for two directors."),
         it("Office Assistant", "Trimbak Traders, Nashik", "2016 – 2020", "Prepared invoices in Tally and answered customer calls.")),
     edu("Education", it("B.Com", "Savitribai Phule Pune University", "2016", note="62%"), it("H.S.C.", "Maharashtra State Board", "2013", note="68%"), it("S.S.C.", "Maharashtra State Board", "2011", note="74%")),
     tools("Computer skills", "Tally Prime", "MS Word", "Excel", "email", "Marathi and English typing", "MS-CIT certificate"),
     skills("Strengths", "Careful with records", "polite on the phone", "good at finishing work on time"),
     personal("Personal details", ("Date of birth", "9 May 1995"), ("Nationality", "Indian"), ("Languages", "Marathi, Hindi, English"), ("Marital status", "[Optional]")),
     sec("Declaration", "Declaration", it(DECL, "Nashik"))],
    ["office", "admin", "clerk", "accounts", "naukri", "format"], "The familiar Indian format with marks, personal details and a declaration.")

GROUPS = [("Simple layouts for job portals", 4), ("More colour and character", 4), ("Made for a kind of job", 4), ("Latest", 4), ("Modern", 4), ("Classic", 4)]
LABELS = {"ClearLine": "Clear Line", "FirstStep": "First Step", "MarginNotes": "Margin Notes", "SkillsFirst": "Skills First", "RightHand": "Right Hand", "BigType": "Big Type",
          "CornerOffice": "Corner Office", "SiteReady": "Site Ready", "Metro": "Metro Line", "HalfMoon": "Half Moon", "NightMode": "Night Mode", "SideBySide": "Side by Side",
          "FileTabs": "File Tabs", "OfficeClassic": "Office Classic"}


def templates():
    """The resumes in the shape build.py uses."""
    cats = [g for g, n in GROUPS for _ in range(n)]
    out = []
    for r, c in zip(RESUMES, cats):
        style = r["resume"]["style"]
        out.append({"id": r["id"], "title": LABELS.get(style, style), "kind": "Resume", "category": c, "premium": False, "version": r["version"],
                    "description": r["description"], "tags": r["tags"], "occasion": None, "design": None, "letterhead": None, "resume": r["resume"]})
    return out


if __name__ == "__main__":
    # python3 tools/resumes.py <path to the app's assets/resumes.json>
    import json, os, sys
    p = sys.argv[1]
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(RESUMES, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    pics = os.path.join(os.path.dirname(p), "template-pictures")
    os.makedirs(pics, exist_ok=True)
    for old in set(os.listdir(pics)) - set(dsl.PICTURES): os.remove(os.path.join(pics, old))
    for n, data in dsl.PICTURES.items(): open(os.path.join(pics, n), "wb").write(data)
    print(len(RESUMES), "resumes,", os.path.getsize(p) // 1024, "KB")
