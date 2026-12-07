import os

from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import URL, inspect, text

db = SQLAlchemy()

PROFILE_DETAILS = {
    "name": "Sohaib Ali Jaffery",
    "headline": (
        "Computer Engineer | Cybersecurity, Applied Cryptography & Hardware Security "
        "| Systems Engineering"
    ),
    "location": "Islamabad, Pakistan",
    "email": "sohaibjaffery@outlook.com",
    "phone": "+92-321-6692372",
    "links": [
        {
            "label": "LinkedIn",
            "url": "https://linkedin.com/in/sohaib-ali-jaffery-7973912ab",
        },
        {"label": "GitHub", "url": "https://github.com/SohaibAliJaffery"},
    ],
    "experience": [
        {
            "role": "Physical Design Engineer",
            "company": "CHIPXPRT (Private) Limited",
            "location": "Islamabad, Pakistan",
            "period": "Nov 2026 – Present",
            "highlights": [
                (
                    "Implement physical layouts and RTL-to-GDSII flows for "
                    "post-quantum and classical cryptography hardware accelerators, "
                    "including floorplanning, routing, and PPA closure with Cadence "
                    "(Genus, Innovus, JasperGold) and Synopsys (Design Compiler, "
                    "IC Compiler)."
                ),
                (
                    "Work with encrypted secure boot architectures and cryptographic "
                    "hardware integration; maintain automated Tcl and shell "
                    "verification and build scripts in Linux environments."
                ),
            ],
        },
        {
            "role": "Digital IC Design Trainee",
            "company": "INSPIRE USTP Digital IC Design Training",
            "location": "Islamabad, Pakistan",
            "period": "Jun 2026 – Oct 2026",
            "highlights": [
                (
                    "Completed hands-on training across the digital ASIC flow using "
                    "Cadence EDA tools, from front-end RTL design and functional "
                    "verification to synthesis, place and route, and static timing "
                    "analysis."
                ),
                (
                    "Authored SDC and STA timing constraints for multi-clock designs; "
                    "closed Cadence Genus synthesis and SimVision verification for a "
                    "pad-ring ALU and a serial-I/O ALU accelerator."
                ),
            ],
        },
        {
            "role": "Backend Engineer Intern",
            "company": "TMR Consulting",
            "location": "Islamabad, Pakistan",
            "period": "Jul 2025 – Aug 2025",
            "highlights": [
                (
                    "Engineered scalable RESTful backend services and API endpoints "
                    "using Python and Django REST Framework; collaborated on database "
                    "schema optimization, query performance, and API security "
                    "hardening."
                )
            ],
        },
        {
            "role": "IT Support Intern",
            "company": "Pakistan Television Corporation (PTV)",
            "location": "Islamabad, Pakistan",
            "period": "Feb 2024 – Mar 2024",
            "highlights": [
                (
                    "Supported IT department production workflows, software "
                    "configuration, and digital media preparation for national "
                    "broadcasts."
                )
            ],
        },
    ],
    "education": [
        {
            "qualification": "Bachelor of Science in Computer Engineering",
            "institution": "COMSATS University Islamabad",
            "period": "Sep 2022 – Sep 2026",
            "details": [
                "GPA: 3.60 / 4.00",
                (
                    "Relevant coursework: Data Communication & Computer Networks, "
                    "Operating Systems, Computer Architecture, Digital System Design, "
                    "Microprocessor Systems & Interfacing, Embedded Systems."
                ),
            ],
        }
    ],
    "projects": [
        {
            "name": "Post-Quantum Cryptography Hardware Accelerator – Kyber/ML-KEM NTT",
            "technologies": "SystemVerilog, Cadence",
            "period": "2026 – Ongoing",
            "highlights": [
                (
                    "Architected a 7-stage Cooley–Tukey NTT accelerator with a "
                    "combinational radix-2 butterfly datapath and Barrett modular "
                    "reduction; verified against a cross-validated Python golden "
                    "reference model with automated Icarus Verilog testbenches."
                ),
                (
                    "Completed physical design in the Cadence flow on gpdk45: Genus "
                    "synthesis at a 20 ns slow-corner clock closed with +10.23 ns "
                    "worst setup slack and zero failing paths across 7,055 cells "
                    "(31,123 μm²), followed by Innovus place and route."
                ),
            ],
        },
        {
            "name": "Final Year Project – CNN-Accelerated RISC-V Core for LeNet-5/MNIST",
            "technologies": "Verilator, RISC-V (CV32E40P)",
            "period": "2025 – 2026",
            "highlights": [
                (
                    "Extended a CV32E40P core with custom instructions to offload CNN "
                    "convolution, pooling, and activation. Combined instruction "
                    "fusion with Winograd-reduced multiplication counts for "
                    "approximately 4× end-to-end inference speedup "
                    "(approximately 9.5× on convolution layers) over a software "
                    "baseline, verified in Verilator."
                )
            ],
        },
        {
            "name": "PicoRV32-Based SoC Design on FPGA",
            "technologies": "Verilog, Tang Nano 9K (Gowin GW1NR-9LV)",
            "period": "2025",
            "highlights": [
                (
                    "Implemented a 32-bit RISC-V PicoRV32 core in Verilog with "
                    "custom peripherals: 8 KB SRAM, UART wrapper, LED driver, and "
                    "32-bit countdown timer."
                )
            ],
        },
    ],
    "skills": [
        {
            "category": "Cybersecurity & Cryptography",
            "items": [
                "Post-Quantum Cryptography (Kyber/ML-KEM NTT)",
                "Classical Cryptography Hardware Accelerators",
                "Encrypted Secure Boot Architecture",
                "API Security Hardening",
                "Networking & Operating System Fundamentals",
            ],
        },
        {
            "category": "Physical Design & Verification",
            "items": [
                "Cadence (Genus, Innovus, JasperGold)",
                "Synopsys (Design Compiler, IC Compiler)",
                "RTL-to-GDSII Flow",
                "STA & SDC Constraints",
                "SystemVerilog",
                "Verilog",
                "RISC-V (CV32E40P, PicoRV32)",
                "Verilator",
                "Icarus Verilog",
                "FPGA Prototyping",
            ],
        },
        {
            "category": "Backend, Systems & Automation",
            "items": [
                "Python",
                "Django REST Framework (DRF)",
                "RESTful API Design",
                "Database Schema Optimization",
                "Linux",
                "Bash/Shell Scripting",
                "Tcl Flow Scripting",
                "Git",
            ],
        },
        {
            "category": "Programming Languages",
            "items": ["Python", "C", "C++", "C#", "MATLAB"],
        },
        {
            "category": "Spoken Languages",
            "items": ["Urdu (Native)", "English (Professional)", "Japanese (Conversational, JLPT N3)"],
        },
    ],
    "certifications": [
        "Japanese-Language Proficiency Test (JLPT) N3 — The Japan Foundation / JEES"
    ],
    "leadership": [
        {
            "role": "Joint Secretary, IEEE Robotics and Automation Society",
            "organization": "COMSATS University Islamabad",
            "period": "2024 – 2025",
            "details": "Coordinated society events, technical workshops, and robotics competitions for 100+ participants.",
        }
    ],
}


class Profile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    headline = db.Column(db.String(200), nullable=False)
    location = db.Column(db.String(160), nullable=False, default="")
    email = db.Column(db.String(254), nullable=False, default="")
    phone = db.Column(db.String(40), nullable=False, default="")
    links = db.Column(db.JSON, nullable=True, default=list)
    about = db.Column(db.Text, nullable=False, default="")
    skills = db.Column(db.JSON, nullable=False, default=list)
    experience = db.Column(db.JSON, nullable=False, default=list)
    education = db.Column(db.JSON, nullable=False, default=list)
    projects = db.Column(db.JSON, nullable=False, default=list)
    certifications = db.Column(db.JSON, nullable=True, default=list)
    leadership = db.Column(db.JSON, nullable=True, default=list)


def migrate_profile_table(app):
    with app.app_context():
        db.create_all()
        columns = {column["name"] for column in inspect(db.engine).get_columns("profile")}
        additions = {
            "phone": "VARCHAR(40) NOT NULL DEFAULT ''",
            "links": "JSON NULL",
            "certifications": "JSON NULL",
            "leadership": "JSON NULL",
        }
        with db.engine.begin() as connection:
            for name, definition in additions.items():
                if name not in columns:
                    connection.execute(
                        text(f"ALTER TABLE profile ADD COLUMN {name} {definition}")
                    )

        profile = db.session.query(Profile).first()
        if profile is None:
            profile = Profile(**PROFILE_DETAILS)
            db.session.add(profile)
        elif profile.name == "Your Name":
            for name, value in PROFILE_DETAILS.items():
                setattr(profile, name, value)
        db.session.commit()


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = URL.create(
        "mysql+pymysql",
        username=os.getenv("MYSQL_USER", "profile_app"),
        password=os.getenv("MYSQL_PASSWORD", ""),
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        database=os.getenv("MYSQL_DATABASE", "profile"),
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    migrate_profile_table(app)

    @app.get("/")
    def index():
        profile = db.session.query(Profile).first()
        return render_template("index.html", profile=profile)

    @app.get("/healthz")
    def health():
        db.session.execute(text("SELECT 1"))
        return {"status": "ok"}, 200

    return app


app = create_app()
