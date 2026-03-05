"""PDF report generator for security scan results."""
from datetime import datetime
from typing import Dict, List
import os


class PDFReportGenerator:
    """Generates professional PDF reports."""
    
    def __init__(self):
        self.report_dir = "reports"
        os.makedirs(self.report_dir, exist_ok=True)
    
    def generate(self, vulnerabilities: List[Dict], risk_data: Dict, 
                 project_name: str = "Project", ai_analysis: List[Dict] = None) -> str:
        """
        Generate PDF report.
        
        Args:
            vulnerabilities: List of vulnerabilities
            risk_data: Risk calculation data
            project_name: Name of scanned project
            ai_analysis: Optional AI analysis results
            
        Returns:
            Path to generated PDF
        """
        try:
            from reportlab.lib.pagesizes import letter, A4
            from reportlab.lib import colors
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import inch
            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
            from reportlab.platypus import Image as RLImage
            from reportlab.lib.enums import TA_CENTER, TA_LEFT
            
            # Generate filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"security_report_{timestamp}.pdf"
            filepath = os.path.join(self.report_dir, filename)
            
            # Create PDF
            doc = SimpleDocTemplate(filepath, pagesize=letter)
            story = []
            styles = getSampleStyleSheet()
            
            # Title
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#1f77b4'),
                spaceAfter=30,
                alignment=TA_CENTER
            )
            story.append(Paragraph("🛡️ Security Scan Report", title_style))
            story.append(Spacer(1, 0.3*inch))
            
            # Project Info
            story.append(Paragraph(f"<b>Project:</b> {project_name}", styles['Normal']))
            story.append(Paragraph(f"<b>Scan Date:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal']))
            story.append(Spacer(1, 0.3*inch))
            
            # Executive Summary
            story.append(Paragraph("<b>Executive Summary</b>", styles['Heading2']))
            
            risk_level = risk_data.get('risk_level', 'UNKNOWN')
            risk_color = {
                'CRITICAL': colors.red,
                'HIGH': colors.orange,
                'MEDIUM': colors.yellow,
                'LOW': colors.green,
                'SECURE': colors.lightgreen
            }.get(risk_level, colors.grey)
            
            summary_data = [
                ['Metric', 'Value'],
                ['Total Vulnerabilities', str(risk_data.get('total_vulnerabilities', 0))],
                ['Risk Score', str(risk_data.get('risk_score', 0))],
                ['Risk Level', risk_level],
                ['Critical Issues', str(risk_data.get('severity_breakdown', {}).get('CRITICAL', 0))],
                ['High Issues', str(risk_data.get('severity_breakdown', {}).get('HIGH', 0))],
                ['Medium Issues', str(risk_data.get('severity_breakdown', {}).get('MEDIUM', 0))],
                ['Low Issues', str(risk_data.get('severity_breakdown', {}).get('LOW', 0))],
            ]
            
            summary_table = Table(summary_data, colWidths=[3*inch, 2*inch])
            summary_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(summary_table)
            story.append(Spacer(1, 0.5*inch))
            
            # Severity Breakdown
            story.append(Paragraph("<b>Severity Distribution</b>", styles['Heading2']))
            severity_data = risk_data.get('severity_breakdown', {})
            for severity, count in severity_data.items():
                if count > 0:
                    story.append(Paragraph(f"• {severity}: {count}", styles['Normal']))
            story.append(Spacer(1, 0.3*inch))
            
            # Add charts as images
            chart_path = None
            try:
                import plotly.graph_objects as go
                import plotly.io as pio
                
                # Severity pie chart
                fig = go.Figure(data=[go.Pie(
                    labels=list(severity_data.keys()),
                    values=list(severity_data.values()),
                    marker=dict(colors=['#8B0000', '#FF0000', '#FFA500', '#FFD700'])
                )])
                fig.update_layout(title="Severity Distribution", width=400, height=300)
                
                chart_path = os.path.join(self.report_dir, "severity_chart.png")
                pio.write_image(fig, chart_path)
                
                if os.path.exists(chart_path):
                    story.append(RLImage(chart_path, width=4*inch, height=3*inch))
                    story.append(Spacer(1, 0.3*inch))
            except:
                chart_path = None  # Skip charts if plotly/kaleido not available
            
            # Vulnerabilities Detail
            if vulnerabilities:
                story.append(PageBreak())
                story.append(Paragraph("<b>Vulnerability Details</b>", styles['Heading2']))
                story.append(Spacer(1, 0.2*inch))
                
                for i, vuln in enumerate(vulnerabilities[:20], 1):  # Limit to 20
                    story.append(Paragraph(f"<b>{i}. {vuln.get('vulnerability', 'Unknown')}</b>", styles['Heading3']))
                    story.append(Paragraph(f"<b>File:</b> {vuln.get('file', 'N/A')}", styles['Normal']))
                    story.append(Paragraph(f"<b>Line:</b> {vuln.get('line', 'N/A')}", styles['Normal']))
                    story.append(Paragraph(f"<b>Severity:</b> {vuln.get('severity', 'N/A')}", styles['Normal']))
                    story.append(Paragraph(f"<b>Tool:</b> {vuln.get('tool', 'N/A')}", styles['Normal']))
                    story.append(Paragraph(f"<b>Description:</b> {vuln.get('description', 'N/A')}", styles['Normal']))
                    
                    # Add AI analysis if available
                    if ai_analysis:
                        matching_analysis = next((a for a in ai_analysis if a.get('vulnerability') == vuln.get('vulnerability')), None)
                        if matching_analysis:
                            story.append(Spacer(1, 0.1*inch))
                            story.append(Paragraph("<b>AI Analysis:</b>", styles['Normal']))
                            ai_text = matching_analysis.get('ai_explanation', 'N/A')[:500]  # Limit length
                            story.append(Paragraph(ai_text, styles['Normal']))
                            
                            if matching_analysis.get('mitigation'):
                                story.append(Paragraph(f"<b>Mitigation:</b> {matching_analysis.get('mitigation', 'N/A')}", styles['Normal']))
                    
                    story.append(Spacer(1, 0.2*inch))
            
            # Recommendations
            story.append(PageBreak())
            story.append(Paragraph("<b>Recommendations</b>", styles['Heading2']))
            story.append(Paragraph("1. Address all CRITICAL and HIGH severity issues immediately", styles['Normal']))
            story.append(Paragraph("2. Review and fix MEDIUM severity issues in next sprint", styles['Normal']))
            story.append(Paragraph("3. Schedule LOW severity issues for future releases", styles['Normal']))
            story.append(Paragraph("4. Implement regular security scanning in CI/CD pipeline", styles['Normal']))
            story.append(Paragraph("5. Conduct security training for development team", styles['Normal']))
            
            # Footer
            story.append(Spacer(1, 0.5*inch))
            story.append(Paragraph("<i>Generated by AI Security Copilot</i>", styles['Normal']))
            
            # Build PDF
            doc.build(story)
            
            # Clean up chart file after PDF is built
            if chart_path and os.path.exists(chart_path):
                try:
                    os.remove(chart_path)
                except:
                    pass
            
            return filepath
            
        except ImportError:
            # Fallback to simple text report if reportlab not installed
            return self._generate_text_report(vulnerabilities, risk_data, project_name)
    
    def _generate_text_report(self, vulnerabilities: List[Dict], risk_data: Dict, 
                              project_name: str) -> str:
        """Generate simple text report as fallback."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"security_report_{timestamp}.txt"
        filepath = os.path.join(self.report_dir, filename)
        
        with open(filepath, "w") as f:
            f.write("=" * 60 + "\n")
            f.write("SECURITY SCAN REPORT\n")
            f.write("=" * 60 + "\n\n")
            f.write(f"Project: {project_name}\n")
            f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            f.write("EXECUTIVE SUMMARY\n")
            f.write("-" * 60 + "\n")
            f.write(f"Total Vulnerabilities: {risk_data.get('total_vulnerabilities', 0)}\n")
            f.write(f"Risk Score: {risk_data.get('risk_score', 0)}\n")
            f.write(f"Risk Level: {risk_data.get('risk_level', 'UNKNOWN')}\n\n")
            
            f.write("SEVERITY BREAKDOWN\n")
            f.write("-" * 60 + "\n")
            for severity, count in risk_data.get('severity_breakdown', {}).items():
                f.write(f"{severity}: {count}\n")
            
            f.write("\n\nVULNERABILITIES\n")
            f.write("-" * 60 + "\n")
            for i, vuln in enumerate(vulnerabilities, 1):
                f.write(f"\n{i}. {vuln.get('vulnerability', 'Unknown')}\n")
                f.write(f"   File: {vuln.get('file', 'N/A')}\n")
                f.write(f"   Line: {vuln.get('line', 'N/A')}\n")
                f.write(f"   Severity: {vuln.get('severity', 'N/A')}\n")
                f.write(f"   Description: {vuln.get('description', 'N/A')}\n")
        
        return filepath
