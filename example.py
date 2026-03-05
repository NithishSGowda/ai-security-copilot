"""
Example script demonstrating programmatic usage of AI Security Copilot.

This shows how to integrate the scanner into your own Python applications.
"""

import os
import sys
from scanner import BanditScanner, SemgrepScanner, TrivyScanner
from parser import ResultParser
from risk_engine import RiskCalculator
from ai_engine import VulnerabilityExplainer, OllamaClient


def scan_project(project_path: str, use_ai: bool = False):
    """
    Scan a project for vulnerabilities.
    
    Args:
        project_path: Path to project directory
        use_ai: Whether to use AI for explanations
    """
    print(f"Scanning project: {project_path}\n")
    
    # Initialize result parser
    parser = ResultParser()
    
    # Run Bandit
    print("Running Bandit...")
    bandit = BanditScanner(project_path)
    bandit_results = bandit.scan()
    parser.add_results(bandit_results, "Bandit")
    print(f"  Found {len(bandit_results)} issues\n")
    
    # Run Semgrep
    print("Running Semgrep...")
    semgrep = SemgrepScanner(project_path)
    semgrep_results = semgrep.scan()
    parser.add_results(semgrep_results, "Semgrep")
    print(f"  Found {len(semgrep_results)} issues\n")
    
    # Run Trivy
    print("Running Trivy...")
    trivy = TrivyScanner(project_path)
    trivy_results = trivy.scan()
    parser.add_results(trivy_results, "Trivy")
    print(f"  Found {len(trivy_results)} issues\n")
    
    # Get all vulnerabilities
    all_vulns = parser.get_all()
    
    # Calculate risk
    risk_calc = RiskCalculator(all_vulns)
    risk_data = risk_calc.calculate_score()
    
    # Print summary
    print("=" * 60)
    print("SCAN SUMMARY")
    print("=" * 60)
    print(f"Total Vulnerabilities: {risk_data['total_vulnerabilities']}")
    print(f"Risk Score: {risk_data['risk_score']}")
    print(f"Risk Level: {risk_data['risk_level']}")
    print(f"\nSeverity Breakdown:")
    for severity, count in risk_data['severity_breakdown'].items():
        if count > 0:
            print(f"  {severity}: {count}")
    
    # AI Analysis (if enabled)
    if use_ai and all_vulns:
        print("\n" + "=" * 60)
        print("AI ANALYSIS")
        print("=" * 60 + "\n")
        
        # Check Ollama connection
        client = OllamaClient()
        if not client.check_connection():
            print("Warning: Ollama not running. Skipping AI analysis.")
            return
        
        # Analyze top 3 vulnerabilities
        explainer = VulnerabilityExplainer()
        top_vulns = risk_calc.get_top_vulnerabilities(limit=3)
        
        for i, vuln in enumerate(top_vulns, 1):
            print(f"\n[{i}] Analyzing: {vuln.get('vulnerability')}")
            print(f"    File: {vuln.get('file')}")
            print(f"    Severity: {vuln.get('severity')}")
            
            explanation = explainer.explain(vuln)
            if explanation:
                print(f"\n{explanation.get('ai_explanation', 'N/A')}")
                print("-" * 60)
    
    # Export results
    output_path = "reports/example_scan_results.json"
    os.makedirs("reports", exist_ok=True)
    parser.export_json(output_path)
    print(f"\nResults exported to: {output_path}")
    
    return parser, risk_data


def analyze_specific_file(file_path: str):
    """
    Analyze a specific file for vulnerabilities.
    
    Args:
        file_path: Path to file to analyze
    """
    print(f"Analyzing file: {file_path}\n")
    
    # Run Bandit on single file
    bandit = BanditScanner(file_path)
    results = bandit.scan()
    
    if not results:
        print("No vulnerabilities found!")
        return
    
    print(f"Found {len(results)} vulnerabilities:\n")
    
    for i, vuln in enumerate(results, 1):
        print(f"{i}. {vuln.get('vulnerability')}")
        print(f"   Line: {vuln.get('line')}")
        print(f"   Severity: {vuln.get('severity')}")
        print(f"   Description: {vuln.get('description')}")
        print()


def get_critical_vulnerabilities(project_path: str):
    """
    Get only critical vulnerabilities from a project.
    
    Args:
        project_path: Path to project directory
        
    Returns:
        List of critical vulnerabilities
    """
    parser = ResultParser()
    
    # Run scanners
    bandit = BanditScanner(project_path)
    parser.add_results(bandit.scan(), "Bandit")
    
    semgrep = SemgrepScanner(project_path)
    parser.add_results(semgrep.scan(), "Semgrep")
    
    # Get only critical
    critical = parser.get_by_severity("CRITICAL")
    high = parser.get_by_severity("HIGH")
    
    return critical + high


def main():
    """Main example function."""
    print("=" * 60)
    print("AI Security Copilot - Example Usage")
    print("=" * 60 + "\n")
    
    # Example 1: Scan the sample vulnerable file
    print("Example 1: Scanning sample vulnerable file\n")
    analyze_specific_file("sample_vulnerable.py")
    
    print("\n" + "=" * 60 + "\n")
    
    # Example 2: Full project scan with AI
    print("Example 2: Full project scan\n")
    scan_project(".", use_ai=False)  # Set to True to enable AI
    
    print("\n" + "=" * 60 + "\n")
    
    # Example 3: Get only critical vulnerabilities
    print("Example 3: Getting critical vulnerabilities only\n")
    critical_vulns = get_critical_vulnerabilities(".")
    print(f"Found {len(critical_vulns)} critical/high vulnerabilities")
    
    for vuln in critical_vulns[:5]:  # Show first 5
        print(f"  - {vuln.get('vulnerability')} in {vuln.get('file')}")


if __name__ == "__main__":
    main()
