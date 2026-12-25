"""All site content lives here. Edit this file, then run `python src/build.py`.

The site is one scrolling page (index.html) with a fixed navigation bar on the left. Sections appear in the
order of NAV below. Images are paths under assets/img/. Use "placeholder.svg" where a photo is still to come:
replace it with the real file name when you have one.
"""

SITE = {
    "name": "Anurisha Dunuwila",
    "full_name": "Anurisha Piyathma Dunuwila",
    "description": "Anurisha Dunuwila: Ph.D. student in Mechanical Engineering at Virginia Tech, working on acoustics, "
                   "ultrasound-driven microstructures, acoustofluidics and robotics.",
    "keywords": "mechatronics, robotics, acoustics, mechanical engineering, ultrasound, acoustofluidics, Virginia Tech",
    "email": "anurishad98@gmail.com",
    "year": 2026,
}

PLACEHOLDER = "placeholder.svg"

# Google Scholar profile id: publications are pulled from it by `python src/scholar.py`
# (and weekly by .github/workflows/update-publications.yml).
SCHOLAR_ID = "0nOm_yEAAAAJ"

# How many recent items the News section shows. News is generated from the dated items below (education,
# experience, awards, publications); give an item "news": [(date, html)] to word it yourself, or
# "news": False to leave it out.
NEWS_COUNT = 8

# Left navigation: (section id, Bootstrap icon name, label). Sections are rendered in this order.
NAV = [
    ("about", "person", "About"),
    ("news", "megaphone", "News"),
    ("education", "mortarboard", "Education"),
    ("experience", "briefcase", "Experience"),
    ("research", "lightbulb", "Research"),
    ("publications", "journal-text", "Publications"),
    ("portfolio", "images", "Portfolio"),
    ("awards", "trophy", "Awards"),
    ("volunteering", "people", "Volunteering"),
    ("skills", "tools", "Expertise &amp; Skills"),
    ("contact", "envelope", "Contact"),
]

# Shown as round buttons in the left bar: (icon, url, label). icon = a Bootstrap icon name ("bi-...")
# or one of the SVG icons in assets/img/icons ("google-scholar", "researchgate") or "orcid".
PROFILE_LINKS = [
    ("bi-github", "https://github.com/Anurisha-Dunuwila", "GitHub"),
    ("bi-linkedin", "https://linkedin.com/in/anurisha-dunuwila", "LinkedIn"),
    ("bi-envelope", "mailto:anurishad98@gmail.com", "Email"),
    ("google-scholar", "https://scholar.google.com/citations?user=0nOm_yEAAAAJ&hl=en", "Google Scholar"),
    ("orcid", "https://orcid.org/0009-0001-6702-175X", "ORCID"),
    ("researchgate", "https://www.researchgate.net/profile/Anurisha-Dunuwila", "ResearchGate"),
    ("bi-youtube", "https://www.youtube.com/@AnurishaDunuwila", "YouTube"),
]

# ------------------------------------------------------------------- about
PROFILE = {
    "photo": "my-profile-img.jpg",
    # Lines shown under the round photo in the About section
    "title": "Ph.D. Student &amp; Graduate Research Assistant",
    "affiliation": "Acoustics and Functional Materials Laboratory<br>Department of Mechanical Engineering<br>Virginia Tech",
    "affiliation_url": "https://www.vt.edu",
    "location": "Blacksburg, Virginia, United States",
}

ABOUT = {
    "facts": [
        ("Degree", "Ph.D. Student (Expected 2029)"),
        ("Study", "Mechanical Engineering"),
        ("University", "Virginia Tech"),
        ("Email", '<a href="mailto:anurishad98@gmail.com">anurishad98@gmail.com</a>'),
        ("City", "Blacksburg, VA, United States"),
    ],
}

# Paragraphs shown at the top of the About section, above the research focus tags.
BIO = [
    "I am a Ph.D. student at the Acoustics and Functional Materials Laboratory, Virginia Tech, advised by "
    "Dr. Zhenhua Tian, researching <strong>acoustically driven membrane devices and microstructures, "
    "acoustic holograms and vortex beams, and acoustic metastructures as physical neural "
    "networks</strong>. I graduated from the University of Moratuwa, Sri Lanka, with a First Class Honours B.Sc. Eng. "
    "as the <strong>top-ranked student</strong> in Mechatronics, and bring experience in embedded systems, industrial "
    "automation, and medical and service robotics, with three first-author IEEE conference papers.",
]

# Research focus tags. They appear as chips in the About section; clicking one scrolls to the research
# projects (RESEARCH and ENGAGEMENTS below) that carry the same tag in their "tags" list.
RESEARCH_TAGS = [
    "Acoustofluidics",
    "Structural dynamics and vibration",
    "Metamaterials and phononic crystals",
    "Acoustic holography and vortex beam simulation",
    "Custom DLP additive manufacturing",
    "Topology optimization",
    "Acoustic wave propagation and scattering",
    "Acoustic measurements",
]

# Hand-written news items that don't belong to any list below: (date "YYYY-MM", html)
NEWS_EXTRA = [
    ("2026-06", "Became Vice President (2026/27) of the Mechanical Engineering Graduate Student Council at Virginia Tech."),
    ("2025-05", "Became Academic &amp; Professional Development Chair (2025/26) of the Mechanical Engineering Graduate Student Council at Virginia Tech."),
]

# --------------------------------------------------------------- education
# logo: a file in assets/img/logos (entries without one show an icon). Dates may be left empty ("").
EDUCATION = [
    {
        "alt": "Virginia Tech",
        "heading": "Doctor of Philosophy (Ph.D.) in Mechanical Engineering",
        "org": ("https://www.vt.edu", "Virginia Polytechnic Institute and State University (Virginia Tech), Blacksburg, VA, USA"),
        "date": "Aug. 2024 – Present (Expected May 2029)",
        "start": "2024-08",
        "text": "Acoustics and Functional Materials Laboratory, Department of Mechanical Engineering. "
                "Cumulative GPA: <strong>3.97/4.0</strong> (after 4 semesters).",
        "courses": ["ME 5554 – Applied Linear Systems", "ME 5724 – Advanced Instrumentation",
                    "ME 5804 – Active Materials &amp; Smart Structures I", "ME 5734 – Advanced Engineering Acoustics",
                    "ME 5794 – Optimization Techniques in Engineering", "ME 5984 – Ultrasound Imaging",
                    "ME 5735G – Advanced Mechatronics", "STAT 5615 – Statistics in Research"],
        "news": [("2024-08", "Started my Ph.D. in Mechanical Engineering at Virginia Tech, joining the Acoustics and Functional Materials Laboratory.")],
        "links": [("https://drive.google.com/file/d/1z9VJaf05g1cP1NLHWrUOru8N4QwQfXqm/view?usp=sharing", "Academic transcript")],
        "links_inline": True,
    },
    {
        "logo": "logos/uom.png", "alt": "University of Moratuwa",
        "heading": "B.Sc. Eng. (Hons.) Mechanical Engineering, specialized in Mechatronics",
        "org": ("https://uom.lk", "University of Moratuwa (UoM), Moratuwa, Sri Lanka"),
        "date": "Oct. 2018 – Jul. 2023",
        "text": "Cumulative GPA: <strong>3.95/4.0</strong> · <strong>Highest-ranking student</strong> in the stream · "
                "First Class Honours · Dean’s List in semesters 2–8.",
        "courses": ["ME 2023 – Manufacturing Engineering I", "ME 2170 – Manufacturing Engineering II",
                    "ME 2080 – Design of Machine Elements", "ME 2280 – Sensors/Actuators and Smart Systems",
                    "ME 4090 – Industrial Automation", "ME 4310 – Micro/Nano Electro Mechanical Systems &amp; Technology"],
        "news": [("2023-07", "Graduated with First Class Honours in Mechanical Engineering (Mechatronics) from the University of Moratuwa, as the highest-ranking student in the stream.")],
        "links": [("https://drive.google.com/file/d/17-o7abdJKFKGa2bbxsXmHfYkxUmU2UtC/view?usp=sharing", "Academic transcript")],
        "links_inline": True,
    },
    {
        "logo": "logos/esoft.png", "alt": "ESOFT Metro Campus",
        "heading": "Pearson Approved Diploma in AutoCAD 2D/3D",
        "org": ("https://esoft.lk", "ESOFT Metro Campus, Sri Lanka"),
        "date": "Nov. 2017 – Jun. 2018",
        "text": "",
        "links": [("https://drive.google.com/file/d/1BydPFj-mUTT5r97xoh-SaKp6g32OPVf2/view?usp=sharing", "Certificate")],
    },
    {
        "logo": "logos/newstead.jpg", "alt": "Newstead Girls’ College",
        "heading": "General Certificate of Education Advanced &amp; Ordinary Levels",
        "org": (None, "Newstead Girls’ College, Negombo, Sri Lanka"),
        # (label, paragraph, paragraph, ...) blocks shown one after another under the heading
        "parts": [
            ("G.C.E. A/L Examination – Dec. 2014 – Aug. 2017",
             "Obtained all <strong>‘A’ (Distinction)</strong> passes in the Physical Science stream (Physics, Mathematics, "
             "Chemistry), qualifying for university entrance. Ranked <strong>71<sup>st</sup> in the Gampaha District</strong> and "
             "<strong>733<sup>rd</sup> island-wide</strong> out of over <strong>32,000 students</strong> in Sri Lanka.",
             "High School Soccer Team Captain (Jan. 2016 – Jan. 2017)."),
            ("G.C.E. O/L Examination – Jan. 2013 – Dec. 2014",
             "Achieved <strong>8 ‘A’ (Distinction)</strong> passes, including Mathematics, Science, and English."),
        ],
    },
]

# Listed at the end of the Education section: (title, issuer, certificate url or None)
CERTIFICATIONS = [
    ("ROS SLAM Navigation Stack and Custom Robot", "Udemy",
     "https://drive.google.com/file/d/1NPBPtp53C5UvAQyYnmwG3bQrtQNNA7F2/view?usp=share_link"),
    ("HMS Foundation Course", "HUAWEI Developers",
     "https://drive.google.com/file/d/17zw7-ebMuWoGhMqJvyRfE1TYdTCk8Wdu/view?usp=sharing"),
]

# ------------------------------------------------------ professional experience
# type: "Part-Time" or "Full-Time" (shown as a badge). start: "YYYY-MM" adds a "Joined ..." news item.
EXPERIENCE = [
    {
        "alt": "Virginia Tech",
        "heading": "Graduate Research Assistant",
        "skills": ["acoustics", "simulation", "cad", "writing"],
        "org": ("https://www.me.vt.edu", "Acoustics and Functional Materials Laboratory, Virginia Tech, Blacksburg, VA, USA"),
        "date": "May – Aug. 2025, Jan. – Aug. 2026 &amp; Dec. 2026 – Present", "type": "Part-Time",
        "points": [
            "Conduct research in <strong>acoustically driven membrane devices and microstructures, acoustic holograms and vortex beams, and acoustic metastructures as physical neural networks</strong> "
            "at the Acoustics and Functional Materials Laboratory, under the supervision of Dr. Zhenhua Tian.",
            "<strong>Hands-on experimental experience</strong> with network analyzers, laser vibrometers, upright and inverted "
            "microscopes, amplifiers, function generators, microphone and hydrophone handling, acoustic wavefield scanning, "
            "cell culture procedures, and high-resolution 3D printing (vat photopolymerization (VPP) and fused filament "
            "fabrication (FFF)).",
            "<strong>COMSOL Multiphysics simulation</strong> of acoustic nondestructive testing (softness recognition, cavity "
            "detection, delamination detection, and viscosity sensing), acoustofluidic micronozzles for liquid ejection, "
            "membrane vibration–induced fluid flow, and topology optimization of metastructures, along with "
            "<strong>MATLAB-based vortex beam simulation</strong>.",
            "Reviewed five manuscripts for Springer Nature <em>Scientific Reports</em> (Impact Factor 4.9).",
            "Maintain laboratory operations, including routine equipment inspections, keeping assigned lab space organized, "
            "and managing updates to the laboratory website.",
        ],
        "tech": ["COMSOL Multiphysics", "MATLAB", "Python", "SOLIDWORKS", "FFT / IFT", "Network analyzer",
                 "Laser Doppler vibrometer", "Upright &amp; inverted microscopes", "Function generator &amp; amplifier",
                 "Microphone &amp; hydrophone handling", "Acoustic wavefield scanning", "Cell culture",
                 "DLP / resin printing (VPP)", "3D printing (FFF)"],
    },
    {
        "alt": "Virginia Tech",
        "heading": "Graduate Teaching Assistant",
        "skills": ["acoustics", "simulation", "embedded"],
        "org": ("https://www.me.vt.edu", "Department of Mechanical Engineering, Virginia Tech, Blacksburg, VA, USA"),
        "date": "Aug. 2024 – May 2025, Aug. – Dec. 2025 &amp; Aug. – Dec. 2026", "type": "Part-Time",
        "points": [
            "Instructed laboratory sessions and graded assignments for <strong>ME 4005: Mechanical Engineering Laboratory</strong> "
            "(Spring 2025) and <strong>ME 2004: Engineering Analysis Using Numerical Methods</strong> (Fall 2025), for 30–40 "
            "undergraduates per section.",
            "Guided students through beam vibration, PID controller development, Wheatstone bridge design, airfoil design and "
            "testing, MATLAB programming, and numerical methods.",
        ],
        "tech": ["MATLAB", "PicoScope", "SOLIDWORKS", "Electronic circuit development"],
    },
    {
        "logo": "logos/uom.png", "alt": "University of Moratuwa",
        "heading": "Lecturer on Contract",
        "skills": ["embedded", "robotics", "simulation", "cad"],
        "org": ("https://uom.lk", "Department of Mechanical Engineering, University of Moratuwa, Sri Lanka"),
        "date": "Nov. 2023 – Jul. 2024", "type": "Full-Time", "start": "2023-11",
        "points": [
            "Conducted lectures, laboratory sessions, and workshops for <strong>ME 2261 – Embedded Systems</strong>, "
            "<strong>ME 4310 – MEMS</strong>, <strong>ME 4090 – Industrial Automation</strong>, and "
            "<strong>ME 3201 – Mechatronic System Design Project</strong>.",
        ],
        "tech": ["SOLIDWORKS", "Ansys Mechanical", "COMSOL Multiphysics", "MATLAB", "Proteus", "LabVIEW"],
    },
    {
        "logo": "logos/uom.png", "alt": "University of Moratuwa",
        "heading": "Graduate Instructor",
        "skills": ["embedded", "robotics", "simulation"],
        "org": ("https://uom.lk", "Department of Mechanical Engineering, University of Moratuwa, Sri Lanka"),
        "date": "Aug. – Oct. 2023", "type": "Full-Time",
        "points": [
            "Conducted laboratory sessions for ME 2261 – Embedded Systems, ME 3241 – Control Systems, ME 4310 – MEMS, "
            "ME 4090 – Industrial Automation, and ME 2250 – Instrumentation System Design.",
        ],
        "tech": ["SOLIDWORKS", "Ansys Mechanical", "COMSOL Multiphysics", "MATLAB", "Proteus", "LabVIEW"],
    },
    {
        "logo": "logos/rad.svg", "alt": "Robotic Assistance Devices",
        "heading": "Embedded Systems Engineer",
        "skills": ["embedded", "robotics"],
        "org": ("https://www.roboticassistancedevices.com", "Robotic Assistance Devices, Remote – Michigan, USA"),
        "date": "Aug. 2023 – Jul. 2024", "type": "Part-Time", "start": "2023-08",
        "points": [
            "Built Qt graphical user interfaces for real-time monitoring and control of autonomous security robots deployed at "
            "commercial sites.",
            "Implemented Fast DDS publish/subscribe communication between embedded controllers and the GUI.",
        ],
        "tech": ["Qt", "QML", "C/C++", "Fast DDS"],
    },
    {
        "logo": "logos/mas.png", "alt": "MAS Holdings",
        "heading": "Trainee Automation Engineer (Undergraduate internship)",
        "skills": ["robotics", "embedded"],
        "org": ("https://www.masholdings.com", "MAS Holdings (MAS Active Linea Intimo), Biyagama Export Processing Zone, Sri Lanka"),
        "date": "Mar. – Aug. 2022", "type": "Full-Time", "start": "2022-03",
        "points": [
            "Led an <strong>RFID garment counting system</strong> (Alien ALR 9650) from proof of concept to factory install, "
            "processing over 5,000 garments per hour, and built a shielded conveyor tunnel to eliminate metallic-yarn interference.",
            "Developed a <strong>PLC-HMI sewing trainee assessment system</strong> (ladder logic, photoelectric sensors) with a "
            "20% efficiency improvement, redesigned a factory-wide IoT fire register, and renovated the Oviklo barcode label system.",
            "Developed HMIs (Samkoon, Kinco) for dye chemical applicators and dip dye machines, configured Vigor PLCs, wired "
            "industrial control circuits, and used Microsoft Power Automate, Power Apps, and Lists.",
        ],
        "tech": ["PLC (Vigor)", "HMI (Samkoon, Kinco)", "RFID", "ESP8266", "Power Apps", "Power Automate", "Microsoft Lists", "Panel wiring"],
    },
]

# ------------------------------------------------------- research experience
# Research projects at the Acoustics and Functional Materials Laboratory, Virginia Tech.
# tags: names from RESEARCH_TAGS. individual: True marks an individual project. These cards have no images.
RESEARCH_LAB = ("Acoustics and Functional Materials Laboratory, Virginia Tech", "Blacksburg, VA, USA")

RESEARCH = [
    {
        "id": "metastructures",
        "skills": ["acoustics", "simulation", "optimization"],
        "title": "Acoustic Metastructures as Physical Neural Networks for Audio Classification",
        "date": "Dec. 2026 – Present", "individual": True,
        "points": [
            "Design a topology-optimized metastructure using the MMA algorithm to spatially separate a discrete number of audio frequencies.",
            "Develop a COMSOL–MATLAB reservoir computing pipeline that classifies 3,000 recordings using ridge regression, "
            "improving accuracy from 27% (without the structure) to 81% (with the optimized structure), with further "
            "improvements underway.",
        ],
        "tech": ["COMSOL Multiphysics", "MATLAB", "MMA optimization", "Ridge regression"],
        "tags": ["Metamaterials and phononic crystals", "Topology optimization", "Acoustic wave propagation and scattering"],
    },
    {
        "id": "biomaterial-microstructures",
        "skills": ["acoustics", "cad", "simulation"],
        "title": "Control of Biomaterial-Based Microstructures Using Ultrasound Actuation",
        "date": "Jan. 2026 – Present", "individual": True,
        "points": [
            "Convert an upright microscope into a custom DLP 3D printer to fabricate ultrasound-driven microstructures from "
            "biocompatible materials, targeting a minimum feature size of 10 µm.",
            "Optimize microrobot geometries in COMSOL to enhance acoustic radiation forces through asymmetric wave scattering, "
            "targeting a twofold increase in propulsion force over conventional geometries.",
        ],
        "tech": ["DLP 3D printing", "COMSOL Multiphysics", "SOLIDWORKS", "MATLAB"],
        "tags": ["Custom DLP additive manufacturing", "Acoustofluidics", "Acoustic wave propagation and scattering"],
    },
    {
        "id": "membrane-vibration",
        "skills": ["acoustics", "simulation", "cad"],
        "title": "Acoustically Driven Membrane Vibration Systems for Bio-Sample and Particle Manipulation",
        "date": "Aug. 2024 – May 2026", "individual": True,
        "points": [
            "Characterize membrane vibration and resonance frequencies using a laser vibrometer and COMSOL simulations.",
            "Tune the first vibration mode to generate fluid flows (CFD simulation) for object manipulation and mini-robot propulsion.",
        ],
        "tech": ["Laser vibrometer", "COMSOL Multiphysics", "CFD", "SOLIDWORKS", "FFT / IFT"],
        "tags": ["Acoustofluidics", "Structural dynamics and vibration", "Acoustic measurements"],
    },
    {
        "id": "vortex-beams",
        "skills": ["acoustics", "simulation"],
        "title": "Modeling and Simulation of Tilted Dual Acoustic Vortex Beam Interaction",
        "date": "Dec. 2025 – Mar. 2026", "individual": True,
        "points": [
            "Investigate vortex interactions in MATLAB to generate stable 3D particle trapping regions.",
            "Achieve a tunable 3D trapping region from approx. 5 × 4 × 5 mm³ to 12 × 8 × 12 mm³ by controlling the "
            "topological charge and lens angle.",
        ],
        "tech": ["MATLAB", "Acoustic vortex beams"],
        "tags": ["Acoustic holography and vortex beam simulation", "Acoustic wave propagation and scattering"],
    },
]

# Research engagements: conference presentations and poster competitions
ENGAGEMENTS = [
    {
        "id": "asa-2026",
        "skills": ["acoustics", "simulation"],
        "title": "Acoustical Society of America, North Carolina Chapter – Student Poster Competition",
        "meta": "ASA North Carolina Chapter · Nov. 2026",
        "description": [
            "<strong>General Acoustics</strong> award for the poster <em>“Tunable Valley Topological Phononic Crystals "
            "for Frequency-Selective Acoustic Wave Manipulation and Noise Mitigation”</em> (A. Dunuwila, Z. Tian).",
            "The work demonstrates reconfigurable acoustic wave routing, frequency separation, and selective noise filtering in "
            "valley topological phononic crystals without changing the fabricated geometry.",
        ],
        "tags": ["Metamaterials and phononic crystals", "Acoustic wave propagation and scattering"],
        "images": [("engagements/asa-2026-poster.jpg", "Presenting the phononic crystal poster at the ASA NC Chapter competition"),
                   ("engagements/asa-2026-news.png", "ASA North Carolina Chapter announcement of the poster competition winners")],
    },
    {
        "id": "icra-2024",
        "skills": ["robotics", "embedded"],
        "title": "IEEE International Conference on Robotics and Automation (ICRA 2024)",
        "meta": "Yokohama, Japan · May 2024",
        "description": [
            "Presented <em>“ARIS 1.0: An Autonomous Multitasking Medical Service Robot for Hospital Environments”</em>, a robot "
            "that supports ward rounds with ROS-based semi-autonomous navigation, a novel 3-DOF neck mechanism, Sinhala voice "
            "interaction, telepresence, and web-based vital sign monitoring.",
            "Attended technical sessions and the ICRA Expo, connecting with robotics researchers and industry professionals worldwide.",
        ],
        "images": [("engagements/icra-2024.jpg", "At the ICRA 2024 welcome stand in Yokohama")],
    },
    {
        "id": "mercon-2023",
        "skills": ["cad", "robotics"],
        "title": "Moratuwa Engineering Research Conference (MERCon 2023)",
        "meta": "IEEE · Moratuwa, Sri Lanka · Nov. 2023",
        "description": [
            "Presented <em>“Utilization of Fibreglass Moulding Process for Fabricating Outer Appearance of Humanoid Robots”</em>, "
            "a methodology spanning 3D modelling, reference structure assembly, and mould fabrication for lightweight, durable "
            "robot shells with complex geometries and reusable moulds for small-scale and mass production.",
        ],
        "images": [("engagements/mercon-2023.jpg", "At MERCon 2023")],
    },
    {
        "id": "iecon-2023",
        "skills": ["simulation"],
        "title": "49th Annual Conference of the IEEE Industrial Electronics Society (IECON 2023)",
        "meta": "Marina Bay Sands Expo and Convention Centre, Singapore · Oct. 16–19, 2023",
        "description": [
            "Presented <em>“Design and Simulation of a Novel MEMS-based Microfluidic Lab-on-a-Chip Device for Dengue Virus "
            "Detection”</em>, integrating electroosmotic flow, micromixing, dielectrophoretic separation, and fluorescence "
            "detection, evaluated in COMSOL Multiphysics with L-Edit fabrication masks.",
            "My first conference paper and first international conference, representing the Department of Mechanical "
            "Engineering, University of Moratuwa.",
        ],
        "images": [("engagements/iecon-2023.jpg", "At IECON 2023 in Singapore")],
    },
]

# ------------------------------------------------------------- publications
# Publications come from Google Scholar (data/scholar.json). Entries here add or correct details for a
# Scholar item whose title starts with "match" (case-insensitive): full author names, venue, links, month.
# A paper that is on Scholar but not here still appears, with Scholar's own details; an entry here that is
# not (yet) on Scholar appears too, as long as it has a title and a venue.
# kind: "journal", "conference" or "preprint".
PUBLICATION_DETAILS = [
    {
        "match": "Texture-driven fringe pattern evaluation",
        "skills": ["acoustics", "optimization"],
        "kind": "journal",
        "title": "Texture-Driven Fringe Pattern Evaluation in Shearography Based on Gray-Level Co-Occurrence Matrices",
        "authors": "S. Zhou, H. Liu, S. Zhao, Y. Du, Z. Wang, A. Moomaw, A.P. Dunuwila, L. Zhao",
        "venue": "Measurement Science and Technology, vol. 37, no. 8",
        "short": "Measurement Science and Technology",
        "on": "2026",
    },
    {
        "match": "Numerical study of acoustic effects on droplets",
        "skills": ["acoustics", "simulation"],
        "kind": "conference",
        "title": "Numerical Study of Acoustic Effects on Droplets with Different Diameters",
        "authors": "Z. Wang, C. Qiu, L. Bo, J. Li, T. Li, B. Cai, Y. Du, W. Zhang, A. Moomaw, A.P. Dunuwila, et al.",
        "venue": "Nondestructive Characterization and Monitoring of Advanced Materials",
        "short": "Nondestructive Characterization and Monitoring of Advanced Materials",
        "on": "2026",
    },
    {
        "match": "ARIS 1.0",
        "skills": ["robotics", "embedded"],
        "kind": "conference",
        "title": "ARIS 1.0: An Autonomous Multitasking Medical Service Robot for Hospital Environments",
        "authors": "D. Dunuwila, W. Gunawardhana, M. Basnayake, Y.W.R. Amarasinghe, A.G.B.P. Jayasekara, "
                   "H.A.G.C. Premachandra, U-X. Tan, H. Tamura",
        "venue": "IEEE International Conference on Robotics and Automation (ICRA)",
        "short": "IEEE ICRA",
        "place": "Yokohama, Japan",
        "on": "2024-05",
        "links": [("https://ieeexplore.ieee.org/document/10610423", "IEEE Xplore")],
    },
    {
        "match": "Utilization of Fibreglass Moulding Process",
        "skills": ["cad", "robotics"],
        "kind": "conference",
        "title": "Utilization of Fibreglass Moulding Process for Fabricating Outer Appearance of Humanoid Robots",
        "authors": "D. Dunuwila, W. Gunawardhana, M. Basnayake, Y.W.R. Amarasinghe, H.A.G.C. Premachandra",
        "venue": "Moratuwa Engineering Research Conference (MERCon)",
        "short": "IEEE MERCon",
        "place": "Moratuwa, Sri Lanka",
        "on": "2023-11",
        "links": [("https://ieeexplore.ieee.org/abstract/document/10355521", "IEEE Xplore")],
    },
    {
        "match": "Design and Simulation of a Novel MEMS",
        "skills": ["simulation"],
        "kind": "conference",
        "title": "Design and Simulation of a Novel MEMS Based Microfluidic Lab-on-a-Chip Device for Dengue Virus Detection",
        "authors": "D. Dunuwila, Y.W.R. Amarasinghe, W. Jayathilaka",
        "venue": "IECON 2023 – 49th Annual Conference of the IEEE Industrial Electronics Society",
        "short": "IEEE IECON",
        "place": "Singapore",
        "on": "2023-10",
        "links": [("https://ieeexplore.ieee.org/abstract/document/10312117", "IEEE Xplore")],
    },
]

# Name variants that get highlighted in author lists
MY_NAMES = ["A.P. Dunuwila", "AP Dunuwila", "A. Dunuwila", "A Dunuwila", "D. Dunuwila", "D Dunuwila"]

POSTERS = [
    {
        "authors": "A. Dunuwila, Z. Tian",
        "title": "Tunable Valley Topological Phononic Crystals for Frequency-Selective Acoustic Wave Manipulation and Noise Mitigation",
        "skills": ["acoustics", "simulation"],
        "where": "Acoustical Society of America, North Carolina Chapter – Student Poster Competition, Nov. 2026",
        "note": "<strong>General Acoustics award.</strong>",
    },
    {
        "authors": "D. Dunuwila, W. Gunawardhana, M. Basnayake, Y.W.R. Amarasinghe, A.G.B.P. Jayasekara, "
                   "H.A.G.C. Premachandra, U-X. Tan, H. Tamura",
        "title": "ARIS 1.0: An Autonomous Multitasking Medical Service Robot for Hospital Environments",
        "skills": ["robotics", "embedded"],
        "where": "IEEE International Conference on Robotics and Automation (ICRA 2024) – Poster Session, Yokohama, Japan, May 2024",
    },
]

# ---------------------------------------------------------------- portfolio
# Filter buttons: (filter key, label). Each item names one filter key.
PORTFOLIO_FILTERS = [
    ("acoustics", "Acoustics &amp; Simulation"),
    ("robotics", "Robotics &amp; Controls"),
    ("automation", "Automation &amp; IoT"),
    ("healthcare", "Healthcare &amp; Sustainability"),
]

PORTFOLIO = [
    {
        "title": "Multitasking Medical Service Robot (ARIS 1.0)",
        "skills": ["robotics", "embedded", "cad"],
        "short": "Semi-autonomous hospital robot with ROS navigation and telepresence",
        "filter": "robotics", "image": "portfolio/aris-medical-robot.jpg", "date": "Jul. 2022 – Jul. 2023",
        "description": "Engineered a <strong>semi-autonomous three-wheeled omnidirectional robot</strong> with <strong>ROS-based "
                       "navigation</strong> (±30 cm accuracy), <strong>Jitsi-based telepresence</strong>, and <strong>Sinhala-language "
                       "interaction powered by OpenAI</strong>, enabling virtual ward rounds and remote patient monitoring in "
                       "hospital environments. Published at IEEE ICRA 2024.",
        "links": [("https://youtu.be/hX8YykAXJUI", "Video"), ("https://github.com/Anurisha-Dunuwila/ARIS-Navigation", "Source code"),
                  ("https://ieeexplore.ieee.org/document/10610423", "Publication")],
    },
    {
        "title": "Vision-based 4 DOF SCARA Robot for Screw Operations",
        "skills": ["robotics", "cad", "embedded"],
        "short": "Vision-guided robotic arm for automated screw operations",
        "filter": "robotics", "image": "portfolio/scara-robot.jpg", "date": "Jul. 2021 – Jul. 2023",
        "description": "Designed a <strong>4 DOF SCARA robot</strong> (17 cm radial annular effective workspace) with "
                       "<strong>vision-based (YOLOv4) screw detection</strong> (88% accuracy) to locate screw heads and perform "
                       "screw loosening operations, compatible up to Metric class 4.8 Phillips head M5 screws. Performed forward "
                       "and inverse kinematics, dynamics, and control system design <strong>(Disturbance Observer)</strong> with "
                       "machine learning.",
        "links": [("https://youtu.be/ghEVJmXheUc", "Video"), ("https://github.com/Anurisha-Dunuwila/SCARA-Robot", "Source code")],
    },
    {
        "title": "Simulation of a Novel Microfluidic Lab-on-a-Chip Device for Dengue Virus Detection",
        "skills": ["simulation"],
        "short": "MEMS microfluidic chip for dengue virus detection",
        "filter": "healthcare", "image": "portfolio/microfluidic-lab-chip.png", "date": "Nov. 2022 – Mar. 2023",
        "description": "Designed a MEMS-based lab-on-a-chip device (8×4×2 mm³) with integrated sections for insertion (125 µm/s), "
                       "mixing (250 µm/s), viral separation (1000 µm/s), and detection using <strong>electroosmotic, "
                       "dielectrophoretic, and fluorescence techniques</strong>, validated through <strong>COMSOL "
                       "Multiphysics</strong> simulations.",
        "links": [("https://ieeexplore.ieee.org/abstract/document/10312117", "Publication")],
    },
    {
        "title": "Gradient-Based Optimization of Acoustic Holograms for Wavefront Control",
        "skills": ["acoustics", "optimization"],
        "short": "Optimization algorithms for acoustic wavefront control",
        "filter": "acoustics", "image": "portfolio/acoustic-holograms.jpg", "date": "Jan. – Dec. 2025",
        "description": "Programmed <strong>Steepest Descent (SD)</strong> and <strong>Sequential Quadratic Programming (SQP)</strong> "
                       "algorithms for hologram optimization using the <strong>Angular Spectrum Method (ASM)</strong>, extending "
                       "the project toward wave propagation on curved surfaces. SD consistently achieves approximately 99.5–99.8% "
                       "loss reduction compared to Iterative ASM across image samples, with 25–46% faster convergence in most cases.",
        "links": [("https://github.com/Anurisha-Dunuwila/acoustic-hologram-optimization", "Source code")],
    },
    {
        "title": "Modeling and Simulation of Tilted Dual Acoustic Vortex Beam Interaction",
        "skills": ["acoustics", "simulation"],
        "tech": ["MATLAB", "Acoustic vortex beams", "Wave propagation theories", "3D particle trapping"],
        "short": "Tunable 3D acoustic particle trapping with tilted vortex beams",
        "filter": "acoustics", "image": "portfolio/tilted_acoustic-vortex.png", "date": "Dec. 2025 – Mar. 2026",
        "description": "Investigated vortex interactions using <strong>MATLAB</strong> to generate stable "
                       "<strong>3D particle trapping regions</strong>. Achieved a tunable 3D trapping region from approx. "
                       "5 × 4 × 5 mm³ to 12 × 8 × 12 mm³ by controlling the <strong>topological charge</strong> and "
                       "<strong>lens angle</strong>.",
    },
    {
        "title": "Rocket Control System Modeling and Simulation",
        "skills": ["optimization", "simulation"],
        "short": "State-space control design for 2D rocket trajectory tracking",
        "filter": "robotics", "image": "portfolio/rocket-control-system.jpg", "date": "Aug. – Dec. 2024",
        "description": "Coded and implemented a <strong>state-space representation</strong> for a 2D rocket, including "
                       "<strong>open-loop and closed-loop response, full-state feedback, a Luenberger observer, and an LQI "
                       "compensator</strong> to achieve trajectory tracking under control constraints. Analyzed eigenvalues, "
                       "damping, and settling time, visualizing responses through custom-built animation tools.",
        "links": [("https://github.com/Anurisha-Dunuwila/rocket-landing-lqi-observer-control", "Source code")],
    },
    {
        "title": "SCADA System for Temperature Control in Industrial Applications",
        "skills": ["embedded", "robotics"],
        "short": "Real-time industrial temperature monitoring and fan control",
        "filter": "automation", "image": "portfolio/scada-temperature-control.jpg", "date": "Nov. 2022 – Mar. 2023",
        "description": "Contributed to standalone application and web application development for real-time fan control via "
                       "temperature monitoring, using <strong>MQTT, Python, and Node-RED</strong> to synchronize software with hardware.",
        "links": [("https://youtu.be/_wwozz6VDhI", "Video")],
    },
    {
        "title": "Design and Development of a Cost-Effective Needle Burner for Healthcare Sector",
        "skills": ["cad", "simulation"],
        "short": "Cost-effective medical needle disposal device",
        "filter": "healthcare", "image": "portfolio/needle-burner.jpg", "date": "Nov. 2020 – Jul. 2021",
        "description": "Designed and fabricated a cost-effective needle burner as an alternative to conventional hypodermic needle "
                       "disposal methods (suitable for 14G–27G needles), featuring an incineration port and hub cutter. "
                       "<strong>COMSOL Multiphysics</strong> was used to simulate the incineration process, with <strong>SOLIDWORKS, "
                       "3Ds Max, and Proteus</strong> supporting the design stage, and <strong>laser cutting, sheet bending, "
                       "drilling, and grinding</strong> used for fabrication.",
        "links": [("https://youtu.be/dk7iTPcHHfw", "Video")],
    },
    {
        "title": "IoT-Based Touchless Elevator Control",
        "skills": ["embedded"],
        "short": "Touchless, QR-based elevator control system",
        "filter": "automation", "image": "portfolio/iot-touchless-elevator.jpg", "date": "Aug. – Dec. 2020",
        "description": "Prototyped a touchless elevator system and implemented Arduino code for both manual and mobile app-based "
                       "control, using a QR-code-based floor selection and <strong>MQTT</strong> over Wi-Fi to relay commands to "
                       "<strong>NodeMCU and Arduino boards</strong>, minimizing surface contact and germ spread.",
        "links": [("https://youtu.be/f_VLpxe9CUQ", "Video")],
    },
    {
        "title": "Designing a Maze Solving and Obstacle Avoiding Robot Using Image Processing",
        "skills": ["robotics", "simulation"],
        "short": "Autonomous maze-solving and obstacle-avoiding robot",
        "filter": "robotics", "image": "portfolio/maze-solving-robot.jpg", "date": "Sep. – Nov. 2020",
        "description": "Built a robot with camera, receiver, and ultrasonic sensors for <strong>object detection and autonomous "
                       "navigation</strong>, using image processing for maze solving and obstacle avoidance (C++, Webots).",
        "links": [("https://youtu.be/A8ih35u7TyI", "Video")],
    },
    {
        "title": "Sustainable Biomedical Waste Management System during COVID-19",
        "skills": ["cad"],
        "short": "Low-cost PPE recycling and decontamination system",
        "filter": "healthcare", "image": "portfolio/biomedical-waste-management.jpg", "date": "Mar. – Aug. 2020",
        "description": "Designed a novel low-cost PPE recycling system integrating <strong>a disinfection chamber, UV treatment "
                       "tunnel, and shredder</strong>, capable of processing 3–6 kg per cycle with a cycle time of 40–60 minutes "
                       "(approximately 72–144 kg/day) while reducing incineration-related toxic emissions.",
        "links": [("https://www.youtube.com/watch?v=RFA1klnMyoo", "Video")],
    },
    {
        "title": "Fabrication of a Conveyor Belt with Object Sorting &amp; Counting Feature",
        "skills": ["robotics", "embedded"],
        "short": "Automated vegetable sorting via image recognition",
        "filter": "automation", "image": "portfolio/conveyor-belt-sorting.jpg", "date": "Oct. 2019 – Mar. 2020",
        "description": "Developed an automated conveyor belt (~5 cm/s belt velocity, 8 s detection time, ~150 items/hour sorting "
                       "capacity) that sorts vegetables using an image recognition model trained with <strong>Microsoft Azure "
                       "Cognitive Services</strong>, controlled via <strong>Raspberry Pi</strong> with ultrasonic and proximity "
                       "sensors, a servo, and a linear actuator.",
        "links": [("https://www.linkedin.com/posts/anurisha-dunuwila_mechatronics-mechanicalabrengineering-uom-activity-6696737557402779648-U3EC", "Video")],
    },
    {
        "title": "Implementation of a Controller Area Network (CAN) for an E-Racing Car",
        "skills": ["embedded"],
        "short": "Real-time battery and motor telemetry over CAN",
        "filter": "automation", "image": "portfolio/CAN.jpeg", "date": "Dec. 2022 – Mar. 2023",
        "description": "Developed a <strong>CAN network</strong> to extract real-time temperature, voltage, and current data from "
                       "the battery and motor of Team FalconE Racing’s electric racing car, using a <strong>Raspberry Pi</strong>, "
                       "an <strong>Orion BMS</strong>, and a <strong>Bamocar D3</strong> motor controller (Java).",
    },
    {
        "title": "Customized Kalman Filter for an E-Racing Car",
        "skills": ["embedded", "optimization"],
        "short": "Accurate pitch and roll estimation from an IMU",
        "filter": "robotics", "image": "portfolio/kalman.png", "date": "Jul. – Sep. 2021",
        "description": "Developed a <strong>Kalman filter</strong> to obtain accurate pitch and roll values from an "
                       "<strong>MPU 9250</strong> accelerometer in Team FalconE Racing’s electric racing car, implemented in "
                       "<strong>C++ on Arduino</strong>.",
    },
]

# ------------------------------------------------------------------- awards
# icon: a Bootstrap icon name. on: "YYYY-MM" adds a news item. images: shown as a stack; click to view all.
AWARDS = [
    {
        "title": "General Acoustics – ASA North Carolina Chapter Student Poster Competition",
        "orgs": [("logos/asa.png", "Acoustical Society of America")],
        "meta": "Acoustical Society of America, North Carolina Chapter · Nov. 2026",
        "on": "2026-11",
        "news": [("2026-11", "Won the <strong>General Acoustics</strong> award at the ASA North Carolina Chapter Student Poster Competition for <em>Tunable Valley Topological Phononic Crystals for Frequency-Selective Acoustic Wave Manipulation and Noise Mitigation</em>.")],
        "description": "Awarded for the poster <em>“Tunable Valley Topological Phononic Crystals for Frequency-Selective Acoustic "
                       "Wave Manipulation and Noise Mitigation”</em> (A. Dunuwila, Z. Tian).",
        "images": [("engagements/asa-2026-news.png", "ASA North Carolina Chapter announcement of the poster competition winners")],
        "links": [("https://lnkd.in/p/eGmyYzPB", "LinkedIn post")],
    },
    {
        "title": "Mobil Award for the Best Mechanical Engineering Final Year Project 2021/2022",
        "orgs": [("logos/uom.png", "University of Moratuwa"), ("logos/mobil.svg", "Mobil")],
        "meta": "University of Moratuwa &amp; McLarens Lubricants Ltd · Oct. 2024",
        "on": "2024-10",
        "news": [("2024-10", "Received the Mobil Award for the Best Mechanical Engineering Final Year Project at the University of Moratuwa.")],
        "description": "Awarded to the group of Mechanical Engineering students who obtained the highest average marks collectively, "
                       "with each student in the group obtaining a grade of “A-” or above for the module ME 4202 – Design/Research Project.",
        "images": [("awards/mobil-award.png", "Mobil Award listing in the University of Moratuwa awardees list")],
        "links": [("https://uom.lk/pdf/List-of-Awardees-Award-Ceremony-2024-UoM.pdf", "List of Awardees (UoM, 2024)")],
    },
    {
        "title": "First Place – IMechE SL Group Chairman’s Award for the Project with Best Entrepreneurship Potential 2023",
        "orgs": [("logos/imeche.png", "Institution of Mechanical Engineers")],
        "meta": "Institution of Mechanical Engineers, Sri Lanka Group · Dec. 2023",
        "on": "2023-12",
        "news": [("2023-12", "Won the IMechE SL Group Chairman’s Award for the project with the best entrepreneurship potential.")],
        "description": "Awarded for the final year undergraduate research project: Design and Development of a Multitasking "
                       "Medical Service Robot for Hospital Environment.",
        "images": [("awards/imeche-entrepreneurship-1.jpg", "Team with the ARIS 1.0 robot and IMechE award certificates"),
                   ("awards/imeche-entrepreneurship-2.png", "IMechE Sri Lanka announcement of the Chairman’s Award winners")],
        "links": [("https://drive.google.com/file/d/1z8D-gfrIVMsGkmIMQQQmsk2Thm9tnCkt/view?usp=sharing", "Certificate")],
    },
    {
        "title": "Second Place at Formula Bharat 2022 – Class 1 – Electric Category",
        "orgs": [("logos/formula-bharat-mark.png", "Formula Bharat")],
        "meta": "Formula Bharat 2022/23, Class 01 – Electric Category · Oct. 2022",
        "on": "2022-10",
        "description": "Won second place in the overall competition, including second place in both the Business Plan Presentation "
                       "Event and the Concepts &amp; Goals Management Event, as part of FalconE Racing.",
        "images": [("awards/formula-bharat-1.jpg", "Formula Bharat 2022 overall runners-up announcement"),
                   ("awards/formula-bharat-2.jpg", "Team FalconE Racing members"),
                   ("awards/formula-bharat-3.jpg", "Formula Bharat certificate of participation")],
        "links": [("https://drive.google.com/file/d/17M_dzm9cCHnwQqg-IB_umJpDzOLjXKRV/view?usp=sharing", "Certificate")],
    },
    {
        "title": "Excellent Student Award – Huawei AppsUP, Asia Pacific Region",
        "orgs": [("logos/huawei-mark.svg", "Huawei")],
        "meta": "Huawei Global · Oct. 2021", "icon": "award",
        "on": "2021-10",
        "description": "Recognized as an Excellent Student in the Asia Pacific region of Huawei’s AppsUP 2021 developer competition "
                       "for the app <strong>SmartReader</strong> (Team Compadres).",
        "images": [("awards/huawei-appsup.jpg", "Huawei AppsUP 2021 APAC Excellent Student Award certificate")],
        "links": [("https://drive.google.com/file/d/1NY4mmwEU6P-xPSS1mhD2i19HmoQDNEiw/view?usp=sharing", "Certificate")],
    },
    {
        "title": "Merit Award – All-Island Health Innovation Award 2020",
        "orgs": [("logos/slma.png", "Sri Lanka Medical Association")],
        "meta": "Sri Lanka Medical Association · Jul. 2020", "icon": "award",
        "on": "2020-07",
        "description": "Won an all-island merit award in the university category for designing a sustainable Biomedical Waste "
                       "Management System; presented at the 133rd International Medical Congress.",
        "images": [("awards/slma-health-innovation.jpg", "Presenting at the SLMA 133rd Anniversary International Medical Congress")],
        "links": [("https://www.linkedin.com/posts/anurisha-dunuwila_innovation-award-133rd-international-medical-activity-6708716904120504320-9Smw", "LinkedIn post")],
    },
    {
        "title": "Participation – International Asteroid Search Campaign",
        "orgs": [("logos/iasc.png", "International Astronomical Search Collaboration")],
        "meta": "International Astronomical Search Collaboration, with NASA · Jun. 2020", "icon": "stars",
        "on": "2020-06", "news": False,
        "description": "Involved in recognizing near-Earth objects and main-belt asteroids by participating in the analysis of "
                       "images from Pan-STARRS, as part of SEDS Mora.",
        "images": [("awards/iasc-asteroid-search.jpg", "International Astronomical Search Collaboration certificate")],
        "links": [("https://drive.google.com/file/d/1FTzIM0z94Kte7-eOQ0a5zSF611cmHFDb/view?usp=share_link", "Certificate")],
    },
    {
        "title": "7th Place – The Design Competition to Fight COVID-19",
        "orgs": [("logos/imeche.png", "Institution of Mechanical Engineers")],
        "meta": "Institution of Mechanical Engineers, Sri Lanka Group · May 2020",
        "on": "2020-05",
        "description": "Won 7th place for the design of a Sustainable Bio-Medical Waste Management System.",
        "images": [("awards/imeche-covid19-design.jpg", "IMechE Design Competition to Fight COVID-19 award ceremony")],
        "links": [("https://www.linkedin.com/posts/anurisha-dunuwila_sustainableabrbiomedicalabrwasteabrmanagementabrsystem-activity-6690176037936087040-GwV2", "LinkedIn post")],
    },
    {
        "title": "Top 20 Innovative Ideas – InnovMind IDEATHON",
        "orgs": [("logos/ieee.svg", "IEEE")],
        "meta": "IEEE Industry Applications Society of SLTC · Mar. 2020", "icon": "lightbulb",
        "on": "2020-03",
        "description": "Awarded for an IoT-based Touchless Elevator System, developed at the University of Moratuwa.",
        "images": [("awards/innovmind-ideathon-1.jpg", "Team Momentum announcement, InnovMind IDEATHON (transport track)"),
                   ("awards/innovmind-ideathon-2.jpg", "InnovMind IDEATHON certificate of excellence")],
        "links": [("https://drive.google.com/file/d/1dCOLsUYUsJMPc6RV45C-Qn58jN1PfT7A/view?usp=share_link", "Certificate")],
    },
    {
        "title": "First Runner-Up – Tracking Device Design Competition",
        "orgs": [("logos/seds-mora.jpg", "SEDS Mora"), ("logos/accimt.png", "Arthur C. Clarke Institute for Modern Technologies")],
        "meta": "SEDS Mora, with Arthur C. Clarke Institute, Sri Lanka · Sep. 2019",
        "on": "2019-09",
        "description": "Designed and fabricated a device to calculate the distance, altitude, and maximum speed of a water rocket in real time.",
        "images": [("awards/tracking-device-design.jpg", "Tracking Device Design Competition certificate")],
        "links": [("https://drive.google.com/file/d/1Gf2FhTe97RcDFBgRxy9C-Ps7fJAcJHfW/view?usp=share_link", "Certificate")],
    },
    {
        "title": "Dean’s List – Semesters 2 through 8",
        "orgs": [("logos/uom.png", "University of Moratuwa")],
        "meta": "University of Moratuwa, Undergraduate Studies · Oct. 2018 – Jul. 2023", "icon": "mortarboard",
        "description": "Recognized on the Dean’s List across seven consecutive semesters of undergraduate study for sustained "
                       "academic excellence.",
        "images": [("awards/uom-graduation.jpg", "Receiving the degree at the University of Moratuwa graduation ceremony")],
    },
]

# ------------------------------------------------------------- volunteering
# Each entry: title, org, date, optional logo (assets/img/logos), description, photos [(path, caption)].
# "events" lists sessions within a role, each with its own photos. Entries without photos show text only.
# Several photos on one entry are shown side by side at one shared height.
VOLUNTEERING = [
    {
        "title": "Vice President (2026/27) – Mechanical Engineering Graduate Student Council (MEGSC)",
        "soft_skills": ["Leadership", "Decision making", "Communication"],
        "org": "Virginia Tech", "date": "Jun. 2026 – Present",
        "logo": "logos/megsc.png", "alt": "Mechanical Engineering Graduate Student Council",
    },
    {
        "title": "Academic &amp; Professional Development Chair (2025/26) – Mechanical Engineering Graduate Student Council (MEGSC)",
        "soft_skills": ["Leadership", "Communication", "Time management"],
        "org": "Virginia Tech", "date": "May 2025 – May 2026",
        "logo": "logos/megsc.png", "alt": "Mechanical Engineering Graduate Student Council",
        "description": "Organized seminars, workshops, and events to support the professional development of graduate students.",
    },
    {
        "title": "Volunteer – WeLEAP Aerospace Global",
        "soft_skills": ["Communication", "Cross-functional teamwork"],
        "org": "Mentorship and STEM community", "date": "May 2025 – Present",
        "logo": "logos/weleap.png", "alt": "WeLEAP Aerospace-Global",
        "joined": True,  # same role as the entry above: no divider line between them
        "description": "Hosted these sessions, run jointly by WeLEAP Aerospace-Global and the Virginia Tech MEGSC, as the MEGSC "
                       "Academic &amp; Professional Development Chair (2025/26).",
        "events": [
            {
                "title": "Session Host – Research &amp; Beyond: Data-Driven Design of Materials and Experiments",
                "meta": "Virginia Tech MEGSC &times; WeLEAP Aerospace-Global · Goodwin Hall · Sep. 10, 2025",
                "description": "Hosted a session with Dr. Maitreyee Sharma Priyadarshini (Assistant Professor, Aerospace and Ocean "
                               "Engineering, Virginia Tech) on machine learning, Bayesian optimization, and closed-loop experimental "
                               "design for materials discovery, along with insights into building an academic career.",
                "photos": [("volunteering/weleap-research-and-beyond.png", "Research &amp; Beyond event flyer")],
            },
            {
                "title": "Co-Host – Women Who Respond: Inside the World of Environmental Disaster Leadership",
                "meta": "Virginia Tech MEGSC &times; WeLEAP Aerospace-Global · Goodwin Hall · Jul. 9, 2025",
                "description": "Co-hosted, with Diksha Aggarwal, a live conversation with the emergency response team of the Virginia "
                               "Department of Environmental Quality on real-world disaster response, interdisciplinary collaboration, "
                               "and careers at the intersection of science and public service.",
                "photos": [("volunteering/weleap-women-who-respond.png", "Women Who Respond event flyer")],
            },
        ],
    },
    {
        "title": "Final Year Batch Representative – Mechatronics Systems Engineering Stream",
        "soft_skills": ["Leadership", "Communication", "Decision making"],
        "org": "University of Moratuwa", "date": "Sep. 2022 – Jul. 2023",
        "logo": "logos/uom.png", "alt": "University of Moratuwa",
    },
    {
        "title": "Member of the Electronic Subsystem – Team FalconE Racing",
        "soft_skills": ["Cross-functional teamwork", "Engineering analysis", "Attention to detail"],
        "tech": ["Lithium-ion &amp; BMS", "CAN", "C/C++", "Arduino", "Raspberry Pi"],
        "org": "University of Moratuwa", "date": "Mar. 2021 – Mar. 2023",
        "logo": "logos/uom.png", "alt": "University of Moratuwa",
        "description": "Contributed to a 72s12p lithium-ion battery pack design (259.2 V, 240 A), battery management system (BMS) "
                       "integration, CAN communication for real-time telemetry, and Kalman filtering for accelerometer data.",
        "photos": [("volunteering/falcone-racing.jpeg", "With the Team FalconE Racing electric car")],
    },
    {
        "title": "Volunteer Instructor – Arduino Workshop for High School Students",
        "tech": ["Arduino", "C/C++"],
        "soft_skills": ["Communication", "Adaptability"],
        "org": "Central College, Bandarawela, Sri Lanka", "date": "Mar. 2021",
    },
    {
        "title": "Committee Member – Students for the Exploration and Development of Space (SEDS)",
        "soft_skills": ["Cross-functional teamwork", "Time management", "Adaptability"],
        "org": "University of Moratuwa", "date": "Aug. 2020 – Aug. 2021",
        "logo": "logos/seds-mora.jpg", "alt": "SEDS Mora",
        "description": "Panelist for Infinity sessions, video editor for the Astral Femme event, and organizer of the SEDS Decrypt "
                       "and Astro Quiz competitions.",
        "photos": [
            ("volunteering/seds-mora-1.jpeg", "20/21 SEDS Mora committee"),
            ("volunteering/seds-mora-2.jpeg", "Astral Femme team"),
            ("volunteering/seds-mora-3.jpeg", "Infinity discussion series: What is ISS?"),
            ("volunteering/seds-mora-4.jpeg", "Infinity discussion series: From Firecracker to Starship"),
        ],
    },
    {
        "title": "Volunteer Instructor – Mathematics Seminar for High School Students",
        "soft_skills": ["Communication", "Adaptability"],
        "org": "Central College, Kotadeniyawa, Sri Lanka", "date": "Aug. 2019",
    },
    {
        "title": "High School Soccer Team Captain",
        "soft_skills": ["Leadership", "Decision making", "Prioritization"],
        "org": "Newstead Girls’ College, Negombo, Sri Lanka", "date": "Jan. 2016 – Jan. 2017",
        "logo": "logos/newstead.jpg", "alt": "Newstead Girls’ College",
    },
]

# ------------------------------------------------------------------ contact
# The closing block of the page: name, email and location, then round buttons for these PROFILE_LINKS labels.
CONTACT = {
    "location": "Blacksburg, Virginia, United States",
    "links": ["Email", "Google Scholar", "ORCID", "LinkedIn", "GitHub", "ResearchGate", "YouTube"],
}

# ------------------------------------------------------ expertise & skills
# Each area of expertise lists the software and tools used for it (shown as tags).
EXPERTISE = [
    {
        "icon": "robot", "title": "Robotics &amp; Automation",
        "key": "robotics", "label": "Robotics &amp; Automation",
        "text": "Design and control of robotic systems, from ROS-based navigation and SCARA manipulators to industrial "
                "automation and PLC/HMI integration.",
        "tools": ["ROS", "Python", "C/C++", "YOLOv4", "OpenCV", "Computer vision", "Image processing", "Webots", "Jetson Nano",
                  "Raspberry Pi", "Lidar", "PLC (Vigor)", "HMI (Samkoon, Kinco)", "Node-RED", "MS Azure Cognitive Services",
                  "MS Power Apps", "MS Power Automate", "MS Lists"],
    },
    {
        "icon": "soundwave", "title": "Acoustics &amp; Vibration Analysis",
        "key": "acoustics", "label": "Acoustics &amp; Vibration",
        "text": "Membrane vibration characterization, acoustic vortex beam simulation, and ultrasound-driven actuation systems.",
        "tools": ["Laser Doppler vibrometer", "Signal processing (FFT/IFT)", "Wave propagation theories", "Angular spectrum method",
                  "Microphone &amp; hydrophone handling", "Function generator &amp; amplifier", "Oscilloscope", "PicoScope", "Microscope"],
    },
    {
        "icon": "bar-chart", "title": "Simulation &amp; Modeling",
        "key": "simulation", "label": "Simulation &amp; Modeling",
        "text": "COMSOL Multiphysics and MATLAB/Simulink simulation of control systems, MEMS, and wave propagation problems.",
        "tools": ["COMSOL Multiphysics", "MATLAB", "Simulink", "ANSYS Mechanical", "ADAMS", "CFD", "Proteus", "LabVIEW"],
    },
    {
        "icon": "cpu", "title": "Embedded Systems &amp; Firmware",
        "key": "embedded", "label": "Embedded Systems",
        "text": "Qt GUI development, firmware, and Fast DDS/CAN communication for microcontroller-based robotic and "
                "mechatronic products.",
        "tools": ["Qt / QML", "Fast DDS", "CAN", "Arduino", "ESP8266", "NodeMCU", "STM32", "Assembly", "MQTT", "Flutter",
                  "Android Studio", "Firebase", "Tkinter", "Linux / Ubuntu", "Lithium-ion &amp; BMS", "PCB soldering (SMT)",
                  "Digital multimeter", "DC power supply"],
    },
    {
        "icon": "rulers", "title": "CAD &amp; Mechanical Design",
        "key": "cad", "label": "CAD &amp; Design",
        "text": "SOLIDWORKS and AutoCAD 2D/3D design, prototyping, and fabrication (3D printing, milling, laser cutting, sheet bending).",
        "tools": ["SOLIDWORKS", "AutoCAD 2D/3D", "3Ds Max", "L-Edit", "3D printing (FFF)", "DLP / resin printing (VPP)",
                  "Laser cutting", "Milling", "Lathe", "Sheet bending", "Welding", "Plasma bonding"],
    },
    {
        "icon": "graph-up", "title": "Optimization &amp; Mathematical Modelling",
        "key": "optimization", "label": "Optimization",
        "text": "Gradient-based and constrained optimization (steepest descent, SQP), genetic algorithms, and analytical and "
                "numerical modelling of acoustic, mechanical, and control systems.",
        "tools": ["Steepest descent", "SQP", "MMA topology optimization", "Genetic algorithms", "Neural networks", "Fuzzy logic",
                  "TensorFlow", "Ridge regression", "State-space control (LQI, observers)"],
    },
    {
        "icon": "journal-text", "title": "Research &amp; Technical Writing",
        "key": "writing", "label": "Research &amp; Writing",
        "text": "Peer review for IEEE and Springer Nature journals, and authorship of IEEE conference publications in robotics and MEMS.",
        "tools": ["Peer review (Scientific Reports)", "IEEE conference papers", "Technical writing", "Data visualization (Matplotlib)",
                  "Statistics in research"],
    },
    {
        "icon": "people", "title": "Soft Skills &amp; Teamwork",
        "key": "soft", "label": "Soft Skills",
        "text": "Presented research and projects at conferences, including ICRA, the world’s premier robotics conference. "
                "Contributed to teams such as Team FalconE Racing, SEDS Mora, WeLEAP Aerospace Global and the Virginia Tech MEGSC.",
        "tools": ["Leadership", "Time management", "Engineering analysis", "Decision making", "Cross-functional teamwork",
                  "Attention to detail", "Prioritization", "Adaptability", "Communication"],
    },
]
