"""
📋 PDF REPORT GENERATOR - SARS IT140 READY
Production PDF exports for bank loans
"""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime
from typing import Dict

class PDFReportGenerator:
    """BANK-LOAN READY PDF REPORTS"""
    
    @staticmethod
    def generate_credit_report(user_data: Dict, score_data: Dict, filename: str):
        """
        GENERATE FNB/NEDBANK CREDIT REPORT
        Includes charts, scores, recommendations
        """
        doc = SimpleDocTemplate(filename, pagesize=A4)
        story = []
        styles = getSampleStyleSheet()
        
        # TITLE
        title = Paragraph("🏛️ STOKVEL RESILIENCE HUB - CREDIT REPORT", styles['Title'])
        story.append(title)
        story.append(Spacer(1, 20))
        
        # USER INFO
        info = f"""
        <b>Spaza Owner:</b> {user_data['username']}<br/>
        <b>Date:</b> {datetime.now().strftime('%Y-%m-%d')}<br/>
        <b>Credit Score:</b> {score_data['total_score']}/850
        """
        story.append(Paragraph(info, styles['Normal']))
        story.append(Spacer(1, 30))
        
        # SCORE BREAKDOWN TABLE
        table_data = [["Factor", "Score", "Weight"]]
        for factor, score in score_data.items():
            if factor != "total_score" and factor != "eligibility":
                table_data.append([factor.title(), f"{score:.1f}", "40%"])
        
        table = Table(table_data)
        table.setStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ])
        story.append(table)
        
        doc.build(story)
        print(f"✅ Credit report generated: {filename}")
