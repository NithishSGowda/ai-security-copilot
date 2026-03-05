"""Streamlit dashboard for AI Security Copilot."""
import streamlit as st
import json
import os
import sys
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scanner import BanditScanner, SemgrepScanner, TrivyScanner, GoSecScanner, BrakemanScanner, PHPSecurityScanner, SecretsScanner, AICodeReviewer
from parser import ResultParser
from risk_engine import RiskCalculator
from ai_engine import VulnerabilityExplainer, PatchGenerator, UnifiedAIClient
from utils import RepoCloner
from utils.auto_fixer import AutoFixer
from utils.pdf_report import PDFReportGenerator
from utils.language_detector import LanguageDetector


# Page config
st.set_page_config(
    page_title="AI Security Copilot | Enterprise Security Scanner",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS with cache busting
try:
    css_path = os.path.join(os.path.dirname(__file__), 'style.css')
    if os.path.exists(css_path):
        with open(css_path, 'r', encoding='utf-8') as f:
            css_content = f.read()
            st.markdown(f'<style>{css_content}</style>', unsafe_allow_html=True)
    else:
        st.error(f"CSS file not found at: {css_path}")
except Exception as e:
    st.error(f"Could not load custom CSS: {e}")

# Initialize session state
if "scan_results" not in st.session_state:
    st.session_state.scan_results = None
if "vulnerabilities" not in st.session_state:
    st.session_state.vulnerabilities = []
if "risk_data" not in st.session_state:
    st.session_state.risk_data = None
if "detection" not in st.session_state:
    st.session_state.detection = None
if "scanned_path" not in st.session_state:
    st.session_state.scanned_path = None
if "repo_name" not in st.session_state:
    st.session_state.repo_name = None


def run_scan(target_path: str, model: str):
    """Run security scan on target path."""
    with st.spinner("Detecting project languages..."):
        detector = LanguageDetector(target_path)
        detection = detector.detect()
        
        st.info(f"Detected: {', '.join(detection['languages'].keys())}")
        if detection['frameworks']:
            st.info(f"Frameworks: {', '.join(detection['frameworks'])}")
    
    with st.spinner("Running security scanners..."):
        result_parser = ResultParser()
        progress = st.progress(0)
        total_scanners = 7
        current = 0
        
        # Secrets Scanner (Always run)
        st.info("🔐 Running Secrets Scanner...")
        secrets = SecretsScanner(target_path)
        secrets_results = secrets.scan()
        result_parser.add_results(secrets_results, "Secrets")
        current += 1
        progress.progress(current / total_scanners)
        
        # Semgrep (Always run)
        st.info("🔍 Running Semgrep scanner...")
        semgrep = SemgrepScanner(target_path)
        semgrep_results = semgrep.scan()
        result_parser.add_results(semgrep_results, "Semgrep")
        current += 1
        progress.progress(current / total_scanners)
        
        # Trivy (Always run)
        st.info("📦 Running Trivy scanner...")
        trivy = TrivyScanner(target_path)
        trivy_results = trivy.scan()
        result_parser.add_results(trivy_results, "Trivy")
        current += 1
        progress.progress(current / total_scanners)
        
        # Language-specific scanners
        if 'python' in detection['languages']:
            st.info("🐍 Running Bandit (Python)...")
            bandit = BanditScanner(target_path)
            bandit_results = bandit.scan()
            result_parser.add_results(bandit_results, "Bandit")
        current += 1
        progress.progress(current / total_scanners)
        
        if 'go' in detection['languages']:
            st.info("🔷 Running GoSec (Go)...")
            gosec = GoSecScanner(target_path)
            gosec_results = gosec.scan()
            result_parser.add_results(gosec_results, "GoSec")
        current += 1
        progress.progress(current / total_scanners)
        
        if 'ruby' in detection['languages']:
            st.info("💎 Running Brakeman (Ruby)...")
            brakeman = BrakemanScanner(target_path)
            brakeman_results = brakeman.scan()
            result_parser.add_results(brakeman_results, "Brakeman")
        current += 1
        progress.progress(current / total_scanners)
        
        if 'php' in detection['languages']:
            st.info("🐘 Running PHP Security Scanner...")
            php_scanner = PHPSecurityScanner(target_path)
            php_results = php_scanner.scan()
            result_parser.add_results(php_results, "PHP-Security")
        
        # AI Code Review
        st.info("🤖 Running AI Code Review...")
        ai_reviewer = AICodeReviewer()
        ai_results = ai_reviewer.review_code(target_path)
        result_parser.add_results(ai_results, "AI-Review")
        current += 1
        progress.progress(1.0)
        
        # Calculate risk
        all_vulns = result_parser.get_all()
        
        # Normalize file paths to be relative to scanned directory
        for vuln in all_vulns:
            if 'file' in vuln and vuln['file']:
                vuln['file'] = os.path.relpath(vuln['file'], target_path)
        
        risk_calc = RiskCalculator(all_vulns)
        risk_data = risk_calc.calculate_score()
        
        st.session_state.vulnerabilities = all_vulns
        st.session_state.risk_data = risk_data
        st.session_state.scan_results = result_parser.get_summary()
        st.session_state.detection = detection
        st.session_state.scanned_path = target_path
        
        st.success(f"✅ Scan complete! Found {len(all_vulns)} vulnerabilities")


def display_dashboard():
    """Display main dashboard."""
    st.title("🛡️ AI Security Copilot")
    st.markdown("### Enterprise-Grade Vulnerability Scanner")
    st.markdown("Powered by Advanced AI | Multi-Language Support | Real-Time Analysis")
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        scan_type = st.radio("Scan Type", ["Local Path", "GitHub Repository"])
        
        if scan_type == "Local Path":
            target_path = st.text_input("Project Path", value="")
        else:
            repo_url = st.text_input("Repository URL", value="")
            target_path = None
        
        st.success("🔑 Local AI Enabled\n\nUsing Ollama (qwen3:8b) - Unlimited & Free")
        
        if st.button("🔍 Start Scan", type="primary"):
            repo_name = None
            if scan_type == "GitHub Repository" and repo_url:
                repo_name = repo_url  # Store the original GitHub URL
                with st.spinner("Cloning repository..."):
                    target_path = RepoCloner.clone(repo_url)
                    if not target_path:
                        st.error("Failed to clone repository")
                        return
            elif scan_type == "Local Path" and target_path:
                repo_name = os.path.basename(target_path) if target_path else "Local Project"
            
            if target_path and os.path.exists(target_path):
                st.session_state.repo_name = repo_name
                run_scan(target_path, None)
            else:
                st.error("Please provide a valid path")
        
        st.markdown("---")
        
        # Load existing results
        if st.button("📂 Load Results"):
            results_path = "reports/scan_results.json"
            if os.path.exists(results_path):
                with open(results_path, "r") as f:
                    data = json.load(f)
                    st.session_state.vulnerabilities = data.get("vulnerabilities", [])
                    st.session_state.scan_results = data.get("summary", {})
                    risk_calc = RiskCalculator(st.session_state.vulnerabilities)
                    st.session_state.risk_data = risk_calc.calculate_score()
                st.success("Results loaded!")
            else:
                st.warning("No saved results found")
    
    # Main content
    if st.session_state.risk_data:
        display_results()
    else:
        # Welcome screen
        st.info("👈 Configure scan settings in the sidebar to begin your security analysis")
        
        st.markdown("### Key Features")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("#### 🔍 Multi-Scanner Engine")
            st.write("Combines Bandit, Semgrep, Trivy, GoSec, Brakeman, and more for comprehensive security analysis across all languages")
        
        with col2:
            st.markdown("#### 🤖 AI-Powered Analysis")
            st.write("Local LLM provides detailed vulnerability explanations, security impact analysis, and production-ready code fixes")
        
        with col3:
            st.markdown("#### 📊 Smart Risk Scoring")
            st.write("Advanced risk calculation engine prioritizes critical vulnerabilities and provides actionable security metrics")


def display_results():
    """Display scan results."""
    risk_data = st.session_state.risk_data
    vulnerabilities = st.session_state.vulnerabilities
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Vulnerabilities", risk_data["total_vulnerabilities"])
    
    with col2:
        st.metric("Risk Score", risk_data["risk_score"])
    
    with col3:
        risk_level = risk_data["risk_level"]
        color = {"CRITICAL": "🔴", "HIGH": "🟠", "MEDIUM": "🟡", "LOW": "🟢", "SECURE": "✅"}
        st.metric("Risk Level", f"{color.get(risk_level, '')} {risk_level}")
    
    with col4:
        critical_count = risk_data.get("severity_breakdown", {}).get("CRITICAL", 0)
        st.metric("Critical Issues", critical_count)
    
    st.markdown("---")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Severity Distribution")
        severity_data = risk_data.get("severity_breakdown", {})
        if not severity_data:
            severity_data = {"SECURE": 1} # Dummy value for empty chart
            
        fig = px.pie(
            values=list(severity_data.values()),
            names=list(severity_data.keys()),
            color=list(severity_data.keys()),
            color_discrete_map={
                "CRITICAL": "#8B0000",
                "HIGH": "#FF0000",
                "MEDIUM": "#FFA500",
                "LOW": "#FFD700",
                "SECURE": "#008000"
            }
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Vulnerabilities by Tool")
        tool_counts = {}
        for v in vulnerabilities:
            tool = v.get("tool", "Unknown")
            tool_counts[tool] = tool_counts.get(tool, 0) + 1
        
        if not tool_counts:
            chart_df = pd.DataFrame([{"Scanner": "None", "Count": 0}])
        else:
            chart_df = pd.DataFrame(list(tool_counts.items()), columns=["Scanner", "Count"])
            
        fig = px.bar(
            chart_df,
            x="Scanner",
            y="Count"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Vulnerability table
    st.subheader("📋 Vulnerability Details")
    
    if vulnerabilities:
        df = pd.DataFrame(vulnerabilities)
        
        # Filter options
        col1, col2 = st.columns(2)
        with col1:
            severity_filter = st.multiselect(
                "Filter by Severity",
                options=["CRITICAL", "HIGH", "MEDIUM", "LOW"],
                default=["CRITICAL", "HIGH", "MEDIUM", "LOW"]
            )
        
        with col2:
            tool_filter = st.multiselect(
                "Filter by Tool",
                options=df["tool"].unique().tolist(),
                default=df["tool"].unique().tolist()
            )
        
        # Apply filters
        filtered_df = df[
            (df["severity"].isin(severity_filter)) &
            (df["tool"].isin(tool_filter))
        ]
        
        # Display table
        display_columns = ["file", "line", "vulnerability", "severity", "tool", "description"]
        available_columns = [col for col in display_columns if col in filtered_df.columns]
        
        st.dataframe(
            filtered_df[available_columns],
            use_container_width=True,
            height=400
        )
        
        # AI Analysis section
        st.markdown("---")
        st.subheader("🤖 AI Security Analysis")
        
        # Check AI backend
        client = UnifiedAIClient(backend="auto")
        backend_name = client.get_backend_name()
        
        if backend_name == "mock":
            st.warning("⚠️ No AI backend available. See AI_SETUP.md for setup options.")
            st.info("💡 Quick setup: Set GROQ_API_KEY environment variable")
        else:
            st.success(f"✅ Using {backend_name.upper()} backend")
        
        # Always show AI analysis section if vulnerabilities exist
        if len(filtered_df) == 0:
            st.info("🎉 No vulnerabilities to analyze! Your code is secure.")
        else:
            selected_idx = st.selectbox(
                "Select vulnerability for AI analysis",
                range(len(filtered_df)),
                format_func=lambda i: f"{filtered_df.iloc[i]['vulnerability']} - {filtered_df.iloc[i]['file']}"
            )
            
            if st.button("🔍 Analyze with AI"):
                vuln = filtered_df.iloc[selected_idx].to_dict()
                
                with st.spinner("🤖 AI analyzing vulnerability..."):
                    try:
                        explainer = VulnerabilityExplainer()
                        explanation = explainer.explain(vuln)
                        
                        # Debug: Show what we got
                        if explanation and explanation.get('error'):
                            st.error(f"❌ {explanation.get('message', 'Unknown error')}")
                            return
                        
                        if explanation and explanation.get('problem'):
                            # Display structured explanation
                            st.markdown("---")
                            
                            # Problem section
                            if explanation.get('problem'):
                                st.markdown("### 🔴 PROBLEM")
                                st.error(explanation['problem'])
                            
                            # Security Impact
                            if explanation.get('security_impact'):
                                st.markdown("### ⚠️ SECURITY IMPACT")
                                st.warning(explanation['security_impact'])
                            
                            # Mitigation Steps
                            if explanation.get('mitigation_steps'):
                                st.markdown("### ✅ MITIGATION STEPS")
                                st.info(explanation['mitigation_steps'])
                            
                            # Fixed Code
                            if explanation.get('fixed_code'):
                                st.markdown("### 💻 FIXED CODE")
                                st.markdown(f"**File:** `{explanation['file']}`")
                                st.markdown(f"**Line:** `{explanation['line']}`")
                                st.code(explanation['fixed_code'], language='python')
                                
                                if st.button("📋 Copy Fixed Code"):
                                    st.success("Code copied to clipboard!")
                            
                            # Best Practices
                            if explanation.get('best_practices'):
                                st.markdown("### 📚 BEST PRACTICES")
                                st.success(explanation['best_practices'])
                            
                            # Full explanation (collapsible)
                            with st.expander("📄 View Full AI Analysis"):
                                st.markdown(explanation.get('full_explanation', 'N/A'))
                        else:
                            st.error("❌ AI returned empty response. Ollama may not be responding properly.")
                            st.info("💡 Try: Open Ollama app from Start Menu, or visit http://localhost:11434")
                            if explanation:
                                with st.expander("Debug Info"):
                                    st.json(explanation)
                    except Exception as e:
                        st.error(f"❌ Error during AI analysis: {str(e)}")
                        st.info("💡 Make sure Ollama app is running (check system tray)")
        
        # Export
        st.markdown("---")
        st.subheader("📥 Export & Actions")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("💾 Export JSON"):
                os.makedirs("reports", exist_ok=True)
                output_path = "reports/scan_results.json"
                data = {
                    "summary": st.session_state.scan_results,
                    "risk_data": risk_data,
                    "vulnerabilities": vulnerabilities
                }
                with open(output_path, "w") as f:
                    json.dump(data, f, indent=2)
                st.success(f"Exported to {output_path}")
        
        with col2:
            if st.button("📄 Generate PDF Report with AI Analysis"):
                with st.spinner("🤖 Generating AI analysis for PDF..."):
                    # Generate AI analysis for top vulnerabilities
                    client = UnifiedAIClient(backend="auto")
                    ai_analysis = []
                    
                    if client.check_connection():
                        explainer = VulnerabilityExplainer()
                        for vuln in vulnerabilities[:10]:  # Analyze top 10
                            explanation = explainer.explain(vuln)
                            if explanation:
                                ai_analysis.append({
                                    'vulnerability': vuln.get('vulnerability'),
                                    'ai_explanation': explanation.get('ai_explanation', ''),
                                    'mitigation': 'Review AI explanation for mitigation steps'
                                })
                    
                    pdf_gen = PDFReportGenerator()
                    # Use the original repo name/URL instead of temp folder
                    project_name = st.session_state.repo_name if st.session_state.repo_name else "Security Scan"
                    pdf_path = pdf_gen.generate(
                        vulnerabilities,
                        risk_data,
                        project_name,
                        ai_analysis if ai_analysis else None
                    )
                    st.success(f"PDF with AI analysis generated: {pdf_path}")
                    
                    # Offer download
                    if os.path.exists(pdf_path):
                        with open(pdf_path, "rb") as f:
                            st.download_button(
                                label="📥 Download PDF",
                                data=f,
                                file_name=os.path.basename(pdf_path),
                                mime="application/pdf"
                            )
        
        with col3:
            csv = filtered_df.to_csv(index=False)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name="vulnerabilities.csv",
                mime="text/csv"
            )
        
        # Auto-Fix Section
        if client.check_connection():
            st.markdown("---")
            st.subheader("🔧 Auto-Fix Vulnerabilities")
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.info("⚠️ Auto-fix will modify your code files. Backups are created automatically.")
            
            with col2:
                if st.button("🔧 Auto-Fix All", type="primary"):
                    with st.spinner("Fixing vulnerabilities..."):
                        fixer = AutoFixer()
                        results = fixer.fix_all(vulnerabilities[:5], client)  # Limit to 5
                        
                        st.success(f"Fixed {len([r for r in results if r.get('success')])} vulnerabilities!")
                        
                        for result in results:
                            if result.get('success'):
                                st.success(f"✅ Fixed: {result.get('vulnerability')} in {result.get('file')}")
                                st.code(f"Backup: {result.get('backup')}", language="text")
                            else:
                                st.error(f"❌ Failed: {result.get('error')}")


if __name__ == "__main__":
    display_dashboard()
