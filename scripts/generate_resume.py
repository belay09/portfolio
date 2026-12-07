#!/usr/bin/env python3
"""Generate a polished one-page Belay Sirak resume PDF."""

from pathlib import Path
from fpdf import FPDF

OUT = Path(__file__).resolve().parents[1] / "public" / "belay_cv.pdf"

TEAL = (55, 142, 135)
TEAL_DARK = (0, 82, 77)
INK = (28, 35, 40)
MUTED = (95, 105, 115)
LIGHT = (245, 249, 249)
WHITE = (255, 255, 255)


class Resume(FPDF):
    def __init__(self):
        super().__init__(format="A4")
        self.set_auto_page_break(auto=False)

    def draw_header(self):
        self.set_fill_color(*TEAL)
        self.rect(0, 0, 210, 38, "F")
        self.set_fill_color(*TEAL_DARK)
        self.rect(0, 38, 210, 2.5, "F")

        self.set_xy(14, 8)
        self.set_text_color(*WHITE)
        self.set_font("Helvetica", "B", 22)
        self.cell(0, 9, "Belay Sirak", new_x="LMARGIN", new_y="NEXT")

        self.set_x(14)
        self.set_font("Helvetica", "", 10)
        self.cell(
            0,
            6,
            "Full-Stack Engineer & AI Automation  |  AI Agents, MCP, Nuxt & AWS",
            new_x="LMARGIN",
            new_y="NEXT",
        )

        self.set_x(14)
        self.set_font("Helvetica", "", 8.5)
        self.cell(
            0,
            5,
            "5+ Years Experience  -  Top Rated Plus (Top 3% Upwork)  -  100% Job Success",
            new_x="LMARGIN",
            new_y="NEXT",
        )

        # Clickable contact links (centered row)
        contacts = [
            ("belay1.sirak2.tsige3@gmail.com", "mailto:belay1.sirak2.tsige3@gmail.com"),
            ("github.com/belay09", "https://github.com/belay09"),
            (
                "upwork.com/freelancers/~01c8eff5783c50d188",
                "https://www.upwork.com/freelancers/~01c8eff5783c50d188",
            ),
            ("belay-sirak.com", "https://www.belay-sirak.com/"),
        ]
        self.set_y(44)
        self.set_font("Helvetica", "U", 8)
        self.set_text_color(*TEAL)
        sep = "  |  "
        self.set_font("Helvetica", "", 8)
        total_w = sum(self.get_string_width(label) for label, _ in contacts)
        total_w += self.get_string_width(sep) * (len(contacts) - 1)
        x = (210 - total_w) / 2
        self.set_xy(x, 44)
        for i, (label, url) in enumerate(contacts):
            self.set_font("Helvetica", "U", 8)
            self.set_text_color(*TEAL)
            self.cell(self.get_string_width(label), 4.2, label, link=url)
            if i < len(contacts) - 1:
                self.set_font("Helvetica", "", 8)
                self.set_text_color(*MUTED)
                self.cell(self.get_string_width(sep), 4.2, sep)
        self.ln(6)

    def section(self, title: str):
        self.set_x(14)
        self.set_font("Helvetica", "B", 10.5)
        self.set_text_color(*TEAL_DARK)
        self.cell(0, 6, title.upper(), new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*TEAL)
        self.set_line_width(0.55)
        y = self.get_y()
        self.line(14, y, 196, y)
        self.ln(2.5)
        self.set_text_color(*INK)

    def para(self, text: str, size=9.2, leading=4.4):
        self.set_x(14)
        self.set_font("Helvetica", "", size)
        self.set_text_color(*INK)
        self.multi_cell(182, leading, text)
        self.ln(1.5)

    def bullet(self, text: str, leading=4.3):
        self.set_x(15)
        self.set_font("Helvetica", "", 8.8)
        self.set_text_color(*TEAL)
        self.cell(3.5, leading, "-")
        self.set_text_color(*INK)
        self.multi_cell(178.5, leading, text)
        self.ln(0.6)

    def job(self, title: str, company: str, period: str, bullets: list[str]):
        start_y = self.get_y()
        self.set_x(16)
        self.set_font("Helvetica", "B", 9.5)
        self.set_text_color(*INK)
        self.cell(118, 5, title, new_x="RIGHT", new_y="TOP")
        self.set_font("Helvetica", "", 8.5)
        self.set_text_color(*TEAL)
        self.cell(62, 5, period, align="R", new_x="LMARGIN", new_y="NEXT")

        self.set_x(16)
        self.set_font("Helvetica", "I", 8.5)
        self.set_text_color(*MUTED)
        self.cell(0, 4.5, company, new_x="LMARGIN", new_y="NEXT")
        self.ln(0.5)

        for b in bullets:
            self.bullet(b)
        self.ln(1.2)

        end_y = self.get_y()
        self.set_draw_color(*TEAL)
        self.set_line_width(1.1)
        self.line(13, start_y + 0.5, 13, end_y - 0.5)

    def skill_row(self, label: str, skills: str):
        self.set_x(14)
        self.set_fill_color(*LIGHT)
        self.set_font("Helvetica", "B", 8.5)
        self.set_text_color(*TEAL_DARK)
        self.cell(38, 5.8, f"  {label}", fill=True, new_x="RIGHT", new_y="TOP")
        self.set_font("Helvetica", "", 8.5)
        self.set_text_color(*INK)
        self.cell(144, 5.8, f"  {skills}", fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(1.4)


def build():
    pdf = Resume()
    pdf.set_margins(14, 10, 14)
    pdf.add_page()
    pdf.draw_header()

    pdf.section("Professional Summary")
    pdf.para(
        "Full-Stack Engineer & AI Automation specialist with 5+ years of experience building "
        "production-ready systems. I architect scalable web applications, custom MCP (Model Context "
        "Protocol) servers, and intelligent workflows for high performance, data isolation, and "
        "long-term reliability - bridging cutting-edge AI with practical production engineering."
    )

    pdf.section("Core Focus")
    pdf.bullet(
        "AI Agents & MCP: Custom MCP servers connecting OpenAI/Anthropic to databases, tools, and APIs "
        "with human-in-the-loop validation, execution logs, and monitors."
    )
    pdf.bullet(
        "Modern Web Platforms: Vue 3, Nuxt 3, React/Next.js with Node.js REST or Hasura GraphQL APIs."
    )
    pdf.bullet(
        "Document & Workflow Automation: OCR, Pinecone vector search, structured LLM extraction, n8n/Python pipelines."
    )
    pdf.bullet(
        "Cloud & Microservices: AWS (ECS, EC2), Docker, and secure multi-tenant database designs."
    )

    pdf.section("Technical Skills")
    pdf.skill_row("AI / Agents", "MCP, RAG, Pinecone, LangChain/LangGraph, OpenAI, Anthropic, n8n")
    pdf.skill_row("Frontend", "Vue.js, Nuxt 3, React, Next.js, TypeScript, Tailwind CSS")
    pdf.skill_row("Backend", "Node.js, Express, Hasura GraphQL, Python (FastAPI), Laravel, Go")
    pdf.skill_row("Data", "PostgreSQL, Supabase, MySQL, MongoDB")
    pdf.skill_row("Cloud / DevOps", "AWS (ECS, EC2), Docker, Git, Linux")
    pdf.ln(0.5)

    pdf.section("Experience")
    pdf.job(
        "Full-Stack Engineer & AI Automation",
        "Minab IT Solutions",
        "Feb 2022 - Present",
        [
            "Built and maintained production web platforms with Vue 3, Nuxt 3, Node.js, and Hasura GraphQL.",
            "Designed multi-tenant architectures with strong data isolation, audit trails, and secure APIs.",
            "Shipped reliable frontend/backend systems focused on performance and long-term maintainability.",
        ],
    )
    pdf.job(
        "Full-Stack Engineer & AI Automation",
        "Upwork - Top Rated Plus (Top 3%)",
        "Jan 2021 - Present",
        [
            "Delivered AI automations, custom MCP servers, and agentic workflows for client systems.",
            "Built document/workflow pipelines with OCR, Pinecone, LLM extraction, and n8n/Python.",
            "Deployed containerized microservices on AWS (ECS/EC2) with Docker and production reliability.",
        ],
    )

    pdf.section("Engineering Principles")
    pdf.bullet(
        "Deterministic execution: reliable code for critical business logic; AI where reasoning and language excel."
    )
    pdf.bullet(
        "Production-grade reliability: error handling, full audit trails, and clean multi-tenant security."
    )
    pdf.bullet(
        "Rapid iteration: functional milestone releases early so teams get working software quickly."
    )

    pdf.section("Education")
    pdf.set_x(14)
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_text_color(*INK)
    pdf.cell(120, 5, "Bahir Dar University", new_x="RIGHT", new_y="TOP")
    pdf.set_font("Helvetica", "", 8.5)
    pdf.set_text_color(*TEAL)
    pdf.cell(62, 5, "2019 - 2023", align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(14)
    pdf.set_font("Helvetica", "", 8.8)
    pdf.set_text_color(*MUTED)
    pdf.cell(0, 4.5, "Bachelor's degree in Information Technology", new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(14)
    pdf.cell(0, 4.5, "Thesis: Web Application - Chewata Social Media", new_x="LMARGIN", new_y="NEXT")

    # Footer on same page
    pdf.set_fill_color(*LIGHT)
    pdf.rect(0, 285, 210, 12, "F")
    pdf.set_xy(14, 288)
    pdf.set_font("Helvetica", "", 7.5)
    pdf.set_text_color(*MUTED)
    pdf.cell(
        0,
        4,
        "Belay Sirak  -  Full-Stack Engineer & AI Automation  -  5+ Years Experience",
        align="C",
    )

    pdf.output(str(OUT))
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
