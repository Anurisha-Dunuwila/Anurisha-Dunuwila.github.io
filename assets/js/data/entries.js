/**
 * Content for the card-list sections (Awards, Research Engagements, Volunteering).
 *
 * Each key matches a `data-entries="<key>"` container in index.html and is
 * rendered by assets/js/entries.js. To add an item, add an object to the
 * relevant list; to add a new section, add a new key and a matching container.
 *
 * Entry fields:
 *   title        (required) heading text
 *   meta         organization / venue / date line
 *   icon         Bootstrap Icons name without the "bi-" prefix (defaults per section below)
 *   description  HTML string, or an array of HTML strings (one paragraph each)
 *   media        images shown side by side in one row: [{ src, alt }]
 *   links        [{ label, href }] shown under the description
 */
window.SITE_ENTRIES = {

  awards: {
    icon: 'trophy',
    items: [
      {
        title: 'Mobil Award for the Best Mechanical Engineering Final Year Project 2021/2022',
        meta: 'University of Moratuwa &amp; McLarens Lubricants Ltd &middot; Oct. 2024',
        description: 'Awarded to the group of Mechanical Engineering students who obtained the highest average marks collectively, with each student in the group obtaining a grade of "A-" or above for the module ME 4202 - Design/Research Project.',
        media: [{ src: 'assets/img/awards/mobil-award.png', alt: 'Mobil Award listing in the University of Moratuwa awardees list' }],
        links: [{ label: 'List of Awardees (UoM, 2024)', href: 'https://uom.lk/pdf/List-of-Awardees-Award-Ceremony-2024-UoM.pdf' }]
      },
      {
        title: "First Place – IMechE SL Group Chairman's Award for the Project with Best Entrepreneurship Potential 2023",
        meta: 'Institution of Mechanical Engineers, Sri Lanka Group &middot; Dec. 2023',
        description: 'Awarded for the final year undergraduate research project: Design and Development of a Multitasking Medical Service Robot for Hospital Environment.',
        media: [
          { src: 'assets/img/awards/imeche-entrepreneurship-1.jpg', alt: 'Team with the ARIS 1.0 robot and IMechE award certificates' },
          { src: 'assets/img/awards/imeche-entrepreneurship-2.png', alt: "IMechE Sri Lanka announcement of the Chairman's Award winners" }
        ]
      },
      {
        title: 'Second Place at Formula Bharath 2022 – Class 1 – Electric Category',
        meta: 'Formula Bharath 2022/23, Class 01 - Electric Category &middot; Oct. 2022',
        description: 'Won second place in the overall competition, including second place in both the Business Plan Presentation Event and the Concepts &amp; Goals Management Event, as part of FalconE Racing.',
        media: [
          { src: 'assets/img/awards/formula-bharat-1.jpg', alt: 'Formula Bharat 2022 overall runners-up announcement' },
          { src: 'assets/img/awards/formula-bharat-2.jpg', alt: 'Team FalconE Racing members' },
          { src: 'assets/img/awards/formula-bharat-3.jpg', alt: 'Formula Bharat certificate of participation' }
        ]
      },
      {
        title: 'Merit Award – All-Island Health Innovation Award 2020',
        meta: 'Sri Lanka Medical Association &middot; Jul. 2020',
        icon: 'award',
        description: 'Won an all-island merit award in the university category for designing a sustainable Biomedical Waste Management System.',
        media: [{ src: 'assets/img/awards/slma-health-innovation.jpg', alt: 'Presenting at the SLMA 133rd Anniversary International Medical Congress' }]
      },
      {
        title: 'Participation – International Asteroid Search Campaign',
        meta: 'International Astronomical Search Collaboration, with NASA &middot; Jun. 2020',
        icon: 'stars',
        description: 'Involved in recognizing near-Earth objects and main-belt asteroids by participating in the analysis of images from Pan-STARRS, as part of SEDS Mora.',
        media: [{ src: 'assets/img/awards/iasc-asteroid-search.jpg', alt: 'International Astronomical Search Collaboration certificate' }]
      },
      {
        title: '7th Place – The Design Competition to Fight COVID-19',
        meta: 'Institution of Mechanical Engineers, Sri Lanka Group &middot; May. 2020',
        description: 'Won 7th place for the design of a Sustainable Bio-Medical Waste Management System.',
        media: [{ src: 'assets/img/awards/imeche-covid19-design.jpg', alt: 'IMechE Design Competition to Fight COVID-19 award ceremony' }]
      },
      {
        title: 'Top 20 Innovative Ideas – InnovMind IDEATHON',
        meta: 'IEEE Industry Applications Society of SLTC &middot; Mar. 2020',
        icon: 'lightbulb',
        description: 'Awarded for an IoT-based Touchless Elevator System, developed at the University of Moratuwa.',
        media: [{ src: 'assets/img/awards/innovmind-ideathon.jpg', alt: 'InnovMind IDEATHON certificate of excellence' }]
      },
      {
        title: 'First Runner-Up – Tracking Device Design Competition',
        meta: 'SEDS Mora, with Arthur C. Clarke Institute, Sri Lanka &middot; Sep. 2019',
        description: 'Designed and fabricated a device to calculate the distance, altitude, and maximum speed of a water rocket in real time.',
        media: [{ src: 'assets/img/awards/tracking-device-design.jpg', alt: 'Tracking Device Design Competition certificate' }]
      },
      {
        title: "Dean's List – Semesters 2 through 8",
        meta: 'University of Moratuwa, Undergraduate Studies &middot; Oct. 2018 – Jul. 2023',
        icon: 'mortarboard',
        description: "Recognized on the Dean's List across seven consecutive semesters of undergraduate study for sustained academic excellence.",
        media: [{ src: 'assets/img/awards/uom-graduation.jpg', alt: 'Receiving the degree at the University of Moratuwa graduation ceremony' }]
      },
      {
        title: 'Excellent Student Award – Huawei AppsUP, Asia Pacific Region',
        meta: 'Huawei Global &middot; Oct. 2021',
        icon: 'award',
        description: "Recognized as an Excellent Student in the Asia Pacific region of Huawei's AppsUP 2021 developer competition for the app <b>SmartReader</b> (Team Compadres).",
        media: [{ src: 'assets/img/awards/huawei-appsup.jpg', alt: 'Huawei AppsUP 2021 APAC Excellent Student Award certificate' }]
      }
    ]
  },

  engagements: {
    icon: 'easel',
    items: [
      {
        title: 'Acoustical Society of America, North Carolina Chapter – Student Poster Competition',
        meta: 'ASA North Carolina Chapter &middot; Nov. 2026',
        icon: 'trophy',
        description: [
          '<b>First Place, General Acoustics</b> for the poster <em>"Tunable Valley Topological Phononic Crystals for Frequency-Selective Acoustic Wave Manipulation and Noise Mitigation"</em> (A. Dunuwila, Z. Tian).',
          'The work demonstrates reconfigurable acoustic wave routing, frequency separation, and selective noise filtering in valley topological phononic crystals without changing the fabricated geometry.'
        ],
        media: [
          { src: 'assets/img/engagements/asa-2026-news.png', alt: 'ASA North Carolina Chapter announcement of poster competition winners' },
          { src: 'assets/img/engagements/asa-2026-poster.jpg', alt: 'Presenting the phononic crystal poster at the ASA NC Chapter competition' }
        ]
      },
      {
        title: 'IEEE International Conference on Robotics and Automation (ICRA 2024)',
        meta: 'Yokohama, Japan &middot; May 2024',
        description: [
          'Presented <em>"ARIS 1.0: An Autonomous Multitasking Medical Service Robot for Hospital Environments"</em>, a robot that supports ward rounds with ROS-based semi-autonomous navigation, a novel 3-DOF neck mechanism, Sinhala voice interaction, telepresence, and web-based vital sign monitoring.',
          'Attended technical sessions and the ICRA Expo, connecting with robotics researchers and industry professionals worldwide.'
        ],
        media: [{ src: 'assets/img/engagements/icra-2024.jpg', alt: 'At the ICRA 2024 welcome stand in Yokohama' }]
      },
      {
        title: 'Moratuwa Engineering Research Conference (MERCon 2023)',
        meta: 'IEEE &middot; Moratuwa, Sri Lanka &middot; Nov. 2023',
        description: 'Presented <em>"Utilization of Fibreglass Moulding Process for Fabricating Outer Appearance of Humanoid Robots"</em>, a methodology spanning 3D modelling, reference structure assembly, and mould fabrication for lightweight, durable robot shells with complex geometries and reusable moulds for small-scale and mass production.',
        media: [{ src: 'assets/img/engagements/mercon-2023.jpg', alt: 'At MERCon 2023' }]
      },
      {
        title: '49th Annual Conference of the IEEE Industrial Electronics Society (IECON 2023)',
        meta: 'Marina Bay Sands Expo and Convention Centre, Singapore &middot; Oct. 16–19, 2023',
        description: [
          'Presented <em>"Design and Simulation of a Novel MEMS-based Microfluidic Lab-on-a-Chip Device for Dengue Virus Detection"</em>, integrating electroosmotic flow, micromixing, dielectrophoretic separation, and fluorescence detection, evaluated in COMSOL Multiphysics with L-Edit fabrication masks.',
          'My first conference paper and first international conference, representing the Department of Mechanical Engineering, University of Moratuwa.'
        ],
        media: [{ src: 'assets/img/engagements/iecon-2023.jpg', alt: 'At IECON 2023 in Singapore' }]
      }
    ]
  },

  volunteering: {
    icon: 'people',
    items: [
      {
        title: 'Session Host – Research &amp; Beyond: Data-Driven Design of Materials and Experiments',
        meta: 'Virginia Tech MEGSC &times; WeLEAP Aerospace-Global &middot; Goodwin Hall &middot; Sep. 10, 2025',
        icon: 'mic',
        description: 'Hosted a session with Dr. Maitreyee Sharma Priyadarshini (Assistant Professor, Aerospace and Ocean Engineering, Virginia Tech) on machine learning, Bayesian optimization, and closed-loop experimental design for materials discovery, along with insights into building an academic career.',
        media: [{ src: 'assets/img/volunteering/weleap-research-and-beyond.png', alt: 'Research and Beyond event flyer' }]
      },
      {
        title: 'Co-Host – Women Who Respond: Inside the World of Environmental Disaster Leadership',
        meta: 'Virginia Tech MEGSC &times; WeLEAP Aerospace-Global &middot; Goodwin Hall &middot; Jul. 9, 2025',
        icon: 'mic',
        description: 'Co-hosted, with Diksha Aggarwal, a live conversation with the emergency response team of the Virginia Department of Environmental Quality on real-world disaster response, interdisciplinary collaboration, and careers at the intersection of science and public service.',
        media: [{ src: 'assets/img/volunteering/weleap-women-who-respond.png', alt: 'Women Who Respond event flyer' }]
      }
    ]
  }

};
