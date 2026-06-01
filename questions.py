"""
Questions data for each Key Factor (KF1–KF7) based on:
Hetmanczyk (2024) - "A Method to Evaluate the Maturity Level of Robotization of
Production Processes in the Context of Digital Transformation."

Each question has 5 answer options mapped to scores 1–5.
"""

KEY_FACTORS = {
    "KF1": {
        "name": "Technical Infrastructure & Equipment",
        "description": "Evaluates the physical automation assets, robotic systems, and supporting hardware present on the shop floor.",
        "questions": [
            {
                "id": "KF1_Q1",
                "text": "What best describes the level of automated/robotic equipment on your production floor?",
                "options": [
                    (1, "Fully manual — no robots or automated machines in use."),
                    (2, "Single-purpose machines (e.g., CNC) but no programmable robots."),
                    (3, "Some industrial robots used for isolated tasks (welding, pick-and-place)."),
                    (4, "Multiple robot types integrated into several production cells."),
                    (5, "Full robotic lines with collaborative robots (cobots), AMRs, and automated guided vehicles."),
                ],
            },
            {
                "id": "KF1_Q2",
                "text": "How would you describe the age and maintenance status of your automation equipment?",
                "options": [
                    (1, "Most equipment is old; no structured maintenance programme."),
                    (2, "Mixed age; reactive (breakdown) maintenance only."),
                    (3, "Regular preventive maintenance schedules are in place."),
                    (4, "Predictive maintenance supported by sensor data is partially applied."),
                    (5, "Full condition-based / predictive maintenance across all automated assets."),
                ],
            },
            {
                "id": "KF1_Q3",
                "text": "How standardised is the hardware/communication interface between machines and robots?",
                "options": [
                    (1, "No standardisation — each machine is standalone."),
                    (2, "Partial standardisation within individual cells."),
                    (3, "Common fieldbus (e.g., PROFINET) used across most lines."),
                    (4, "OPC-UA or equivalent open standard deployed plant-wide."),
                    (5, "Fully standardised, vendor-agnostic industrial IoT connectivity throughout."),
                ],
            },
        ],
    },
    "KF2": {
        "name": "Automation & Robotization Level",
        "description": "Assesses the breadth and depth of robotization across production processes.",
        "questions": [
            {
                "id": "KF2_Q1",
                "text": "What share of your core production tasks are performed by robots or automated systems?",
                "options": [
                    (1, "Less than 10% — almost entirely manual."),
                    (2, "10–30% — automation covers only the most repetitive tasks."),
                    (3, "30–60% — key processes are automated; some manual steps remain."),
                    (4, "60–85% — most processes are automated with limited human intervention."),
                    (5, "Over 85% — near-fully automated production with humans in supervisory roles."),
                ],
            },
            {
                "id": "KF2_Q2",
                "text": "How flexible are your automated systems in responding to product/process changes?",
                "options": [
                    (1, "Fixed automation — any change requires major reconfiguration or new equipment."),
                    (2, "Limited flexibility; small product variants need significant reprogramming."),
                    (3, "Quick-change tooling and moderate reprogramming can handle a range of variants."),
                    (4, "Robots are easily reprogrammed; system can handle medium product mix."),
                    (5, "Fully flexible / reconfigurable systems; robots self-adapt via AI or digital twin guidance."),
                ],
            },
            {
                "id": "KF2_Q3",
                "text": "To what extent are material handling and intralogistics operations automated?",
                "options": [
                    (1, "All material movement is performed manually by workers."),
                    (2, "Forklifts and conveyors are used but driven/monitored manually."),
                    (3, "Some automated conveyors and guided vehicles (AGVs) are deployed."),
                    (4, "AGV/AMR fleet covers most internal logistics; partially integrated with production."),
                    (5, "Fully automated, orchestrated intralogistics seamlessly connected to production scheduling."),
                ],
            },
        ],
    },
    "KF3": {
        "name": "Digital Integration & Connectivity",
        "description": "Measures the degree to which digital systems (MES, ERP, IIoT) are integrated with physical production.",
        "questions": [
            {
                "id": "KF3_Q1",
                "text": "How are production data collected and transferred to management systems?",
                "options": [
                    (1, "Paper records only; no digital data collection on the shop floor."),
                    (2, "Manual data entry into spreadsheets or standalone software."),
                    (3, "Partial digital data collection; some machines feed a MES/SCADA."),
                    (4, "Most machines send data automatically to a MES/ERP in near-real-time."),
                    (5, "Full IIoT integration — all devices stream data continuously to an integrated digital platform."),
                ],
            },
            {
                "id": "KF3_Q2",
                "text": "Does your organisation use a Manufacturing Execution System (MES) or equivalent?",
                "options": [
                    (1, "No MES; production control is entirely manual/paper-based."),
                    (2, "Basic production tracking software used for limited functions."),
                    (3, "MES is deployed but covers only certain lines or functions."),
                    (4, "MES is plant-wide and integrated with ERP; provides real-time visibility."),
                    (5, "MES/ERP/PLM fully integrated; closed-loop feedback with automation systems."),
                ],
            },
            {
                "id": "KF3_Q3",
                "text": "Are digital twins or simulation models used to plan or optimise production?",
                "options": [
                    (1, "No simulation or digital twin tools are used."),
                    (2, "Occasional offline simulation for layout planning only."),
                    (3, "Digital models used for new process design; not connected to live production."),
                    (4, "Digital twin updated with live data for monitoring and 'what-if' analysis."),
                    (5, "Real-time digital twin drives autonomous optimisation and predictive control."),
                ],
            },
        ],
    },
    "KF4": {
        "name": "Human Resources & Competencies",
        "description": "Evaluates workforce skills, training programmes, and organisational readiness for advanced robotization.",
        "questions": [
            {
                "id": "KF4_Q1",
                "text": "What is the general level of digital/automation competency among shop-floor employees?",
                "options": [
                    (1, "Very low — most workers have no experience with automated systems."),
                    (2, "Basic — workers can operate fixed machines but cannot program or troubleshoot robots."),
                    (3, "Moderate — a dedicated team handles programming; operators manage day-to-day robot tasks."),
                    (4, "High — most operators are trained to programme, maintain, and collaborate with robots."),
                    (5, "Very high — multi-skilled workforce; workers drive continuous improvement in robotized processes."),
                ],
            },
            {
                "id": "KF4_Q2",
                "text": "Does the company have structured training programmes for robotics and digital skills?",
                "options": [
                    (1, "No formal training; workers learn on the job informally."),
                    (2, "Ad-hoc training when new equipment is purchased."),
                    (3, "Periodic training courses; no systematic competency tracking."),
                    (4, "Structured training paths with competency assessments and certification."),
                    (5, "Continuous learning culture; simulation-based training, e-learning platform, and skills roadmap."),
                ],
            },
            {
                "id": "KF4_Q3",
                "text": "How does management support the digital transformation and robotization strategy?",
                "options": [
                    (1, "No management awareness or support for robotization."),
                    (2, "Awareness exists but no dedicated budget or strategy."),
                    (3, "Management supports individual projects but lacks a long-term roadmap."),
                    (4, "Dedicated robotization/digitalisation strategy with allocated budget and KPIs."),
                    (5, "Top-level commitment; robotization is a core pillar of corporate strategy with board oversight."),
                ],
            },
        ],
    },
    "KF5": {
        "name": "Process Management & Standardisation",
        "description": "Assesses how well production processes are documented, standardised, and managed for robotization readiness.",
        "questions": [
            {
                "id": "KF5_Q1",
                "text": "To what extent are production processes documented and standardised?",
                "options": [
                    (1, "Processes are informal; no written standards or SOPs."),
                    (2, "Basic documentation exists but is incomplete and rarely updated."),
                    (3, "Most processes are documented with SOPs; reviewed periodically."),
                    (4, "Full process documentation; digital SOPs linked to MES or operator terminals."),
                    (5, "Living digital process library; SOPs auto-update based on production data and best practices."),
                ],
            },
            {
                "id": "KF5_Q2",
                "text": "How are quality control and inspection tasks handled in your production?",
                "options": [
                    (1, "Fully manual inspection by operators at end of line."),
                    (2, "Manual inspection with some measurement tools (gauges, calipers)."),
                    (3, "Automated inspection on key parameters; manual verification for others."),
                    (4, "Automated vision/sensor-based quality control integrated into the production line."),
                    (5, "AI-driven, 100% in-line quality inspection with real-time SPC feedback to robots."),
                ],
            },
            {
                "id": "KF5_Q3",
                "text": "Is a continuous improvement (CI) framework (e.g., Lean, Kaizen, Six Sigma) actively applied to robotized processes?",
                "options": [
                    (1, "No CI framework in use."),
                    (2, "Informal improvement activities; no structured methodology."),
                    (3, "CI tools applied occasionally; some improvement projects completed."),
                    (4, "Structured CI programme with regular robot/automation improvement cycles."),
                    (5, "Self-optimising processes where analytics and AI propose and implement improvements autonomously."),
                ],
            },
        ],
    },
    "KF6": {
        "name": "Data Management & Analytics",
        "description": "Evaluates data collection, storage, analysis capabilities, and the use of data-driven decision making.",
        "questions": [
            {
                "id": "KF6_Q1",
                "text": "What best describes your data collection practices across production?",
                "options": [
                    (1, "No systematic data collection; information exists only in operators' memory."),
                    (2, "Basic manual records (paper logs, spreadsheets) for key metrics."),
                    (3, "Structured digital data collection for main KPIs (OEE, throughput, scrap)."),
                    (4, "Comprehensive sensor/IIoT data collected for all major processes and stored centrally."),
                    (5, "High-frequency, granular data from all assets feeding a data lake/warehouse in real time."),
                ],
            },
            {
                "id": "KF6_Q2",
                "text": "How is production data analysed and used for decision making?",
                "options": [
                    (1, "No analysis; decisions are based on experience and intuition only."),
                    (2, "Periodic manual reporting (weekly/monthly) with basic trend analysis."),
                    (3, "Regular dashboards provide near-real-time KPIs; analysis is descriptive."),
                    (4, "Advanced analytics (statistical, predictive) used to optimise OEE and reduce downtime."),
                    (5, "AI/ML models drive autonomous decisions (scheduling, maintenance dispatch, quality routing)."),
                ],
            },
            {
                "id": "KF6_Q3",
                "text": "How well is data governance (quality, security, ownership) managed?",
                "options": [
                    (1, "No data governance policy; data quality is unknown."),
                    (2, "Informal practices; some awareness of data ownership."),
                    (3, "Basic data governance policies; IT manages data security."),
                    (4, "Formal data governance framework with roles, quality checks, and cybersecurity measures."),
                    (5, "Enterprise-wide data governance; ISO/IEC compliance, automated data quality monitoring."),
                ],
            },
        ],
    },
    "KF7": {
        "name": "Strategy, Innovation & External Collaboration",
        "description": "Measures the strategic orientation toward robotization, R&D investment, and collaboration with external partners.",
        "questions": [
            {
                "id": "KF7_Q1",
                "text": "Does the organisation have a defined long-term robotization / Industry 4.0 strategy?",
                "options": [
                    (1, "No strategy; automation decisions are made reactively."),
                    (2, "Informal plans discussed but not documented or resourced."),
                    (3, "A robotization roadmap exists with 1–3 year horizons and budget."),
                    (4, "Strategic plan with 3–5 year roadmap, KPIs, and board-level review."),
                    (5, "Fully integrated Industry 4.0 strategy aligned with corporate vision, updated regularly."),
                ],
            },
            {
                "id": "KF7_Q2",
                "text": "How actively does the company collaborate with external partners (universities, integrators, tech vendors) on robotization?",
                "options": [
                    (1, "No external collaboration; all decisions made internally."),
                    (2, "Occasional contact with equipment vendors for purchasing only."),
                    (3, "Regular engagement with systems integrators for project delivery."),
                    (4, "Strategic partnerships with technology providers and/or universities for piloting new solutions."),
                    (5, "Ecosystem-level collaboration: innovation consortia, co-development projects, and open innovation programmes."),
                ],
            },
            {
                "id": "KF7_Q3",
                "text": "What is the level of investment in robotization R&D and innovation relative to company revenue?",
                "options": [
                    (1, "No dedicated R&D investment in robotization."),
                    (2, "Minimal ad-hoc investment; no budget line for automation innovation."),
                    (3, "Moderate investment (<1% of revenue); focused on proven solutions."),
                    (4, "Significant investment (1–3% of revenue); includes pilot projects and proof-of-concept."),
                    (5, "High investment (>3% of revenue); dedicated innovation lab or centre of excellence."),
                ],
            },
        ],
    },
}

MATURITY_LEVELS = {
    1: {
        "label": "ML1 — Initial",
        "range": (1.0, 1.79),
        "color": "#e74c3c",
        "description": (
            "Production processes are predominantly manual with no systematic approach to robotization. "
            "Automation is absent or extremely limited. Digital systems are minimal or non-existent."
        ),
    },
    2: {
        "label": "ML2 — Basic",
        "range": (1.8, 2.59),
        "color": "#e67e22",
        "description": (
            "The organisation has begun introducing isolated automation and basic digital tools. "
            "Robotization is applied to a few tasks, but lacks integration and strategic direction."
        ),
    },
    3: {
        "label": "ML3 — Defined",
        "range": (2.6, 3.39),
        "color": "#f1c40f",
        "description": (
            "Robotization covers a significant share of processes with partial digital integration. "
            "Standards, training, and improvement frameworks are in place but not yet fully mature."
        ),
    },
    4: {
        "label": "ML4 — Advanced",
        "range": (3.4, 4.19),
        "color": "#2ecc71",
        "description": (
            "Most production is robotized and digitally integrated. Data-driven decisions, predictive "
            "maintenance, and a clear strategic roadmap characterise this level."
        ),
    },
    5: {
        "label": "ML5 — Optimised",
        "range": (4.2, 5.0),
        "color": "#27ae60",
        "description": (
            "World-class robotization maturity. Autonomous, self-optimising production systems with "
            "full IIoT integration, AI-driven analytics, and an ecosystem-level innovation strategy."
        ),
    },
}

RECOMMENDATIONS = {
    1: {
        "current_summary": "Your production is at the initial stage with minimal or no automation.",
        "next_level": "ML2 — Basic",
        "steps": [
            "Conduct a full process audit to identify high-value automation candidates (repetitive, hazardous, or high-volume tasks).",
            "Invest in entry-level industrial robots or cobots for one or two pilot cells.",
            "Introduce basic digital record-keeping (MES light or spreadsheet-based OEE tracking).",
            "Launch an awareness programme to build employee openness to automation.",
            "Assign a dedicated automation champion or small team to drive initial projects.",
        ],
    },
    2: {
        "current_summary": "You have taken first steps in automation, but adoption is fragmented and lacks integration.",
        "next_level": "ML3 — Defined",
        "steps": [
            "Expand robotization beyond pilot cells to cover 30–60% of core production tasks.",
            "Deploy a basic MES and connect existing robots to it for production monitoring.",
            "Standardise communication interfaces (e.g., OPC-UA) across new and existing automation assets.",
            "Develop a structured training programme for operators to programme and maintain robots.",
            "Create a formal robotization roadmap with a 2–3 year horizon and allocated budget.",
        ],
    },
    3: {
        "current_summary": "Robotization is established across key processes with partial digital integration.",
        "next_level": "ML4 — Advanced",
        "steps": [
            "Achieve IIoT connectivity for all major production assets with real-time data flows to MES/ERP.",
            "Implement predictive maintenance using sensor data and machine learning models.",
            "Deploy automated vision-based quality inspection integrated into the production line.",
            "Introduce AGV/AMR fleets for fully automated intralogistics.",
            "Launch a data analytics platform with dashboards, advanced KPIs, and root-cause analysis capabilities.",
        ],
    },
    4: {
        "current_summary": "Your production is highly robotized and data-driven with strong strategic alignment.",
        "next_level": "ML5 — Optimised",
        "steps": [
            "Deploy real-time digital twins connected to live production for autonomous optimisation.",
            "Introduce AI/ML-driven scheduling, quality routing, and autonomous maintenance dispatch.",
            "Establish an innovation lab or centre of excellence to pilot emerging robotics technologies.",
            "Develop ecosystem-level collaboration with universities, integrators, and tech consortia.",
            "Target >3% of revenue in R&D investment and pursue Industry 4.0 certifications.",
        ],
    },
    5: {
        "current_summary": "Your organisation has achieved world-class robotization maturity.",
        "next_level": "Sustain & Lead",
        "steps": [
            "Continuously benchmark against global Industry 4.0 leaders and update your strategy.",
            "Share best practices across the value chain — suppliers, customers, and industry bodies.",
            "Explore next-generation technologies: autonomous mobile manipulation, generative AI for process design.",
            "Contribute to and influence industry standards for robotization and digital manufacturing.",
            "Mentor and support supply chain partners in their robotization journeys.",
        ],
    },
}
